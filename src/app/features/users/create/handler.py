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
        # SQLAlchemy 2.0 exposes the original asyncpg error through __cause__.
        error = getattr(exc, "driver_exception", None) or exc.orig.__cause__
        if (
            isinstance(error, UniqueViolationError)
            and error.constraint_name == "users_email_key"
        ):
            raise UserAlreadyExistsError() from exc

        raise

    return user
