from fastapi.testclient import TestClient


def test_get_tasks(client: TestClient):
    response = client.get("/tasks")
    assert response.status_code == 200


def test_filters(client: TestClient):
    response = client.get("/tasks", params={"owner_id": 2})
    assert response.json()["count"] == 2
