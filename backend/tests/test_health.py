from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app
from tests.conftest import FakeDatabaseManager


def test_health_check_connected(client: TestClient) -> None:
    response = client.get('/api/v1/health')
    assert response.status_code == 200
    assert response.json() == {
        'status': 'ok',
        'service': 'OOP-Base Test API',
        'version': '0.1.0-test',
        'environment': 'testing',
        'database': 'connected',
    }


def test_health_check_degraded_when_not_configured(test_settings: Settings) -> None:
    app = create_app(
        settings=test_settings,
        db_manager=FakeDatabaseManager(status='not_configured'),
    )
    with TestClient(app) as test_client:
        response = test_client.get('/api/v1/health')

    assert response.status_code == 200
    payload = response.json()
    assert payload['status'] == 'degraded'
    assert payload['database'] == 'not_configured'


def test_health_check_degraded_when_disconnected(test_settings: Settings) -> None:
    app = create_app(
        settings=test_settings,
        db_manager=FakeDatabaseManager(status='disconnected'),
    )
    with TestClient(app) as test_client:
        response = test_client.get('/api/v1/health')

    assert response.status_code == 200
    payload = response.json()
    assert payload['status'] == 'degraded'
    assert payload['database'] == 'disconnected'
