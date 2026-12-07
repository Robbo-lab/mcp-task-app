from fastapi.testclient import TestClient

from main import app

HTTP_OK = 200
HTTP_NOT_FOUND = 404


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
