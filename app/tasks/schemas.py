from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, model_validator, Field

from app.tasks.enums import TaskStatus


class Message(BaseModel):
    """
    Generic response message.

    Attributes:
        detail (str | None): Optional error message.
        message (str | None): Optional short summary message.
    """

    detail: str | None = None
    message: str | None = None


class TaskCreate(BaseModel):
    """
    Schema for creating a new task.
    """

    title: str = Field(
        ..., min_length=1, max_length=100, description="Title of the task"
    )
    description: str = Field(
        ..., min_length=1, max_length=500, description="Detailed description"
    )
    status: TaskStatus = Field(
        default=TaskStatus.TODO, description="Task status"
    )

    model_config = {
        "extra": "forbid"
    }


class TaskPartialUpdate(BaseModel):
    """
    Schema for partial update of a task. All fields may be None.
    """

    title: str | None = Field(
        None, min_length=1, max_length=100, description="Title of the task"
    )
    description: str | None = Field(
        None, min_length=1, max_length=500, description="Detailed description"
    )
    status: TaskStatus | None = Field(None, description="Task status")

    model_config = {
        "extra": "forbid"
    }

    @model_validator(mode="before")
    def check_at_least_one_field_provided(cls, values):
        if not any(values.values()):
            raise ValueError("At least one field must be provided")
        return values


class TaskRead(BaseModel):
    """
    Schema for reading a task from the database.
    """

    id: UUID
    title: str
    description: str
    status: TaskStatus
    created_at: datetime
