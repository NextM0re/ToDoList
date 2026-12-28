from uuid import UUID

from asyncpg.exceptions import UniqueViolationError
from sqlalchemy import func, inspect, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.category import Category
from app.domain.entities.user import User
from app.domain.exceptions.base import ForbiddenError, InvalidAccessTokenError, NotFoundError
from app.domain.exceptions.category import CategoryAlreadyExistsError


async def handle(user_id: UUID, session_id: UUID, category_id: int, name: str, session: AsyncSession) -> Category:
    users = inspect(User).columns
    sessions = inspect(AuthSession).columns
    categories = inspect(Category).columns

    session_query = (
        select(users.id)
        .select_from(User)
        .join(AuthSession)
        .where(
            users.id == user_id,
            users.is_active.is_(True),
            sessions.id == session_id,
            sessions.revoked_at.is_(None),
            sessions.expires_at > func.now(),
        )
        .with_for_update(read=True)
    )

    category_query = (
        select(Category)
        .where(categories.id == category_id, categories.user_id == user_id)
        .with_for_update()
    )

    try:
        async with session.begin():
            if await session.scalar(session_query) is None:
                raise InvalidAccessTokenError()

            category = await session.scalar(category_query)
            if category is None:
                raise NotFoundError()
            if category.is_default:
                raise ForbiddenError()

            category.name = name

    except IntegrityError as exc:
        error = exc.driver_exception
        if isinstance(error, UniqueViolationError):
            raise CategoryAlreadyExistsError() from exc
        raise

    return category
