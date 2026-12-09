from fastapi.testclient import TestClient


def test_root_returns_app_info(client: TestClient):
    response = client.get("/")

    assert response.status_code == 200
    assert list(response.json().keys()) == ["message", "docs_url"]


def test_health(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
