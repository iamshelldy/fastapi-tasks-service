from uuid import UUID

from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import SETTINGS
from app.tasks.enums import TaskStatus
from app.tasks.models import Task


class TaskRepository:
    """
    Repository for Task entities.

    Provides methods to interact with the tasks table using the provided
    SQLAlchemy AsyncSession. All changes are managed via UnitOfWork.
    """

    def __init__(self, session: AsyncSession):
        self.__session = session

    async def create(
            self, title: str, description: str, status: TaskStatus,
            id: UUID | None = None,
    ) -> Task:
        if id is None:
            task = Task(title=title, description=description, status=status)
        else:
            task = Task(
                title=title, description=description, status=status, id=id
            )
        self.__session.add(task)
        await self.__session.flush()
        return task

    async def get_list(self, page: int, limit: int) -> list[Task]:
        # 'limit' will be in diapason [1; SETTINGS.PAGINATION_LIMIT]
        limit = min(max(1, limit), SETTINGS.PAGINATION_LIMIT)

        q = (
            select(Task)
            .order_by(desc(Task.created_at))
            .limit(limit)
            .offset((page - 1) * limit)
        )

        result = await self.__session.execute(q)
        return result.scalars().all()

    async def get(self, **filters) -> Task:
        q = select(Task).filter_by(**filters)

        result = await self.__session.execute(q)
        return result.scalar_one()

    async def get_by_id(self, task_id: UUID) -> Task:
        return await self.get(id=task_id)

    async def update(self, task_id: UUID, task_data: dict) -> Task:
        task = await self.get_by_id(task_id=task_id)

        for k, v in task_data.items():
            setattr(task, k, v)

        await self.__session.flush()
        return task

    async def delete(self, task_id: UUID) -> None:
        task = await self.get_by_id(task_id=task_id)

        await self.__session.delete(task)
        await self.__session.flush()
