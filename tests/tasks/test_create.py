from fastapi.testclient import TestClient


def test_create_task(client: TestClient, new_task: dict):
    response = client.post("/tasks", json=new_task)

    assert response.status_code == 201
    assert "task_id" in list(response.json()["details"].keys())


def test_create_invalid_task(client: TestClient, new_task: dict):
    new_task["priority"] = "invalid_value"
    response = client.post("/tasks", json=new_task)
    assert response.status_code == 422


def test_create_tasks_bulk(client: TestClient, new_task: dict):
    payload = [new_task, {"title": "Opis zadania"}]
    response = client.post("/tasks/bulk", json=payload)
    assert response.status_code == 201
    assert response.json()["count"] == 2
