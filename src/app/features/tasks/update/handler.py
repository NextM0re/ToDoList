from uuid import UUID

from pydantic import MISSING
from sqlalchemy import inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.category import Category
from app.domain.entities.task import Task
from app.domain.exceptions.base import NotFoundError

from .schemas import UpdateTaskRequest


async def handle(
    user_id: UUID, task_id: int, data: UpdateTaskRequest, session: AsyncSession
) -> Task:
    """Checks that the user owns the task and any new category."""
    tasks = inspect(Task).columns
    categories = inspect(Category).columns

    query = (
        select(Task)
        .join(Category)
        .where(tasks.id == task_id, categories.user_id == user_id)
        .with_for_update(of=Task)
    )
    task = await session.scalar(query)
    if task is None:
        raise NotFoundError()

    if (
        data.category_id is not MISSING
        and data.category_id != task.category_id
    ):
        category_query = (
            select(categories.id)
            .where(
                categories.id == data.category_id,
                categories.user_id == user_id,
            )
            .with_for_update(read=True)
        )
        if await session.scalar(category_query) is None:
            raise NotFoundError()

        task.category_id = data.category_id

    if data.name is not MISSING:
        task.name = data.name
    # None clears the description. MISSING leaves it untouched.
    if data.description is not MISSING:
        task.description = data.description
    if data.status is not MISSING:
        task.status = data.status

    await session.commit()

    return task
