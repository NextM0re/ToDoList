from asyncio import to_thread
from datetime import UTC, datetime
from uuid import UUID

from pwdlib import PasswordHash
from sqlalchemy import inspect, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.user import User
from app.domain.exceptions.user import (
    InvalidCurrentPasswordError,
    PasswordUnchangedError,
)

hasher = PasswordHash.recommended()


async def handle(
    user_id: UUID,
    session_id: UUID,
    current_password: str,
    new_password: str,
    session: AsyncSession,
) -> None:
    """Verifies the old password and rejects reuse."""
    user = await session.get_one(User, user_id, with_for_update=True)

    if not await to_thread(
        hasher.verify, current_password, user.password_hash
    ):
        raise InvalidCurrentPasswordError()

    if new_password == current_password:
        raise PasswordUnchangedError()

    user.password_hash = await to_thread(hasher.hash, new_password)
    await session.execute(
        update(AuthSession)
        .values(revoked_at=datetime.now(UTC))
        .filter_by(user_id=user_id, revoked_at=None)
        .where(inspect(AuthSession).columns.id != session_id)
    )
    await session.commit()
