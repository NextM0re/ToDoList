from uuid import UUID

from sqlalchemy import delete, inspect
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.category import Category
from app.domain.entities.task import Task
from app.domain.exceptions.base import NotFoundError


async def handle(user_id: UUID, task_id: int, session: AsyncSession) -> None:
    """Checks category ownership as part of the delete query."""
    tasks = inspect(Task).columns
    categories = inspect(Category).columns

    query = (
        delete(Task)
        .where(
            tasks.id == task_id,
            tasks.category_id == categories.id,
            categories.user_id == user_id,
        )
        .returning(tasks.id)
    )
    if await session.scalar(query) is None:
        raise NotFoundError()

    await session.commit()
