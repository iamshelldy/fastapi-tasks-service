from fastapi import APIRouter, status, Depends

from app.dependencies import get_uow
from app.tasks.schemas import (TaskRead, TaskCreate, Message, TaskUpdate,
                               TaskPartialUpdate)
from app.uow import UnitOfWork

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
async def create_task(
        task_data: TaskCreate, uow: UnitOfWork = Depends(get_uow),
) -> TaskRead:
    pass


@router.get("/")
async def get_tasks_list(uow: UnitOfWork = Depends(get_uow)) -> list[TaskRead]:
    pass


@router.get(
    "/{task_id}",
    responses={
        404: {"description": "Not found"},
    },
)
async def get_task(
        task_id: int, uow: UnitOfWork = Depends(get_uow),
) -> TaskRead:
    pass


@router.put(
    "/{task_id}",
    responses={
        404: {"description": "Not found"},
    },
)
async def update_task(
        task_id: int, task_data: TaskUpdate,
        uow: UnitOfWork = Depends(get_uow),
) -> TaskRead:
    pass


@router.patch(
    "/{task_id}",
    responses={
        404: {"description": "Not found"},
    },
)
async def update_task_partially(
        task_id: int, task_data: TaskPartialUpdate,
        uow: UnitOfWork = Depends(get_uow),
) -> TaskRead:
    pass


@router.delete(
    "/{task_id}",
    responses={
        404: {"description": "Not found"},
    },
    response_model_exclude_none=True,
)
async def delete_task(
        task_id: int, uow: UnitOfWork = Depends(get_uow),
) -> Message:
    pass
