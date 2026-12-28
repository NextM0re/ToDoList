from uuid import UUID

from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.refresh_token import RefreshToken
from app.infrastructure.security import token_provider


class TokenPair(BaseModel):
    access_token: str = Field(repr=False)
    refresh_token: str = Field(repr=False)


async def create_session(user_id: UUID, session: AsyncSession) -> TokenPair:
    """Opens a session and stores only the hash of its refresh token."""
    auth = AuthSession(
        user_id=user_id,
        expires_at=token_provider.refresh_expires_at(),
    )
    session.add(auth)
    await session.flush()

    refresh_token = token_provider.create_refresh_token()
    session.add(
        RefreshToken(
            session_id=auth.id,
            token_hash=token_provider.hash_refresh_token(refresh_token),
        )
    )

    return TokenPair(
        access_token=token_provider.create_access_token(auth),
        refresh_token=refresh_token,
    )
