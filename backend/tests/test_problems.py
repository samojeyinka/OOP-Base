from fastapi.testclient import TestClient


def test_list_topics_returns_all_eleven(client: TestClient) -> None:
    response = client.get('/api/v1/topics')
    assert response.status_code == 200
    items = response.json()
    assert len(items) == 11
    assert items[0]['slug'] == 'classes-and-objects'
    assert items[0]['target_problem_count'] == 5
    assert items[0]['problem_count'] >= 1


def test_list_topics_filters_by_level(client: TestClient) -> None:
    response = client.get('/api/v1/topics?level=advanced')
    assert response.status_code == 200
    items = response.json()
    assert len(items) == 3
    assert all(item['level'] == 'advanced' for item in items)


def test_get_topic_not_found(client: TestClient) -> None:
    response = client.get('/api/v1/topics/nonexistent-topic')
    assert response.status_code == 404
    assert response.json()['code'] == 'not_found'


def test_list_problems_filters_and_searches(client: TestClient) -> None:
    all_response = client.get('/api/v1/problems')
    assert all_response.status_code == 200
    assert all_response.json()['total'] == 11

    by_topic = client.get('/api/v1/problems?topic=inheritance')
    assert by_topic.status_code == 200
    assert by_topic.json()['total'] == 1
    assert by_topic.json()['items'][0]['slug'] == 'vehicle-fleet-hierarchy'

    by_difficulty = client.get('/api/v1/problems?difficulty=beginner')
    assert by_difficulty.status_code == 200
    assert by_difficulty.json()['total'] == 4

    by_search = client.get('/api/v1/problems?search=dunder')
    assert by_search.status_code == 200
    assert by_search.json()['total'] == 1
    assert by_search.json()['items'][0]['slug'] == 'money-value-object'


def test_list_problems_pagination(client: TestClient) -> None:
    response = client.get('/api/v1/problems?page=2&page_size=4')
    assert response.status_code == 200
    payload = response.json()
    assert payload['total'] == 11
    assert payload['page'] == 2
    assert payload['page_size'] == 4
    assert len(payload['items']) == 4


def test_get_problem_detail_excludes_hidden_tests(client: TestClient) -> None:
    response = client.get('/api/v1/problems/library-book-model')
    assert response.status_code == 200
    payload = response.json()
    assert payload['slug'] == 'library-book-model'
    assert payload['starter_code']
    assert payload['requirements']
    assert payload['examples']
    assert payload['hints']
    assert 'hidden_tests' not in payload
    assert 'validation_config' not in payload
    assert 'reference_solution' not in payload


def test_get_problem_not_found(client: TestClient) -> None:
    response = client.get('/api/v1/problems/does-not-exist')
    assert response.status_code == 404
    assert response.json()['code'] == 'not_found'
