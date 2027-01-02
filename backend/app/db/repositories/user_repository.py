from datetime import UTC, datetime
from typing import Any

from pymongo.asynchronous.database import AsyncDatabase
from pymongo.errors import DuplicateKeyError

from app.core.exceptions import ConflictError
from app.db.repository import BaseRepository
from app.models.user import USERS_COLLECTION, normalize_email


class UserRepository(BaseRepository):
    def __init__(self, database: AsyncDatabase[dict[str, Any]]) -> None:
        super().__init__(database, USERS_COLLECTION)

    async def ensure_indexes(self) -> None:
        await self.collection.create_index('email', unique=True, name='uniq_users_email')

    async def find_by_email(self, email: str) -> dict[str, Any] | None:
        return await self.find_one({'email': normalize_email(email)})

    async def create_user(
        self,
        email: str,
        full_name: str,
        hashed_password: str,
    ) -> dict[str, Any]:
        now = datetime.now(UTC)
        document: dict[str, Any] = {
            'email': normalize_email(email),
            'full_name': full_name,
            'hashed_password': hashed_password,
            'created_at': now,
            'updated_at': now,
        }
        try:
            result = await self.collection.insert_one(document)
        except DuplicateKeyError as exc:
            raise ConflictError('An account with this email already exists.') from exc

        document['_id'] = result.inserted_id
        return document
