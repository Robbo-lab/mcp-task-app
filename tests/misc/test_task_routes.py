from fastapi.testclient import TestClient

from main import app

HTTP_OK = 200
HTTP_NOT_FOUND = 404
HTTP_UNPROCESSABLE_ENTITY = 422


def test_get_task_by_name_not_found():
    client = TestClient(app)

    response = client.get("/tasks/by-name/NonExistentTask")
    assert response.status_code == HTTP_NOT_FOUND
    assert response.json() == {
        "detail": "Task with name 'NonExistentTask' could not be found."
    }


def test_get_task_by_id_not_found():
    client = TestClient(app)

    response = client.get("/tasks/999999")
    assert response.status_code == HTTP_NOT_FOUND
    assert response.json() == {"detail": "Task with id '999999' could not be found."}


def test_list_tasks():
    client = TestClient(app)

    response = client.get("/tasks")
    assert response.status_code == HTTP_OK
    assert isinstance(response.json(), list)


def _has_route(path: str, method: str) -> bool:
    # Check the OpenAPI schema, not app.routes: since FastAPI 0.137, included
    # routers stay nested in app.routes instead of being flattened into it.
    return method.lower() in app.openapi()["paths"].get(path, {})


def test_post_route_exists():
    assert _has_route("/tasks", "POST")


def test_delete():
    assert _has_route("/tasks/by-name/{name}", "DELETE")


def test_complete_tasks():
    assert _has_route("/tasks/by-name/{name}/complete", "PATCH")


def test_get_id_invalid():
    client = TestClient(app)

    response = client.get("/tasks/abc")
    assert response.status_code == HTTP_UNPROCESSABLE_ENTITY


def test_task_list_invalid_type():
    client = TestClient(app)

    response = client.get("/tasks", params={"task_type": "Pending"})
    assert response.status_code == HTTP_UNPROCESSABLE_ENTITY


def test_delete_task_nonexistent():
    client = TestClient(app)

    response = client.delete("/tasks/by-name/Task99")
    assert response.status_code == HTTP_NOT_FOUND


def test_complete_task_nonexistent():
    client = TestClient(app)

    response = client.patch("/tasks/by-name/Task99/complete")
    assert response.status_code == HTTP_NOT_FOUND


def test_get_task_by_name_required_parameter():
    parameters = app.openapi()["paths"]["/tasks/by-name/{name}"]["get"]["parameters"]

    parameter = next(p for p in parameters if p["name"] == "name")

    assert parameter["required"] is True
    assert parameter["in"] == "path"
    assert parameter["description"]


def test_get_task_by_id_required_parameter():
    parameters = app.openapi()["paths"]["/tasks/{task_id}"]["get"]["parameters"]

    parameter = next(p for p in parameters if p["name"] == "task_id")

    assert parameter["required"] is True
    assert parameter["in"] == "path"
    assert parameter["description"]
    assert parameter["schema"]["type"] == "integer"


def test_delete_task_required_parameter():
    parameters = app.openapi()["paths"]["/tasks/by-name/{name}"]["delete"]["parameters"]

    parameter = next(p for p in parameters if p["name"] == "name")

    assert parameter["required"] is True
    assert parameter["in"] == "path"
    assert parameter["description"]
    assert parameter["schema"]["type"] == "string"


def test_complete_task_required_parameter():
    parameters = app.openapi()["paths"]["/tasks/by-name/{name}/complete"]["patch"][
        "parameters"
    ]

    parameter = next(p for p in parameters if p["name"] == "name")

    assert parameter["required"] is True
    assert parameter["in"] == "path"
    assert parameter["description"]
