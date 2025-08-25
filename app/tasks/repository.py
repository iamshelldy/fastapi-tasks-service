from sqlalchemy.ext.asyncio import AsyncSession


class TaskRepository:
    """
    Repository for Task entities.

    Provides methods to interact with the tasks table using the provided
    SQLAlchemy AsyncSession. All changes are managed via UnitOfWork.
    """

    def __init__(self, session: AsyncSession):
        self.__session = session
