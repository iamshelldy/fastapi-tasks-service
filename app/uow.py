from sqlalchemy.ext.asyncio import AsyncSession

from app.tasks.repository import TaskRepository


class UnitOfWork:
    """
    Unit of Work pattern for managing database transactions.

    Attributes:
        tasks (TaskRepository): Repository for Task entities.
        __session (AsyncSession): Shared SQLAlchemy async session for transaction.

    Usage:
        async with UnitOfWork(session) as uow:
            await uow.tasks.add(new_task)
            # commit is automatic if no exceptions
    """

    def __init__(self, session: AsyncSession):
        self.__session = session
        self.tasks = TaskRepository(session)

    async def commit(self):
        await self.__session.commit()

    async def rollback(self):
        await self.__session.rollback()

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            await self.rollback()
        else:
            await self.commit()
