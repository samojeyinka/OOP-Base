from datetime import UTC, datetime
from typing import Any

from bson import ObjectId
from fastapi.testclient import TestClient

from app.api.dependencies import get_auth_service
from app.core.config import Settings
from app.core.exceptions import ConflictError
from app.core.security import hash_password, verify_password
from app.main import create_app
from app.models.user import normalize_email
from app.services.auth_service import AuthService
from tests.conftest import FakeDatabaseManager


class InMemoryUserRepository:
    def __init__(self) -> None:
        self._by_id: dict[str, dict[str, Any]] = {}
        self._by_email: dict[str, str] = {}

    async def find_by_email(self, email: str) -> dict[str, Any] | None:
        user_id = self._by_email.get(normalize_email(email))
        if user_id is None:
            return None
        return self._by_id.get(user_id)

    async def find_by_id(self, document_id: str) -> dict[str, Any] | None:
        return self._by_id.get(document_id)

    async def create_user(
        self,
        email: str,
        full_name: str,
        hashed_password: str,
    ) -> dict[str, Any]:
        normalized = normalize_email(email)
        if normalized in self._by_email:
            raise ConflictError('An account with this email already exists.')
        object_id = ObjectId()
        user_id = str(object_id)
        now = datetime.now(UTC)
        document: dict[str, Any] = {
            '_id': object_id,
            'email': normalized,
            'full_name': full_name,
            'hashed_password': hashed_password,
            'created_at': now,
            'updated_at': now,
        }
        self._by_id[user_id] = document
        self._by_email[normalized] = user_id
        return document


class InMemoryTokenRepository:
    def __init__(self) -> None:
        self._revoked: set[str] = set()

    async def revoke(self, jti: str, _expires_at: datetime) -> None:
        self._revoked.add(jti)

    async def is_revoked(self, jti: str) -> bool:
        return jti in self._revoked


def _build_auth_client() -> TestClient:
    settings = Settings(
        app_env='testing',
        app_name='OOP-Base Auth Test API',
        jwt_secret_key='test-secret-key-for-unit-tests-only-32bytes',
        jwt_algorithm='HS256',
        access_token_expire_minutes=30,
        mongodb_uri=None,
    )
    app = create_app(
        settings=settings,
        db_manager=FakeDatabaseManager(status='connected'),
    )
    service = AuthService(
        InMemoryUserRepository(),
        InMemoryTokenRepository(),
        settings,
    )
    app.dependency_overrides[get_auth_service] = lambda: service
    return TestClient(app)


def test_password_hashing_and_verification() -> None:
    raw = 'StrongPass1'
    hashed = hash_password(raw)
    assert hashed != raw
    assert verify_password(raw, hashed) is True
    assert verify_password('WrongPass1', hashed) is False
    assert verify_password(raw, 'malformed-hash') is False


def test_register_login_me_and_logout_flow() -> None:
    with _build_auth_client() as client:
        register_response = client.post(
            '/api/v1/auth/register',
            json={
                'full_name': 'Ada Lovelace',
                'email': 'Ada@Example.com',
                'password': 'Password123',
            },
        )
        assert register_response.status_code == 201
        registered = register_response.json()
        assert registered['token_type'] == 'bearer'
        assert registered['user']['email'] == 'ada@example.com'
        assert registered['user']['full_name'] == 'Ada Lovelace'
        assert 'hashed_password' not in registered['user']

        token = registered['access_token']
        headers = {'Authorization': f'Bearer {token}'}

        me_response = client.get('/api/v1/auth/me', headers=headers)
        assert me_response.status_code == 200
        assert me_response.json()['email'] == 'ada@example.com'

        login_response = client.post(
            '/api/v1/auth/login',
            json={'email': 'ada@example.com', 'password': 'Password123'},
        )
        assert login_response.status_code == 200
        assert login_response.json()['access_token']

        logout_response = client.post('/api/v1/auth/logout', headers=headers)
        assert logout_response.status_code == 200

        after_logout = client.get('/api/v1/auth/me', headers=headers)
        assert after_logout.status_code == 401


def test_register_duplicate_email_returns_conflict() -> None:
    with _build_auth_client() as client:
        payload = {
            'full_name': 'Grace Hopper',
            'email': 'grace@example.com',
            'password': 'Password123',
        }
        first = client.post('/api/v1/auth/register', json=payload)
        second = client.post('/api/v1/auth/register', json=payload)

        assert first.status_code == 201
        assert second.status_code == 409
        assert second.json()['code'] == 'conflict'


def test_register_rejects_weak_password() -> None:
    with _build_auth_client() as client:
        response = client.post(
            '/api/v1/auth/register',
            json={
                'full_name': 'Alan Turing',
                'email': 'alan@example.com',
                'password': 'onlyletters',
            },
        )
        assert response.status_code == 422
        assert response.json()['code'] == 'validation_error'


def test_login_invalid_credentials_returns_401() -> None:
    with _build_auth_client() as client:
        client.post(
            '/api/v1/auth/register',
            json={
                'full_name': 'Guido van Rossum',
                'email': 'guido@example.com',
                'password': 'Password123',
            },
        )
        wrong_password = client.post(
            '/api/v1/auth/login',
            json={'email': 'guido@example.com', 'password': 'WrongPassword1'},
        )
        unknown_email = client.post(
            '/api/v1/auth/login',
            json={'email': 'missing@example.com', 'password': 'Password123'},
        )

        assert wrong_password.status_code == 401
        assert unknown_email.status_code == 401


def test_protected_route_requires_valid_token() -> None:
    with _build_auth_client() as client:
        missing = client.get('/api/v1/auth/me')
        invalid = client.get(
            '/api/v1/auth/me',
            headers={'Authorization': 'Bearer not-a-real-jwt'},
        )

        assert missing.status_code == 401
        assert invalid.status_code == 401
