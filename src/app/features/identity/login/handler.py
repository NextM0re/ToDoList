from asyncio import to_thread

from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.user import User
from app.domain.exceptions.base import UnauthorizedError

from ..auth_session_service import TokenPair, create_session

hasher = PasswordHash.recommended()
DUMMY_HASH = hasher.hash("dummy-password")


async def handle(
    email: str, password: str, session: AsyncSession
) -> TokenPair:
    """Checks the password and account status before signing in."""
    async with session.begin():
        user = await session.scalar(
            select(User)
            .filter_by(email=email.lower(), is_active=True)
            .with_for_update(read=True)
        )

        # Use a dummy hash to reduce timing leaks for unknown emails.
        stored_hash = user.password_hash if user else DUMMY_HASH
        valid_password = await to_thread(hasher.verify, password, stored_hash)
        if user is None or not valid_password:
            raise UnauthorizedError()

        return await create_session(user.id, session)
