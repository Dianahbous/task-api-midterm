
def test_create_task_success(client):
    response = client.post("/tasks", json={"title": "Learn Docker"})
    assert response.status_code == 201
    body = response.json()
    assert body["id"] > 0
    assert body["title"] == "Learn Docker"
    assert body["status"] == "todo"


def test_create_task_invalid_title(client):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422


def test_update_task_status(client):
    response = client.post("/tasks", json={"title": "Learn CI"})
    assert response.status_code == 201
    task_id = response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}", json={"status": "done"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "done"


def test_delete_nonexistent_task(client):
    response = client.delete("/tasks/999")
    assert response.status_code == 404


def test_create_task_title_too_long(client):
    response = client.post("/tasks", json={"title": "a" * 121})
    assert response.status_code == 422

