from datetime import UTC, datetime
from typing import Any

from pymongo import DESCENDING
from pymongo.asynchronous.database import AsyncDatabase

from app.db.repository import BaseRepository, parse_object_id
from app.models.submission import SUBMISSIONS_COLLECTION


class SubmissionRepository(BaseRepository):
    def __init__(self, database: AsyncDatabase[dict[str, Any]]) -> None:
        super().__init__(database, SUBMISSIONS_COLLECTION)

    async def ensure_indexes(self) -> None:
        await self.collection.create_index(
            [('user_id', 1), ('submitted_at', DESCENDING)],
            name='idx_submissions_user_submitted',
        )
        await self.collection.create_index(
            [('user_id', 1), ('problem_slug', 1), ('submitted_at', DESCENDING)],
            name='idx_submissions_user_problem_submitted',
        )

    async def create_submission(self, document: dict[str, Any]) -> dict[str, Any]:
        now = datetime.now(UTC)
        record = {
            **document,
            'submitted_at': now,
            'updated_at': now,
        }
        result = await self.collection.insert_one(record)
        record['_id'] = result.inserted_id
        return record

    async def update_evaluation(
        self,
        submission_id: str,
        updates: dict[str, Any],
    ) -> dict[str, Any] | None:
        object_id = parse_object_id(submission_id)
        if object_id is None:
            return None

        payload = {**updates, 'updated_at': datetime.now(UTC)}
        await self.collection.update_one({'_id': object_id}, {'$set': payload})
        return await self.collection.find_one({'_id': object_id})

    async def list_by_user(
        self,
        user_id: str,
        problem_slug: str | None = None,
        page: int = 1,
        page_size: int = 20,
    ) -> tuple[list[dict[str, Any]], int]:
        query: dict[str, Any] = {'user_id': user_id}
        if problem_slug:
            query['problem_slug'] = problem_slug.strip().lower()

        total = await self.collection.count_documents(query)
        skip = (page - 1) * page_size
        cursor = (
            self.collection.find(query)
            .sort('submitted_at', DESCENDING)
            .skip(skip)
            .limit(page_size)
        )
        items = await cursor.to_list(length=page_size)
        return items, total
