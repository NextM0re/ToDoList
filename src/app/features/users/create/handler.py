from asyncio import to_thread

from asyncpg.exceptions import UniqueViolationError
from pwdlib import PasswordHash
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.user import User
from app.domain.exceptions.user import UserAlreadyExistsError

hasher = PasswordHash.recommended()


async def handle(email: str, password: str, session: AsyncSession) -> User:
    password_hash = await to_thread(hasher.hash, password)

    user = User(
        email=email.lower(),
        password_hash=password_hash,
    )

    try:
        async with session.begin():
            session.add(user)

    except IntegrityError as exc:
        error = exc.driver_exception
        if isinstance(error, UniqueViolationError):
            raise UserAlreadyExistsError() from exc

        raise

    return user
