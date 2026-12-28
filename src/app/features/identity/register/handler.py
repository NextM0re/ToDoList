from asyncio import to_thread

from asyncpg.exceptions import UniqueViolationError
from pwdlib import PasswordHash
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.category import Category
from app.domain.entities.user import User
from app.domain.exceptions.user import UserAlreadyExistsError

from ..auth_session_service import TokenPair, create_session

hasher = PasswordHash.recommended()


async def handle(
    email: str, password: str, session: AsyncSession
) -> TokenPair:
    """Saves the user, default category and session together."""
    password_hash = await to_thread(hasher.hash, password)

    user = User(
        email=email.lower(),
        password_hash=password_hash,
    )

    try:
        async with session.begin():
            session.add(user)
            await session.flush()

            session.add(
                Category(
                    name="Base category",
                    user_id=user.id,
                    is_default=True,
                )
            )

            return await create_session(user.id, session)

    except IntegrityError as exc:
        error = exc.driver_exception
        if isinstance(error, UniqueViolationError):
            raise UserAlreadyExistsError() from exc
        raise
