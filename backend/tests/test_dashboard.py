from fastapi.testclient import TestClient

from tests.test_auth import _build_auth_client


def _register_and_headers(client: TestClient) -> dict[str, str]:
    response = client.post(
        '/api/v1/auth/register',
        json={
            'full_name': 'Katherine Johnson',
            'email': 'katherine@example.com',
            'password': 'Password123',
        },
    )
    assert response.status_code == 201
    token = response.json()['access_token']
    return {'Authorization': f'Bearer {token}'}


def test_dashboard_summary_requires_authentication() -> None:
    with _build_auth_client() as client:
        response = client.get('/api/v1/dashboard/summary')
        assert response.status_code == 401


def test_dashboard_summary_returns_topics_and_totals() -> None:
    with _build_auth_client() as client:
        headers = _register_and_headers(client)
        response = client.get('/api/v1/dashboard/summary', headers=headers)

        assert response.status_code == 200
        payload = response.json()
        assert payload['overall']['total_topics'] == 11
        assert payload['overall']['total_problems'] == 55
        assert payload['overall']['solved_problems'] == 0
        assert len(payload['topics']) == 11
        assert sum(item['total'] for item in payload['difficulty_breakdown']) == 55
        assert payload['recent_activity'] == []
