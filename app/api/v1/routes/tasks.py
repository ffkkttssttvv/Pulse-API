from typing import Literal

from fastapi import APIRouter, Query, status
from sqlalchemy import delete  # <--- ВАЖНО: Добавлен импорт delete

from app.api.v1.deps import CurrentUser, DbSession
from app.models.task import Priority, Task, TaskStatus
from app.schemas.task import TaskCreate, TaskRead, TaskUpdate
from app.services import task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])

ORDERABLE = Literal["created_at", "due_date", "priority"]


@router.get("", response_model=list[TaskRead])
async def list_tasks(
    db: DbSession,
    user: CurrentUser,
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    status_: TaskStatus | None = Query(None, alias="status"),
    priority: Priority | None = None,
    order_by: ORDERABLE = "created_at",
):
    return await task_service.list_tasks(
        db,
        user,
        skip=skip,
        limit=limit,
        task_status=status_,
        priority=priority,
        order_by=order_by,
    )


@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(db: DbSession, user: CurrentUser, data: TaskCreate):
    return await task_service.create_task(db, user, data)


@router.delete("/completed", status_code=status.HTTP_204_NO_CONTENT, summary="Удалить выполненные задачи")
async def delete_completed_tasks(db: DbSession, user: CurrentUser):
    """Удаляет все задачи текущего пользователя, которые находятся в статусе 'done'."""
    stmt = delete(Task).where(Task.owner_id == user.id, Task.status == TaskStatus.done)
    await db.execute(stmt)
    await db.commit()


@router.get("/{task_id}", response_model=TaskRead)
async def get_task(db: DbSession, user: CurrentUser, task_id: int):
    return await task_service.get_owned_task(db, user, task_id)


@router.patch("/{task_id}", response_model=TaskRead)
async def update_task(
    db: DbSession, user: CurrentUser, task_id: int, data: TaskUpdate
):
    task = await task_service.get_owned_task(db, user, task_id)
    return await task_service.update_task(db, task, data)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(db: DbSession, user: CurrentUser, task_id: int):
    task = await task_service.get_owned_task(db, user, task_id)
    await task_service.delete_task(db, task)