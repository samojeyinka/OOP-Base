from typing import Any

from fastapi import Request
from pymongo import AsyncMongoClient
from pymongo.asynchronous.database import AsyncDatabase
from pymongo.errors import PyMongoError

from app.core.config import Settings
from app.core.exceptions import DatabaseUnavailableError
from app.core.logging import get_logger
from app.schemas.health import DatabaseState

logger = get_logger(__name__)


class DatabaseManager:
    def __init__(self) -> None:
        self._client: AsyncMongoClient[dict[str, Any]] | None = None
        self._database: AsyncDatabase[dict[str, Any]] | None = None
        self._db_name: str = 'oopbase'
        self._configured: bool = False

    @property
    def is_configured(self) -> bool:
        return self._configured

    async def connect(self, settings: Settings) -> None:
        self._db_name = settings.mongodb_db_name
        if not settings.mongodb_uri:
            self._configured = False
            logger.warning('MONGODB_URI is not configured; database access is disabled.')
            return

        self._configured = True
        self._client = AsyncMongoClient(
            settings.mongodb_uri,
            serverSelectionTimeoutMS=settings.mongodb_server_selection_timeout_ms,
        )
        self._database = self._client[self._db_name]
        logger.info('MongoDB async client initialized for database "%s".', self._db_name)

    async def disconnect(self) -> None:
        if self._client is not None:
            await self._client.close()
            logger.info('MongoDB async client closed.')
        self._client = None
        self._database = None
        self._configured = False

    def get_database(self) -> AsyncDatabase[dict[str, Any]]:
        if self._database is None:
            raise DatabaseUnavailableError('Database connection is not configured.')
        return self._database

    async def check_status(self) -> DatabaseState:
        if not self._configured or self._client is None:
            return 'not_configured'
        try:
            await self._client.admin.command('ping')
            return 'connected'
        except PyMongoError as exc:
            logger.warning('MongoDB health ping failed: %s', exc)
            return 'disconnected'


def get_database_manager(request: Request) -> DatabaseManager:
    return request.app.state.db_manager


def get_db(request: Request) -> AsyncDatabase[dict[str, Any]]:
    manager: DatabaseManager = request.app.state.db_manager
    return manager.get_database()
