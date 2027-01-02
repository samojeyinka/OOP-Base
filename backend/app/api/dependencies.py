from typing import Any

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pymongo.asynchronous.database import AsyncDatabase

from app.core.config import Settings, get_settings
from app.core.exceptions import UnauthorizedError
from app.db.client import get_db
from app.db.repositories.token_repository import TokenRepository
from app.db.repositories.user_repository import UserRepository
from app.schemas.auth import UserPublic
from app.services.auth_service import AuthService

bearer_scheme = HTTPBearer(auto_error=False)


def get_user_repository(
    database: AsyncDatabase[dict[str, Any]] = Depends(get_db),
) -> UserRepository:
    return UserRepository(database)


def get_token_repository(
    database: AsyncDatabase[dict[str, Any]] = Depends(get_db),
) -> TokenRepository:
    return TokenRepository(database)


def get_auth_service(
    user_repository: UserRepository = Depends(get_user_repository),
    token_repository: TokenRepository = Depends(get_token_repository),
    settings: Settings = Depends(get_settings),
) -> AuthService:
    return AuthService(user_repository, token_repository, settings)


def get_bearer_token(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> str:
    if credentials is None or credentials.scheme.lower() != 'bearer' or not credentials.credentials:
        raise UnauthorizedError('Authentication token is required.')
    return credentials.credentials


async def get_current_user(
    token: str = Depends(get_bearer_token),
    auth_service: AuthService = Depends(get_auth_service),
) -> UserPublic:
    return await auth_service.get_user_from_token(token)
