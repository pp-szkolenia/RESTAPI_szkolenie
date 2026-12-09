from fastapi.testclient import TestClient


def test_replace_task(client: TestClient, new_task: dict):
    response = client.put("/tasks/1", json=new_task)

    assert response.status_code == 200
    assert response.json()["new_value"]["title"] == new_task["title"]
