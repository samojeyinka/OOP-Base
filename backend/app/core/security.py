from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import uuid4

import bcrypt
import jwt
from jwt.exceptions import InvalidTokenError

from app.core.config import Settings
from app.core.exceptions import ConfigurationError, UnauthorizedError


def hash_password(password: str) -> str:
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    return hashed.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    try:
        return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))
    except (ValueError, TypeError):
        return False


def _require_jwt_secret(settings: Settings) -> str:
    if not settings.jwt_secret_key or not settings.jwt_secret_key.strip():
        raise ConfigurationError('Authentication service is not configured.')
    return settings.jwt_secret_key


def create_access_token(
    subject: str,
    settings: Settings,
    expires_delta: timedelta | None = None,
) -> tuple[str, str, datetime]:
    secret_key = _require_jwt_secret(settings)
    now = datetime.now(UTC)
    duration = expires_delta or timedelta(minutes=settings.access_token_expire_minutes)
    expires_at = now + duration
    jti = uuid4().hex

    payload: dict[str, Any] = {
        'sub': subject,
        'jti': jti,
        'type': 'access',
        'iat': int(now.timestamp()),
        'exp': int(expires_at.timestamp()),
    }
    encoded = jwt.encode(payload, secret_key, algorithm=settings.jwt_algorithm)
    return encoded, jti, expires_at


def decode_access_token(token: str, settings: Settings) -> dict[str, Any]:
    secret_key = _require_jwt_secret(settings)
    try:
        payload = jwt.decode(
            token,
            secret_key,
            algorithms=[settings.jwt_algorithm],
            options={'require': ['sub', 'jti', 'exp', 'type']},
        )
    except InvalidTokenError as exc:
        raise UnauthorizedError('Invalid or expired access token.') from exc

    if payload.get('type') != 'access':
        raise UnauthorizedError('Invalid token type.')

    subject = payload.get('sub')
    jti = payload.get('jti')
    if not isinstance(subject, str) or not subject or not isinstance(jti, str) or not jti:
        raise UnauthorizedError('Invalid access token claims.')

    return payload
