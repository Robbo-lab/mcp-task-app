import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.routes.route_tasks import task_router
from app.services.database import LocalSession, clear_table
from app.data.database_objects import DBTask

app = FastAPI()
app.include_router(task_router)
client = TestClient(app)
@pytest.fixture(autouse=True)
def setup_database():
    with LocalSession() as session:
        if session.get_bind().url.database != "./test_issue11.db":
            pytest.fail("REST tests must use the dedicated test database.")

        clear_table(session, DBTask)

def test_get_task_by_name_missing_name():
    response = client.get("/get-name")
    assert response.status_code == 422

def test_get_id_missing():
    response = client.get("/get-id")
    assert response.status_code == 422

def test_get_id_invalid():
    response = client.get("/get-id", params={"task_id": "abc"})
    assert response.status_code == 422

def test_delete_task_missing_name():
    response = client.post("/delete")
    assert response.status_code == 422

def test_complete_task_missing_name():
    response = client.post("/complete")
    assert response.status_code == 422

def test_task_list_invalid_type():
    response = client.get("/task-list", params={"task_type": "Pending"})
    assert response.status_code == 422

def test_get_name_nonexistent():
    response = client.get("/get-name", params={"name": "Task99"})
    assert response.status_code == 404

def test_get_id_nonexistent():
    response = client.get("/get-id", params={"task_id": 999})
    assert response.status_code == 404

def test_delete_task_nonexistent():
    response = client.post("/delete", params={"name": "Task99"})
    assert response.status_code == 404

def test_complete_task_nonexistent():
    response = client.post("/complete", params={"name": "Task99"})
    assert response.status_code == 404

def test_task_list_without_filter():
    response = client.get("/task-list")
    assert response.status_code == 200
    assert response.json() == []
