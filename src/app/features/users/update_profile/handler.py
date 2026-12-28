from uuid import UUID

from asyncpg.exceptions import UniqueViolationError
from pydantic import MISSING
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import load_only

from app.domain.entities.user import User
from app.domain.exceptions.user import UserAlreadyExistsError

from .schemas import UpdateProfileRequest


async def handle(
    user_id: UUID, data: UpdateProfileRequest, session: AsyncSession
) -> User:
    """Updates only the fields sent and stores email in lowercase."""
    user = await session.get_one(
        User,
        user_id,
        options=[load_only(User.email, User.first_name, User.last_name)],
        with_for_update=True,
    )

    if data.email is not MISSING:
        user.email = data.email.lower()
    if data.first_name is not MISSING:
        user.first_name = data.first_name
    if data.last_name is not MISSING:
        user.last_name = data.last_name

    try:
        await session.commit()
    except IntegrityError as exc:
        error = exc.driver_exception
        if isinstance(error, UniqueViolationError):
            raise UserAlreadyExistsError() from exc
        raise

    return user
