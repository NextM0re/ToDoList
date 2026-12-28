from uuid import UUID

from asyncpg.exceptions import UniqueViolationError
from sqlalchemy import inspect, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.category import Category
from app.domain.exceptions.base import ForbiddenError, NotFoundError
from app.domain.exceptions.category import CategoryAlreadyExistsError


async def handle(
    user_id: UUID, category_id: int, name: str, session: AsyncSession
) -> Category:
    """Locks the user's category and checks that it can be renamed."""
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

    category.name = name

    try:
        await session.commit()
    except IntegrityError as exc:
        error = exc.driver_exception
        if isinstance(error, UniqueViolationError):
            raise CategoryAlreadyExistsError() from exc
        raise

    return category
