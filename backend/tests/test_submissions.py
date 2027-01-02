from datetime import UTC, datetime
from typing import Any

from bson import ObjectId
from fastapi.testclient import TestClient

from app.api.dependencies import get_auth_service
from app.api.v1.endpoints.submissions import get_submission_service
from app.core.config import Settings
from app.execution.interface import (
    CodeExecutionEngine,
    ExecutionRequest,
    ExecutionResult,
    UnconfiguredExecutionEngine,
)
from app.main import create_app
from app.services.auth_service import AuthService
from app.services.problem_service import ProblemService
from app.services.submission_service import SubmissionService
from tests.conftest import FakeDatabaseManager
from tests.test_auth import InMemoryTokenRepository, InMemoryUserRepository


class InMemorySubmissionRepository:
    def __init__(self) -> None:
        self._items: dict[str, dict[str, Any]] = {}

    async def create_submission(self, document: dict[str, Any]) -> dict[str, Any]:
        object_id = ObjectId()
        now = datetime.now(UTC)
        record: dict[str, Any] = {
            **document,
            '_id': object_id,
            'submitted_at': now,
            'updated_at': now,
        }
        self._items[str(object_id)] = record
        return record

    async def update_evaluation(
        self,
        submission_id: str,
        updates: dict[str, Any],
    ) -> dict[str, Any] | None:
        record = self._items.get(submission_id)
        if record is None:
            return None
        record.update(updates)
        record['updated_at'] = datetime.now(UTC)
        return record

    async def find_by_id(self, document_id: str) -> dict[str, Any] | None:
        return self._items.get(document_id)

    async def list_by_user(
        self,
        user_id: str,
        problem_slug: str | None = None,
        page: int = 1,
        page_size: int = 20,
    ) -> tuple[list[dict[str, Any]], int]:
        filtered = [
            item
            for item in self._items.values()
            if item['user_id'] == user_id
            and (problem_slug is None or item['problem_slug'] == problem_slug.strip().lower())
        ]
        filtered.sort(key=lambda item: item['submitted_at'], reverse=True)
        total = len(filtered)
        start = (page - 1) * page_size
        return filtered[start : start + page_size], total


class AcceptedFakeEngine:
    async def execute(self, request: ExecutionRequest) -> ExecutionResult:
        return ExecutionResult(
            status='Accepted',
            passed_tests=len(request.hidden_tests),
            total_tests=len(request.hidden_tests),
            execution_time_ms=42,
            summary='All tests passed.',
        )


def _build_submission_client(engine: CodeExecutionEngine | None = None) -> TestClient:
    settings = Settings(
        app_env='testing',
        app_name='OOP-Base Submission Test API',
        jwt_secret_key='test-secret-key-for-submissions-32bytes',
        mongodb_uri=None,
    )
    app = create_app(settings=settings, db_manager=FakeDatabaseManager(status='connected'))
    auth_service = AuthService(InMemoryUserRepository(), InMemoryTokenRepository(), settings)
    submission_service = SubmissionService(
        InMemorySubmissionRepository(),
        ProblemService(),
        engine or UnconfiguredExecutionEngine(),
    )
    app.dependency_overrides[get_auth_service] = lambda: auth_service
    app.dependency_overrides[get_submission_service] = lambda: submission_service
    return TestClient(app)


def _auth_headers(client: TestClient, email: str, full_name: str = 'Test User') -> dict[str, str]:
    response = client.post(
        '/api/v1/auth/register',
        json={'full_name': full_name, 'email': email, 'password': 'Password123'},
    )
    assert response.status_code == 201
    token = response.json()['access_token']
    return {'Authorization': f'Bearer {token}'}


def test_submissions_require_authentication() -> None:
    with _build_submission_client() as client:
        assert client.post(
            '/api/v1/submissions',
            json={'problem_slug': 'library-book-model', 'code': 'class Book: pass'},
        ).status_code == 401
        assert client.get('/api/v1/submissions').status_code == 401
        assert client.get('/api/v1/submissions/abc').status_code == 401


def test_create_submission_defaults_to_pending() -> None:
    with _build_submission_client() as client:
        headers = _auth_headers(client, 'alice@example.com', 'Alice')
        response = client.post(
            '/api/v1/submissions',
            headers=headers,
            json={'problem_slug': 'library-book-model', 'code': 'class Book:\n    pass'},
        )
        assert response.status_code == 201
        payload = response.json()
        assert payload['status'] == 'Pending'
        assert payload['problem_slug'] == 'library-book-model'
        assert 'hidden_tests' not in payload


def test_create_submission_uses_injected_engine() -> None:
    with _build_submission_client(engine=AcceptedFakeEngine()) as client:
        headers = _auth_headers(client, 'bob@example.com', 'Bob')
        response = client.post(
            '/api/v1/submissions',
            headers=headers,
            json={'problem_slug': 'library-book-model', 'code': 'class Book:\n    pass'},
        )
        assert response.status_code == 201
        payload = response.json()
        assert payload['status'] == 'Accepted'
        assert payload['execution_time_ms'] == 42
        assert payload['passed_tests'] == payload['total_tests']


def test_submission_validation_and_missing_problem() -> None:
    with _build_submission_client() as client:
        headers = _auth_headers(client, 'carol@example.com', 'Carol')
        empty = client.post(
            '/api/v1/submissions',
            headers=headers,
            json={'problem_slug': 'library-book-model', 'code': '   \n\t  '},
        )
        assert empty.status_code == 422

        missing = client.post(
            '/api/v1/submissions',
            headers=headers,
            json={'problem_slug': 'unknown-problem', 'code': 'class X: pass'},
        )
        assert missing.status_code == 404


def test_submission_history_and_ownership_enforcement() -> None:
    with _build_submission_client() as client:
        alice_headers = _auth_headers(client, 'alice2@example.com', 'Alice')
        bob_headers = _auth_headers(client, 'bob2@example.com', 'Bob')

        created = client.post(
            '/api/v1/submissions',
            headers=alice_headers,
            json={'problem_slug': 'library-book-model', 'code': 'class Book: pass'},
        ).json()
        client.post(
            '/api/v1/submissions',
            headers=alice_headers,
            json={'problem_slug': 'thermostat-controller', 'code': 'class Thermostat: pass'},
        )

        alice_list = client.get('/api/v1/submissions', headers=alice_headers).json()
        assert alice_list['total'] == 2

        filtered = client.get(
            '/api/v1/submissions?problem_slug=library-book-model',
            headers=alice_headers,
        ).json()
        assert filtered['total'] == 1

        bob_list = client.get('/api/v1/submissions', headers=bob_headers).json()
        assert bob_list['total'] == 0

        forbidden = client.get(f"/api/v1/submissions/{created['id']}", headers=bob_headers)
        assert forbidden.status_code == 403
        assert forbidden.json()['code'] == 'forbidden'

        owner = client.get(f"/api/v1/submissions/{created['id']}", headers=alice_headers)
        assert owner.status_code == 200
        assert owner.json()['id'] == created['id']
