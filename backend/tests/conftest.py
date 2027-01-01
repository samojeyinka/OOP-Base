from collections.abc import Generator

from fastapi.testclient import TestClient
import pytest

from app.core.config import Settings
from app.db.client import DatabaseManager
from app.main import create_app
from app.schemas.health import DatabaseState


class FakeDatabaseManager(DatabaseManager):
    def __init__(self, status: DatabaseState = 'not_configured') -> None:
        super().__init__()
        self._fake_status = status

    async def connect(self, settings: Settings) -> None:
        self._db_name = settings.mongodb_db_name
        self._configured = self._fake_status != 'not_configured'

    async def disconnect(self) -> None:
        self._configured = False

    async def check_status(self) -> DatabaseState:
        return self._fake_status


@pytest.fixture
def test_settings() -> Settings:
    return Settings(
        app_env='testing',
        app_name='OOP-Base Test API',
        app_version='0.1.0-test',
        api_v1_prefix='/api/v1',
        cors_origins='http://localhost:5173,https://example.com',
        mongodb_uri=None,
        mongodb_db_name='oopbase',
    )


@pytest.fixture
def client(test_settings: Settings) -> Generator[TestClient, None, None]:
    app = create_app(
        settings=test_settings,
        db_manager=FakeDatabaseManager(status='connected'),
    )
    with TestClient(app) as test_client:
        yield test_client
