from uuid import UUID

from fastapi import APIRouter, status, Depends

from app.config import SETTINGS
from app.dependencies import get_uow
from app.tasks.schemas import TaskRead, TaskCreate, Message, TaskPartialUpdate
from app.tasks import service
from app.uow import UnitOfWork


router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
)
async def create_task(
        task_data: TaskCreate, uow: UnitOfWork = Depends(get_uow),
) -> TaskRead:
    return await service.create(uow, task_data)


@router.get("")
async def get_tasks_list(
        page: int = 1, limit: int = SETTINGS.PAGINATION_LIMIT,
        uow: UnitOfWork = Depends(get_uow),
) -> list[TaskRead]:
    return await service.get_list(uow, page, limit)


@router.get(
    "/{task_id}",
    responses={
        404: {"description": "Not found"},
    },
)
async def get_task(
        task_id: UUID, uow: UnitOfWork = Depends(get_uow),
) -> TaskRead:
    return await service.get_by_id(uow, task_id)


@router.put(
    "/{task_id}",
    responses={
        404: {"description": "Not found"},
    },
)
async def update_task(
        task_id: UUID, task_data: TaskCreate,
        uow: UnitOfWork = Depends(get_uow),
) -> TaskRead:
    return await service.update(uow, task_id, task_data)


@router.patch(
    "/{task_id}",
    responses={
        404: {"description": "Not found"},
    },
)
async def update_task_partially(
        task_id: UUID, task_data: TaskPartialUpdate,
        uow: UnitOfWork = Depends(get_uow),
) -> TaskRead:
    return await service.update(uow, task_id, task_data)


@router.delete(
    "/{task_id}",
    responses={
        404: {"description": "Not found"},
    },
    response_model_exclude_none=True,
)
async def delete_task(
        task_id: UUID, uow: UnitOfWork = Depends(get_uow),
) -> Message:
    await service.delete(uow, task_id)
    return {"message": "Task deleted"}
