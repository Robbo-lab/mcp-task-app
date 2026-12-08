from datetime import datetime

from sqlalchemy.orm import Session

from app.core.exceptions import APIException
from app.data.database_objects import DBTask
from app.data.pydantic_objects import PLTask, TaskType
from app.services.database import DataBaseMethods


class TaskHandler:
    """
    Creates, finds, updates and deletes tasks.

    Every method is a class method, so call them on the class itself,
    for example ``TaskHandler.get_task(db, "Task1")``.
    """

    @classmethod
    def create_task(
        cls, name: str, _type: str, description: str, completed: bool = False
    ) -> PLTask:
        """
        Builds a new task. It isn't saved to the database.

        Args:
            name (str): Name of the task
            _type (str): Type of the task
            description (str): What the task is
            completed (bool): Whether the task is done. Defaults to False.

        Returns:
            PLTask: The new task
        """
        return PLTask(
            name=name, type=_type, description=description, completed=completed
        )

    @classmethod
    def add_task_to_db(cls, db: Session, task: PLTask):
        """
        Saves a task to the database.

        If the task has no start time, it is set to now.

        Args:
            db (Session): Database session
            task (PLTask): The task to save

        Returns:
            PLTask: The same task, with its new id set

        Raises:
            HTTPException: 404 if a task with the same name already exists
        """
        # print(db) # debug print
        new_task_obj = DBTask(
            id=task.id or None,
            name=task.name,
            type=task.type,
            description=task.description,
            completed=task.completed or False,
            task_started=task.task_started or datetime.now(),
        )

        new_task_obj = DataBaseMethods.add_object(db, new_task_obj)

        if not new_task_obj:
            raise Exception("No new task obj")

        task.id = new_task_obj.id  # ty: ignore

        return task

    @classmethod
    def delete_task(cls, db: Session, name_or_id: int | str):
        """
        Deletes a task.

        Args:
            db (Session): Database session
            name_or_id (str, int): Name or id of the task

        Raises:
            APIException: 404 if the task doesn't exist
            TypeError: If name_or_id isn't a str or int
        """
        if isinstance(name_or_id, int):
            task = DataBaseMethods.get_object_by_id(db, DBTask, name_or_id)
        elif isinstance(name_or_id, str):
            task = DataBaseMethods.get_object_by_name(db, DBTask, name_or_id)
        else:
            raise TypeError("name_or_id must be either a name or an id")

        if task:
            DataBaseMethods.delete_object(db, task)
        else:
            raise APIException(status_code=404, detail="Task not found")

    @classmethod
    def get_task(cls, db: Session, name_or_id: str | int) -> PLTask | None:
        """
        Retrieve a task by either its name or ID.

        Args:
            db (Session): Database session.
            name_or_id (str | int): Name or ID of the task.

        Returns:
            PLTask | None: The retrieved task or None if not found.
        """
        if isinstance(name_or_id, str):
            return cls.get_task_by_name(db, name_or_id)

        if isinstance(name_or_id, int):
            return cls.get_task_by_id(db, name_or_id)

        raise TypeError("name_or_id must be either a name or an id")

    @classmethod
    def get_task_by_name(cls, db: Session, name: str) -> PLTask | None:
        """This method gets a task by its name."""
        dbtask = DataBaseMethods.get_object_by_name(db, DBTask, name)
        if dbtask:
            return cls.__from_db_to_pl(dbtask)
        return None

    @classmethod
    def get_task_by_id(cls, db: Session, task_id: int) -> PLTask | None:
        """This method gets a task by ID."""
        dbtask = DataBaseMethods.get_object_by_id(db, DBTask, task_id)
        if dbtask:
            return cls.__from_db_to_pl(dbtask)
        return None

    @classmethod
    def list_tasks(cls, db: Session, task_type: TaskType | None = None) -> list[PLTask]:
        """
        Retrieve all tasks or filter tasks by category.

        Args:
            db (Session): Database session.
            task_type (TaskType | None): Optional task category filter.

        Returns:
            list[PLTask]: List of tasks matching the filter,
                or all tasks if no filter is provided.
        """
        tasks = DataBaseMethods.query_db(db, DBTask, "type", task_type)
        new_list = []

        for task in tasks:
            new_list.append(cls.__from_db_to_pl(task))

        return new_list

    @classmethod
    def complete_task(cls, db: Session, task: PLTask):
        """
        Marks a task as done and sets its end time to now.

        Args:
            db (Session): Database session
            task (PLTask): The task to complete. It must have an id.

        Returns:
            PLTask: The same task, now marked as done

        Raises:
            APIException: 400 if the task has no id, 404 if it doesn't
                exist, 500 if saving fails
        """
        task.completed = True
        task.task_ended = datetime.now()

        if task.id is None:
            raise APIException(status_code=400, detail="task id is required")
        dbtask = DataBaseMethods.get_object_by_id(db, DBTask, task.id)

        if dbtask:
            try:
                dbtask.completed = True  # ty: ignore
                dbtask.task_ended = task.task_ended  # ty: ignore

                db.commit()
                return task
            except Exception as err:
                raise APIException(status_code=500, detail=str(err)) from err
        else:
            raise APIException(status_code=404, detail="Task not found")

    @classmethod
    def update_task(cls, db: Session, name_or_id: int | str, updates: PLTask) -> PLTask:
        """
        Updates a task.

        Only the fields you set on ``updates`` change. For example,
        ``PLTask(description="New text")`` changes only the description.
        The id can't be changed.

        Args:
            db (Session): Database session
            name_or_id (str, int): Current name or id of the task
            updates (PLTask): The fields to change

        Returns:
            PLTask: The updated task

        Raises:
            APIException: 404 if the task doesn't exist, 409 if the new
                name is taken, 500 if saving fails
        """
        dbtask = cls.__find_dbtask(db, name_or_id)
        if not dbtask:
            raise APIException(status_code=404, detail="Task not found")

        changes = updates.model_dump(exclude_unset=True, exclude={"id"})

        new_name = changes.get("name")
        if new_name is not None and new_name != dbtask.name:
            existing = DataBaseMethods.get_object_by_name(db, DBTask, new_name)
            if existing:
                raise APIException(
                    status_code=409,
                    detail=f"A task named '{new_name}' already exists",
                )

        try:
            for field, value in changes.items():
                setattr(dbtask, field, value)
            db.commit()
            db.refresh(dbtask)
        except Exception as err:
            db.rollback()
            raise APIException(status_code=500, detail=str(err)) from err

        return cls.__from_db_to_pl(dbtask)

    @classmethod
    def task_run_duration(cls, task: PLTask):
        """
        Works out how long a finished task took.

        Args:
            task (PLTask): A task with both a start and end time

        Returns:
            float: The time taken, in seconds

        Raises:
            APIException: 500 if the task hasn't finished
        """
        if task.task_started and task.task_ended:
            time_elapsed = task.task_ended - task.task_started
            return time_elapsed.total_seconds()
        raise APIException(status_code=500, detail="Task hasn't finished running")

    @classmethod
    def __find_dbtask(cls, db: Session, name_or_id: int | str) -> DBTask | None:
        """Finds a database task by name or id. Returns None if not found."""
        if isinstance(name_or_id, int):
            return DataBaseMethods.get_object_by_id(db, DBTask, name_or_id)
        if isinstance(name_or_id, str):
            return DataBaseMethods.get_object_by_name(db, DBTask, name_or_id)
        raise TypeError("name_or_id must be either a name or an id")

    @classmethod
    def __from_db_to_pl(cls, dbtask: DBTask):
        """Turns a database task into a PLTask."""
        return PLTask.model_validate(dbtask)
