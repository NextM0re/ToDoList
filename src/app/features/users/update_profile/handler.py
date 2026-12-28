from datetime import UTC, datetime
from uuid import UUID

from asyncpg.exceptions import UniqueViolationError
from pydantic import MISSING
from sqlalchemy import inspect, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import load_only

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.user import User
from app.domain.exceptions.base import InvalidAccessTokenError
from app.domain.exceptions.user import UserAlreadyExistsError

from .schemas import UpdateProfileRequest


async def handle(user_id: UUID, session_id: UUID,data: UpdateProfileRequest, session: AsyncSession) -> User:
    users = inspect(User).columns
    sessions = inspect(AuthSession).columns

    query = (
        select(User, sessions.expires_at)
        .join(AuthSession)
        .options(load_only(User.email, User.first_name, User.last_name))
        .where(
            users.id == user_id,
            users.is_active.is_(True),
            sessions.id == session_id,
            sessions.revoked_at.is_(None),
        )
        .with_for_update()
    )

    try:
        async with session.begin():
            row = (await session.execute(query)).one_or_none()
            if row is None:
                raise InvalidAccessTokenError()

            user, expires_at = row
            if expires_at <= datetime.now(UTC):
                raise InvalidAccessTokenError()

            if data.email is not MISSING:
                user.email = data.email.lower()
            if data.first_name is not MISSING:
                user.first_name = data.first_name
            if data.last_name is not MISSING:
                user.last_name = data.last_name

    except IntegrityError as exc:
        error = exc.driver_exception
        if isinstance(error, UniqueViolationError):
            raise UserAlreadyExistsError() from exc
        raise

    return user
