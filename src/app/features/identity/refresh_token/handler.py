from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.refresh_token import RefreshToken
from app.domain.entities.user import User
from app.domain.exceptions.base import InvalidRefreshTokenError
from app.infrastructure.security import token_provider

from .schemas import RefreshResponse


async def handle(refresh_token: str, session: AsyncSession) -> RefreshResponse:
    """Rotates the single-use refresh token and extends the session."""
    token_hash = token_provider.hash_refresh_token(refresh_token)

    async with session.begin():
        query = (
            select(RefreshToken, AuthSession)
            .select_from(User)
            .join(AuthSession)
            .join(RefreshToken)
            .filter_by(
                token_hash=token_hash,
                revoked_at=None,
                is_active=True,
            )
            .with_for_update()
        )

        row = (await session.execute(query)).one_or_none()
        if row is None:
            raise InvalidRefreshTokenError()

        old_token, auth = row
        now = datetime.now(UTC)

        if auth.expires_at <= now:
            raise InvalidRefreshTokenError()

        if old_token.used_at:
            auth.revoked_at = now
        else:
            old_token.used_at = now
            auth.expires_at = token_provider.refresh_expires_at()
            new_token = token_provider.create_refresh_token()

            session.add(
                RefreshToken(
                    session_id=auth.id,
                    token_hash=token_provider.hash_refresh_token(new_token),
                )
            )

            return RefreshResponse(
                access_token=token_provider.create_access_token(auth),
                refresh_token=new_token,
            )

    # Raising inside the transaction would undo the revocation.
    raise InvalidRefreshTokenError()
