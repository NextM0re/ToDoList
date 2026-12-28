from uuid import UUID

from sqlalchemy import inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.category import Category

from .schemas import GetCategoryResponse


async def handle(
    user_id: UUID, session: AsyncSession
) -> list[GetCategoryResponse]:
    """Fetches the user's categories, including those with no tasks."""
    categories = inspect(Category).columns

    query = (
        select(categories.id, categories.name, categories.is_default)
        .where(categories.user_id == user_id)
        .order_by(categories.is_default.desc(), categories.id)
    )
    rows = (await session.execute(query)).mappings().all()

    return [GetCategoryResponse.model_validate(row) for row in rows]
