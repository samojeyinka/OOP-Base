from datetime import datetime
from typing import Any

from pymongo.asynchronous.database import AsyncDatabase
from pymongo.errors import DuplicateKeyError

from app.db.repository import BaseRepository
from app.models.user import REVOKED_TOKENS_COLLECTION


class TokenRepository(BaseRepository):
    def __init__(self, database: AsyncDatabase[dict[str, Any]]) -> None:
        super().__init__(database, REVOKED_TOKENS_COLLECTION)

    async def ensure_indexes(self) -> None:
        await self.collection.create_index('jti', unique=True, name='uniq_revoked_jti')
        await self.collection.create_index(
            'expires_at',
            expireAfterSeconds=0,
            name='ttl_revoked_expires_at',
        )

    async def revoke(self, jti: str, expires_at: datetime) -> None:
        try:
            await self.collection.insert_one({'jti': jti, 'expires_at': expires_at})
        except DuplicateKeyError:
            return

    async def is_revoked(self, jti: str) -> bool:
        record = await self.find_one({'jti': jti})
        return record is not None
