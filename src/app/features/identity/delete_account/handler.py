from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy import inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.user import User
from app.domain.exceptions.base import InvalidAccessTokenError


async def handle(user_id: UUID, session_id: UUID, session: AsyncSession) -> None:
    session_id_column = inspect(AuthSession).columns.id

    async with session.begin():
        query = (
            select(User, AuthSession)
            .join(AuthSession)
            .filter_by(
                user_id=user_id,
                is_active=True,
                revoked_at=None)
            .where(session_id_column == session_id)
            .with_for_update()
        )
        row = (await session.execute(query)).one_or_none()
        if row is None:
            raise InvalidAccessTokenError()

        user, auth = row
        if auth.expires_at <= datetime.now(UTC):
            raise InvalidAccessTokenError()

        await session.delete(user)
