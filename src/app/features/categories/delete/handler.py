from uuid import UUID

from sqlalchemy import inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.category import Category
from app.domain.exceptions.base import ForbiddenError, NotFoundError


async def handle(
    user_id: UUID, category_id: int, session: AsyncSession
) -> None:
    """Checks ownership. The database deletes the related tasks."""
    categories = inspect(Category).columns

    query = (
        select(Category)
        .where(categories.id == category_id, categories.user_id == user_id)
        .with_for_update()
    )
    category = await session.scalar(query)
    if category is None:
        raise NotFoundError()
    if category.is_default:
        raise ForbiddenError()

    await session.delete(category)
    await session.commit()
