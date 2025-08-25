from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import async_session
from app.uow import UnitOfWork


async def get_session() -> AsyncSession:
    """
    Provide a SQLAlchemy async session for database operations.

    This function is intended to be used with FastAPI Depends, yielding
    a session that will be automatically closed after the request.

    Returns:
        AsyncSession: An async SQLAlchemy session.
    """

    async with async_session() as session:
        yield session


async def get_uow(session: AsyncSession = Depends(get_session)):
    """
    Provide a UnitOfWork instance for transactional operations.

    The UnitOfWork uses the provided session to manage
    transactions across multiple repositories. Commit or
    rollback is handled automatically.

    Args:
        session (AsyncSession): SQLAlchemy async session
                                provided by Depends.

    Yields:
        UnitOfWork: An async UnitOfWork instance.
    """

    async with UnitOfWork(session) as uow:
        yield uow
