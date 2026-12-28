from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.refresh_token import RefreshToken
from app.domain.entities.user import User
from app.domain.exceptions.base import InvalidRefreshTokenError
from app.infrastructure.security import token_provider


async def handle(refresh_token: str, session: AsyncSession) -> None:
    """Accepts only an unused refresh token from an active session."""
    token_hash = token_provider.hash_refresh_token(refresh_token)

    async with session.begin():
        query = (
            select(AuthSession)
            .select_from(User)
            .join(AuthSession)
            .join(RefreshToken)
            .filter_by(
                token_hash=token_hash,
                used_at=None,
                revoked_at=None,
                is_active=True,
            )
            .with_for_update()
        )

        auth = await session.scalar(query)
        now = datetime.now(UTC)

        if auth is None or auth.expires_at <= now:
            raise InvalidRefreshTokenError()

        auth.revoked_at = now
