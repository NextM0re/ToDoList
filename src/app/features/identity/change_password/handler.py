from asyncio import to_thread
from datetime import UTC, datetime
from uuid import UUID

from pwdlib import PasswordHash
from sqlalchemy import inspect, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.user import User
from app.domain.exceptions.base import InvalidAccessTokenError
from app.domain.exceptions.user import InvalidCurrentPasswordError, PasswordUnchangedError


hasher = PasswordHash.recommended()


async def handle(user_id: UUID, session_id: UUID,current_password: str, new_password: str, session: AsyncSession) -> None:
    session_id_column = inspect(AuthSession).columns.id

    async with session.begin():
        query = (
            select(User, AuthSession)
            .join(AuthSession)
            .filter_by(user_id=user_id, is_active=True, revoked_at=None)
            .where(session_id_column == session_id)
            .with_for_update()
        )
        row = (await session.execute(query)).one_or_none()
        if row is None:
            raise InvalidAccessTokenError()

        user, auth = row
        if auth.expires_at <= datetime.now(UTC):
            raise InvalidAccessTokenError()

        if not await to_thread(hasher.verify, current_password, user.password_hash):
            raise InvalidCurrentPasswordError()

        if new_password == current_password:
            raise PasswordUnchangedError()

        user.password_hash = await to_thread(hasher.hash, new_password)
        await session.execute(
            update(AuthSession)
            .values(revoked_at=datetime.now(UTC))
            .filter_by(user_id=user_id, revoked_at=None)
            .where(session_id_column != session_id)
        )
