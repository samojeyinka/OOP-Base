from typing import Any

from bson import ObjectId
from bson.errors import InvalidId
from pymongo.asynchronous.collection import AsyncCollection
from pymongo.asynchronous.database import AsyncDatabase


def parse_object_id(value: str) -> ObjectId | None:
    try:
        return ObjectId(value)
    except (InvalidId, TypeError):
        return None


class BaseRepository:
    def __init__(self, database: AsyncDatabase[dict[str, Any]], collection_name: str) -> None:
        self._database = database
        self._collection_name = collection_name

    @property
    def collection(self) -> AsyncCollection[dict[str, Any]]:
        return self._database[self._collection_name]

    async def find_by_id(self, document_id: str) -> dict[str, Any] | None:
        object_id = parse_object_id(document_id)
        if object_id is None:
            return None
        return await self.collection.find_one({'_id': object_id})

    async def find_one(self, query: dict[str, Any]) -> dict[str, Any] | None:
        return await self.collection.find_one(query)

    async def insert_one(self, document: dict[str, Any]) -> str:
        result = await self.collection.insert_one(document)
        return str(result.inserted_id)

    async def delete_by_id(self, document_id: str) -> bool:
        object_id = parse_object_id(document_id)
        if object_id is None:
            return False
        result = await self.collection.delete_one({'_id': object_id})
        return result.deleted_count == 1
