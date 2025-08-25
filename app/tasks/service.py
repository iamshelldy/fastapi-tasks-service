from functools import wraps
from uuid import UUID

from fastapi import HTTPException
from sqlalchemy.exc import NoResultFound

from app.tasks.schemas import TaskCreate, TaskRead, TaskPartialUpdate
from app.uow import UnitOfWork


def handle_not_found(func: callable) -> callable:
    """
    Decorator to catch NoResultFound and throw HTTPException 404.
    """
    @wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except NoResultFound:
            raise HTTPException(status_code=404, detail="Task not found")
    return wrapper


async def create(uow: UnitOfWork, task_data: TaskCreate) -> TaskRead:
    return await uow.tasks.create(**task_data.model_dump())


async def get_list(uow: UnitOfWork, page: int, limit: int) -> list[TaskRead]:
    return await uow.tasks.get_list(page, limit)


@handle_not_found
async def get_by_id(uow: UnitOfWork, task_id: UUID) -> TaskRead:
    return await uow.tasks.get_by_id(task_id)


@handle_not_found
async def update(
        uow: UnitOfWork, task_id: UUID,
        task_data: TaskCreate | TaskPartialUpdate
) -> TaskRead:
    return await uow.tasks.update(
        task_id, task_data.model_dump(exclude_none=True)
    )


@handle_not_found
async def delete(uow: UnitOfWork, task_id: UUID) -> None:
    return await uow.tasks.delete(task_id)
