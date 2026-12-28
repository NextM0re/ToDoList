from asyncio import to_thread

from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.refresh_token import RefreshToken
from app.domain.entities.user import User
from app.domain.exceptions.base import UnauthorizedError
from app.infrastructure.security import token_provider

from .schemas import LoginResponse


hasher = PasswordHash.recommended()
DUMMY_HASH = hasher.hash("dummy-password")


async def handle(email: str, password: str, session: AsyncSession) -> LoginResponse:
    async with session.begin():
        user = await session.scalar(
            select(User)
            .filter_by(email=email.lower(), is_active=True)
            .with_for_update(read=True)
        )

        stored_hash = user.password_hash if user else DUMMY_HASH
        valid_password = await to_thread(hasher.verify, password,stored_hash)
        if user is None or not valid_password:
            raise UnauthorizedError()

        auth = AuthSession(
            user_id=user.id,
            expires_at=token_provider.refresh_expires_at(),
        )

        session.add(auth)
        await session.flush()

        refresh = token_provider.create_refresh_token()

        session.add(
            RefreshToken(
                session_id=auth.id,
                token_hash=token_provider.hash_refresh_token(refresh),
            )
        )

        result = LoginResponse(
            access_token=token_provider.create_access_token(auth),
            refresh_token=refresh,
        )

    return result