from fastapi.testclient import TestClient

from app.core.config import Settings
from app.core.exceptions import ResourceNotFoundError
from app.main import create_app
from tests.conftest import FakeDatabaseManager


def test_unknown_route_returns_standard_error_shape(client: TestClient) -> None:
    response = client.get('/api/v1/does-not-exist')
    assert response.status_code == 404
    payload = response.json()
    assert payload['code'] == 'not_found'
    assert 'detail' in payload
    assert payload['errors'] == []


def test_cors_allows_configured_origin(client: TestClient) -> None:
    response = client.options(
        '/api/v1/health',
        headers={
            'Origin': 'http://localhost:5173',
            'Access-Control-Request-Method': 'GET',
        },
    )
    assert response.status_code == 200
    assert response.headers.get('access-control-allow-origin') == 'http://localhost:5173'


def test_cors_omits_unconfigured_origin(client: TestClient) -> None:
    response = client.options(
        '/api/v1/health',
        headers={
            'Origin': 'https://untrusted.example',
            'Access-Control-Request-Method': 'GET',
        },
    )
    assert response.headers.get('access-control-allow-origin') is None


def test_app_exception_handler(test_settings: Settings) -> None:
    app = create_app(
        settings=test_settings,
        db_manager=FakeDatabaseManager(status='connected'),
    )

    @app.get('/api/v1/test-missing')
    async def raise_missing() -> None:
        raise ResourceNotFoundError('Item not found.')

    with TestClient(app) as test_client:
        response = test_client.get('/api/v1/test-missing')

    assert response.status_code == 404
    assert response.json() == {
        'detail': 'Item not found.',
        'code': 'not_found',
        'errors': [],
    }


def test_unhandled_exception_does_not_leak_details(test_settings: Settings) -> None:
    app = create_app(
        settings=test_settings,
        db_manager=FakeDatabaseManager(status='connected'),
    )

    @app.get('/api/v1/test-boom')
    async def raise_boom() -> None:
        raise RuntimeError('secret database password')

    with TestClient(app, raise_server_exceptions=False) as test_client:
        response = test_client.get('/api/v1/test-boom')

    assert response.status_code == 500
    payload = response.json()
    assert payload['code'] == 'internal_server_error'
    assert payload['detail'] == 'An internal server error occurred.'
    assert 'secret' not in response.text
