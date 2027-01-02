from datetime import UTC, datetime

from app.core.config import Settings
from app.core.exceptions import ConflictError, UnauthorizedError
from app.core.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)
from app.db.repositories.token_repository import TokenRepository
from app.db.repositories.user_repository import UserRepository
from app.models.user import to_user_public
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserPublic


class AuthService:
    def __init__(
        self,
        user_repository: UserRepository,
        token_repository: TokenRepository,
        settings: Settings,
    ) -> None:
        self._users = user_repository
        self._tokens = token_repository
        self._settings = settings

    def _build_token_response(self, user_doc: dict[str, object]) -> TokenResponse:
        user = to_user_public(user_doc)
        token, _jti, _expires_at = create_access_token(user.id, self._settings)
        return TokenResponse(
            access_token=token,
            token_type='bearer',
            expires_in=self._settings.access_token_expire_minutes * 60,
            user=user,
        )

    async def register(self, payload: RegisterRequest) -> TokenResponse:
        existing = await self._users.find_by_email(str(payload.email))
        if existing is not None:
            raise ConflictError('An account with this email already exists.')

        password_hash = hash_password(payload.password)
        user_doc = await self._users.create_user(
            email=str(payload.email),
            full_name=payload.full_name,
            hashed_password=password_hash,
        )
        return self._build_token_response(user_doc)

    async def login(self, payload: LoginRequest) -> TokenResponse:
        user_doc = await self._users.find_by_email(str(payload.email))
        if user_doc is None:
            raise UnauthorizedError('Invalid email or password.')

        stored_hash = user_doc.get('hashed_password')
        if not isinstance(stored_hash, str) or not verify_password(payload.password, stored_hash):
            raise UnauthorizedError('Invalid email or password.')

        return self._build_token_response(user_doc)

    async def logout(self, token: str) -> None:
        claims = decode_access_token(token, self._settings)
        jti = str(claims['jti'])
        exp_timestamp = int(claims['exp'])
        expires_at = datetime.fromtimestamp(exp_timestamp, tz=UTC)
        await self._tokens.revoke(jti, expires_at)

    async def get_user_from_token(self, token: str) -> UserPublic:
        claims = decode_access_token(token, self._settings)
        jti = str(claims['jti'])
        if await self._tokens.is_revoked(jti):
            raise UnauthorizedError('Access token has been revoked.')

        user_doc = await self._users.find_by_id(str(claims['sub']))
        if user_doc is None:
            raise UnauthorizedError('User account no longer exists.')

        return to_user_public(user_doc)
