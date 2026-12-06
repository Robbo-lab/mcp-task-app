import pytest
from pydantic import ValidationError

from app.mcp.mcp_tools.task_manager import (
    GetTaskByNameInput,
    GetTaskByIdInput,
    DeleteTaskByNameInput,
    CompleteTaskInput,
    ListTasksInput,
)
from app.data.pydantic_objects import TaskType


def test_get_task_by_name_missing_name():
    with pytest.raises(ValidationError):
        GetTaskByNameInput()


def test_get_task_by_name_null_name():
    with pytest.raises(ValidationError):
        GetTaskByNameInput(name=None)


def test_get_task_by_name_invalid_name():
    with pytest.raises(ValidationError):
        GetTaskByNameInput(name=123)


def test_get_task_by_id_missing_id():
    with pytest.raises(ValidationError):
        GetTaskByIdInput()


def test_get_task_by_id_null_id():
    with pytest.raises(ValidationError):
        GetTaskByIdInput(id=None)


def test_get_task_by_id_invalid_id():
    with pytest.raises(ValidationError):
        GetTaskByIdInput(id="abc")


def test_delete_task_missing_name():
    with pytest.raises(ValidationError):
        DeleteTaskByNameInput()


def test_delete_task_null_name():
    with pytest.raises(ValidationError):
        DeleteTaskByNameInput(name=None)


def test_complete_task_missing_name():
    with pytest.raises(ValidationError):
        CompleteTaskInput()


def test_complete_task_null_name():
    with pytest.raises(ValidationError):
        CompleteTaskInput(name=None)


def test_list_tasks_without_filter():
    result = ListTasksInput()
    assert result.task_type is None


def test_list_tasks_agriculture():
    result = ListTasksInput(task_type="Agriculture")
    assert result.task_type == TaskType.AGRICULTURE


def test_list_tasks_construction():
    result = ListTasksInput(task_type="Construction")
    assert result.task_type == TaskType.CONSTRUCTION


def test_list_tasks_null_type():
    result = ListTasksInput(task_type=None)
    assert result.task_type is None


def test_list_tasks_invalid_type():
    with pytest.raises(ValidationError):
        ListTasksInput(task_type="Pending")
