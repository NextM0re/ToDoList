from uuid import UUID

from sqlalchemy import func, inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.user import User
from app.domain.exceptions.base import InvalidAccessTokenError

from .schemas import GetProfileResponse


async def handle(user_id: UUID, session_id: UUID, session: AsyncSession) -> GetProfileResponse:
    users = inspect(User).columns
    sessions = inspect(AuthSession).columns

    query = (
        select(users.id, users.email, users.first_name, users.last_name)
        .select_from(User)
        .join(AuthSession)
        .where(
            users.id == user_id,
            users.is_active.is_(True),
            sessions.id == session_id,
            sessions.revoked_at.is_(None),
            sessions.expires_at > func.now(),
        )
    )
    profile = (await session.execute(query)).mappings().one_or_none()
    if profile is None:
        raise InvalidAccessTokenError()

    return GetProfileResponse.model_validate(profile)
