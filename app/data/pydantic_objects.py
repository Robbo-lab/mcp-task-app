from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel


class TaskType(StrEnum):
    """Supported task categories for filtering."""

    AGRICULTURE = "Agriculture"
    CONSTRUCTION = "Construction"


# PLTask stands for Pydantic Task
class PLTask(BaseModel):
    model_config = {"from_attributes": True}

    id: int | None = None
    name: str | None = None
    type: str | None = None
    description: str | None = None
    completed: bool | None = False
    task_started: datetime | None = datetime.now()
    task_ended: datetime | None = None
