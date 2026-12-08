import pytest
from pydantic import ValidationError

from app.data.pydantic_objects import TaskType
from app.mcp.mcp_tools.task_manager import (
    CompleteTaskInput,
    DeleteTaskByNameInput,
    GetTaskByIdInput,
    GetTaskByNameInput,
    ListTasksInput,
)


def test_get_task_by_name_missing_name():
    with pytest.raises(ValidationError):
        GetTaskByNameInput.model_validate({})


def test_get_task_by_name_null_name():
    with pytest.raises(ValidationError):
        GetTaskByNameInput.model_validate({"name": None})


def test_get_task_by_name_invalid_name():
    with pytest.raises(ValidationError):
        GetTaskByNameInput.model_validate({"name": 123})


def test_get_task_by_id_missing_id():
    with pytest.raises(ValidationError):
        GetTaskByIdInput.model_validate({})


def test_get_task_by_id_null_id():
    with pytest.raises(ValidationError):
        GetTaskByIdInput.model_validate({"id": None})


def test_get_task_by_id_invalid_id():
    with pytest.raises(ValidationError):
        GetTaskByIdInput.model_validate({"id": "abc"})


def test_delete_task_missing_name():
    with pytest.raises(ValidationError):
        DeleteTaskByNameInput.model_validate({})


def test_delete_task_null_name():
    with pytest.raises(ValidationError):
        DeleteTaskByNameInput.model_validate({"name": None})


def test_complete_task_missing_name():
    with pytest.raises(ValidationError):
        CompleteTaskInput.model_validate({})


def test_complete_task_null_name():
    with pytest.raises(ValidationError):
        CompleteTaskInput.model_validate({"name": None})


def test_list_tasks_without_filter():
    result = ListTasksInput()
    assert result.task_type is None


def test_list_tasks_agriculture():
    result = ListTasksInput.model_validate({"task_type": "Agriculture"})
    assert result.task_type == TaskType.AGRICULTURE


def test_list_tasks_construction():
    result = ListTasksInput.model_validate({"task_type": "Construction"})
    assert result.task_type == TaskType.CONSTRUCTION


def test_list_tasks_null_type():
    result = ListTasksInput(task_type=None)
    assert result.task_type is None


def test_list_tasks_invalid_type():
    with pytest.raises(ValidationError):
        ListTasksInput.model_validate({"task_type": "Pending"})
