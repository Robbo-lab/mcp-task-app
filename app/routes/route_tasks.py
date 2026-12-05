from typing import Annotated

from fastapi import Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.task_handler import TaskHandler
from app.data.pydantic_objects import PLTask, TaskType
from app.routes.router_handler import Router
from app.services.database import get_session_api

task_router = Router.task_router


@task_router.get("/get-name", response_model=PLTask)
def get_task_by_name(
    session: Annotated[Session, Depends(get_session_api)],
    name: Annotated[str, Query(description="Exact name of the task to retrieve.")]
) -> PLTask:
    task = TaskHandler.get_task_by_name(session, name)


    if task is None:
        raise HTTPException(
            status_code=404, detail=f"Task with name '{name}' could not be found."
        )

    return task


@task_router.get("/get-id", response_model=PLTask)
def get_task_by_id(
    session: Annotated[Session, Depends(get_session_api)],
    task_id: Annotated[int, Query(description="Unique ID of the task to retrieve.")]
) -> PLTask:
    task = TaskHandler.get_task_by_id(session, task_id)

    if task is None:
        raise HTTPException(
            status_code=404, detail=f"Task with id '{task_id}' could not be found."
        )

    return task


@task_router.post("/delete")
def delete_task_by_name(
    session: Annotated[Session, Depends(get_session_api)],
    name: Annotated[str, Query(description="Exact name of the task to delete.")]
):
    deleted = TaskHandler.delete_task(session, name)

    if not deleted:
        raise HTTPException(
            status_code=404,
        detail=f"Task with name '{name}' could not be found."
        )

@task_router.post("/add")
def create_task(
    session: Annotated[Session, Depends(get_session_api)], task: PLTask | None = None
) -> PLTask:
    try:
        if task is None:
            raise HTTPException(status_code=400, detail="task is required")
        task = TaskHandler.add_task_to_db(session, task)
    except Exception as e:
        raise e
    return task


@task_router.get("/task-list")
def filter_task_by_type(
    session: Annotated[Session, Depends(get_session_api)],
    task_type: Annotated[
    TaskType | None,
    Query(description="Task category to filter by. Omit to retrieve all tasks.")
] = None
) -> list[PLTask]:
    return TaskHandler.list_tasks(session, task_type)

@task_router.post("/complete")
def complete_task(
    session: Annotated[Session, Depends(get_session_api)],
    name: Annotated[str, Query(description="Exact name of the task to mark as completed.")]
) -> PLTask:
    task = TaskHandler.get_task_by_name(session, name)
    if task is None:
        raise HTTPException(
            status_code=404, detail=f"Task with name '{name}' could not be found."
        )
    return TaskHandler.complete_task(session, task)
