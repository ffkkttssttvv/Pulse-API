from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Priority, Task, TaskStatus
from app.schemas.task import TaskCreate, TaskUpdate


async def get(db: AsyncSession, task_id: int) -> Task | None:
    return await db.get(Task, task_id)


async def get_many(
    db: AsyncSession,
    owner_id: int,
    *,
    skip: int = 0,
    limit: int = 20,
    status: TaskStatus | None = None,
    priority: Priority | None = None,
    order_by: str = "created_at",
) -> list[Task]:
    stmt = select(Task).where(Task.owner_id == owner_id)
    if status is not None:
        stmt = stmt.where(Task.status == status)
    if priority is not None:
        stmt = stmt.where(Task.priority == priority)
    column = getattr(Task, order_by)
    stmt = stmt.order_by(column.desc()).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return list(result.scalars().all())


async def count(db: AsyncSession, owner_id: int) -> int:
    result = await db.execute(
        select(func.count()).select_from(Task).where(Task.owner_id == owner_id)
    )
    return result.scalar_one()


async def create(db: AsyncSession, owner_id: int, data: TaskCreate) -> Task:
    task = Task(owner_id=owner_id, **data.model_dump())
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task


async def update(db: AsyncSession, task: Task, data: TaskUpdate) -> Task:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    await db.commit()
    await db.refresh(task)
    return task


async def delete(db: AsyncSession, task: Task) -> None:
    await db.delete(task)
    await db.commit()