from unittest.mock import Mock, patch

import pytest
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.exceptions import APIException
from app.mcp.mcp_tools.task_manager import (
    DeleteTaskByNameInput,
    delete_task_tool,
)
from app.utils.get_principal import Principal


@pytest.fixture
def write_principal():
    return Principal(
        user_id="test-user",
        roles={"task.write"},
        scopes={"tasks:write"},
    )


def test_delete_existing_task(write_principal):
    session = Mock(spec=Session)
    body = DeleteTaskByNameInput(name="Task1")

    with patch("app.mcp.mcp_tools.task_manager.TaskHandler.delete_task") as mock_delete:
        result = delete_task_tool(session, write_principal, body)

        mock_delete.assert_called_once_with(session, "Task1")
        assert result.message == "Task 'Task1' was deleted"


def test_delete_nonexistent_task(write_principal):
    session = Mock(spec=Session)
    body = DeleteTaskByNameInput(name="Task1")

    with patch("app.mcp.mcp_tools.task_manager.TaskHandler.delete_task") as mock_delete:
        mock_delete.side_effect = APIException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

        result = delete_task_tool(session, write_principal, body)

        mock_delete.assert_called_once_with(session, "Task1")
        assert result.message == "Task 'Task1' was not found"


def test_delete_task_other_error(write_principal):
    session = Mock(spec=Session)
    body = DeleteTaskByNameInput(name="Task1")

    with patch("app.mcp.mcp_tools.task_manager.TaskHandler.delete_task") as mock_delete:
        mock_delete.side_effect = APIException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )

        with pytest.raises(APIException) as exc_info:
            delete_task_tool(session, write_principal, body)

        assert exc_info.value.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
        mock_delete.assert_called_once_with(session, "Task1")


def test_delete_task_without_permission():
    session = Mock(spec=Session)
    body = DeleteTaskByNameInput(name="Task1")
    principal = Principal(user_id="test-user")

    with patch("app.mcp.mcp_tools.task_manager.TaskHandler.delete_task") as mock_delete:
        with pytest.raises(HTTPException) as exc_info:
            delete_task_tool(session, principal, body)

        assert exc_info.value.status_code == status.HTTP_403_FORBIDDEN
        mock_delete.assert_not_called()
