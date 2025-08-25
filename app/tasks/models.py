from sqlalchemy import String, Enum
from sqlalchemy.orm import Mapped, mapped_column

from app.models import Base
from app.tasks.enums import TaskStatus


class Task(Base):
    title: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    description: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[TaskStatus] = mapped_column(
        Enum(TaskStatus), nullable=False, default=TaskStatus.TODO
    )
