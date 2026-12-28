from uuid import UUID

from sqlalchemy import inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.category import Category
from app.domain.entities.task import Task
from app.domain.exceptions.base import NotFoundError


async def handle(
    user_id: UUID,
    name: str,
    description: str | None,
    category_id: int | None,
    session: AsyncSession,
) -> Task:
    """Checks category ownership before saving the task."""
    categories = inspect(Category).columns

    query = (
        select(categories.id)
        .where(
            categories.user_id == user_id,
            categories.is_default.is_(True)
            if category_id is None
            else categories.id == category_id,
        )
        # Keep the category from being deleted until the task is saved.
        .with_for_update(read=True)
    )

    selected_category_id = await session.scalar(query)
    if selected_category_id is None:
        raise NotFoundError()

    task = Task(
        name=name, description=description, category_id=selected_category_id
    )
    session.add(task)
    await session.commit()

    return task
