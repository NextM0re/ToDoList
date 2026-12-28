from uuid import UUID

from asyncpg.exceptions import UniqueViolationError
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.category import Category
from app.domain.exceptions.category import CategoryAlreadyExistsError


async def handle(user_id: UUID, name: str, session: AsyncSession) -> Category:
    """Saves the category or reports a name conflict."""
    category = Category(name=name, user_id=user_id)
    session.add(category)

    try:
        await session.commit()
    except IntegrityError as exc:
        error = exc.driver_exception
        if isinstance(error, UniqueViolationError):
            raise CategoryAlreadyExistsError() from exc
        raise

    return category
