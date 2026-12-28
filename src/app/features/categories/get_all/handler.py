from uuid import UUID

from sqlalchemy import func, inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.category import Category
from app.domain.entities.user import User
from app.domain.exceptions.base import InvalidAccessTokenError

from .schemas import GetCategoryResponse


async def handle(user_id: UUID, session_id: UUID, session: AsyncSession) -> list[GetCategoryResponse]:
    users = inspect(User).columns
    sessions = inspect(AuthSession).columns
    categories = inspect(Category).columns

    query = (
        select(categories.id, categories.name, categories.is_default)
        .select_from(User)
        .join(AuthSession)
        .outerjoin(Category, categories.user_id == users.id)
        .where(
            users.id == user_id,
            users.is_active.is_(True),
            sessions.id == session_id,
            sessions.revoked_at.is_(None),
            sessions.expires_at > func.now(),
        )
        .order_by(categories.is_default.desc(), categories.id)
    )
    rows = (await session.execute(query)).mappings().all()
    if not rows:
        raise InvalidAccessTokenError()

    return [GetCategoryResponse.model_validate(row) for row in rows if row["id"] is not None]
