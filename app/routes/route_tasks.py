
from typing import Annotated

from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.task_handler import TaskHandler
from app.data.pydantic_objects import PLTask
from app.repositories.database_task_repository import DatabaseTaskRepository
from app.routes.router_handler import Router
from app.services.database import get_session_api

task_router = Router.task_router


def get_task_handler(session: Session) -> TaskHandler:
    """Create a TaskHandler with a database repository.

    Args:
        session: The SQLAlchemy database session.

    Returns:
        A TaskHandler instance using the database repository.
    """
    repository: DatabaseTaskRepository = DatabaseTaskRepository(session)
    return TaskHandler(repository)


# Search for a task by name
@task_router.get(
    "/tasks/by-name/{name}",
    response_model=PLTask,
    operation_id="get_task_by_name_get_name_get",
)
def get_task_by_name(
    session: Annotated[Session, Depends(get_session_api)], name: str
) -> PLTask:
    """Retrieve a task by its name or return 404 if not found."""
    task = get_task_handler(session).get_task(name)

    if not task:
        raise HTTPException(
            status_code=404,
            detail=f"Task with name '{name}' could not be found.",
        )

    return task


# Search for a task by ID
@task_router.get(
    "/tasks/{task_id}",
    response_model=PLTask,
    operation_id="get_task_by_id_get_id_get",
)
def get_task_by_id(
    session: Annotated[Session, Depends(get_session_api)], task_id: int
) -> PLTask:
    """Retrieve a task by its ID or return 404 if not found."""
    task = get_task_handler(session).get_task(task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail=f"Task with id '{task_id}' could not be found.",
        )

    return task


# Delete a task by name
@task_router.delete(
    "/tasks/by-name/{name}",
    operation_id="delete_task_by_name_delete_post",
)
def delete_task_by_name(
    session: Annotated[Session, Depends(get_session_api)], name: str
) -> None:
    """Delete a task by its name."""
    get_task_handler(session).delete_task(name)


# Create a task
@task_router.post("/tasks", operation_id="create_task_add_post")
def create_task(
    session: Annotated[Session, Depends(get_session_api)], task: PLTask
) -> PLTask:
    """Create and save a new task."""
    return get_task_handler(session).add_task(task)


# List all tasks, with or without parameters
@task_router.get("/tasks", operation_id="filter_task_by_type_task_list_get")
def filter_task_by_type(
    session: Annotated[Session, Depends(get_session_api)],
    task_type: str | None = None,
) -> list[PLTask]:
    """List all tasks or filter them by type."""
    return get_task_handler(session).list_tasks(task_type)


# Complete a task by name
@task_router.patch(
    "/tasks/by-name/{name}/complete",
    operation_id="complete_task_complete_post",
)
def complete_task(
    session: Annotated[Session, Depends(get_session_api)], name: str
) -> PLTask:
    """Mark a task as completed using its name."""
    handler = get_task_handler(session)
    task = handler.get_task(name)

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return handler.complete_task(task)
