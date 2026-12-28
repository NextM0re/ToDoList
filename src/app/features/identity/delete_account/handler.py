from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.user import User


async def handle(user_id: UUID, session: AsyncSession) -> None:
    """Revokes access but keeps the user's profile and tasks."""
    await session.execute(
        update(User).values(is_active=False).filter_by(id=user_id)
    )
    await session.execute(
        update(AuthSession)
        .values(revoked_at=datetime.now(UTC))
        .filter_by(user_id=user_id, revoked_at=None)
    )
    await session.commit()
