from datetime import UTC, datetime
from typing import Any

from app.schemas.auth import UserPublic

USERS_COLLECTION = 'users'
REVOKED_TOKENS_COLLECTION = 'revoked_tokens'


def normalize_email(email: str) -> str:
    return email.strip().lower()


def to_user_public(document: dict[str, Any]) -> UserPublic:
    created_at = document.get('created_at')
    if not isinstance(created_at, datetime):
        created_at = datetime.now(UTC)
    return UserPublic(
        id=str(document['_id']),
        full_name=str(document['full_name']),
        email=str(document['email']),
        created_at=created_at,
    )
