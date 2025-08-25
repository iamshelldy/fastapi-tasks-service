from uuid import UUID

from pydantic import BaseModel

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

    title: str
    description: str
    status: TaskStatus | None = TaskStatus.TODO


class TaskUpdate(BaseModel):
    """
    Schema for full update of a task. All fields are required.
    """

    title: str
    description: str
    status: TaskStatus


class TaskPartialUpdate(BaseModel):
    """
    Schema for partial update of a task. All fields may be None.
    """

    title: str | None = None
    description: str | None = None
    status: TaskStatus | None = None


class TaskRead(BaseModel):
    """
    Schema for reading a task from the database.
    """

    id: UUID
    title: str
    description: str
    status: TaskStatus
