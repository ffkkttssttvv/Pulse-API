from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app import crud
from app.models.task import Priority, Task, TaskStatus
from app.models.user import User
from app.schemas.task import TaskCreate, TaskUpdate


async def create_task(db: AsyncSession, user: User, data: TaskCreate) -> Task:
    return await crud.task.create(db, owner_id=user.id, data=data)


async def get_owned_task(db: AsyncSession, user: User, task_id: int) -> Task:
    task = await crud.task.get(db, task_id)
    if task is None or task.owner_id != user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Task not found"
        )
    return task


async def list_tasks(
    db: AsyncSession,
    user: User,
    *,
    skip: int,
    limit: int,
    task_status: TaskStatus | None,
    priority: Priority | None,
    order_by: str,
) -> list[Task]:
    return await crud.task.get_many(
        db,
        owner_id=user.id,
        skip=skip,
        limit=limit,
        status=task_status,
        priority=priority,
        order_by=order_by,
    )


async def update_task(db: AsyncSession, task: Task, data: TaskUpdate) -> Task:
    return await crud.task.update(db, task, data)


async def delete_task(db: AsyncSession, task: Task) -> None:
    await crud.task.delete(db, task)