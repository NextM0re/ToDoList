from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import func, inspect, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.user import User
from app.domain.exceptions.base import InvalidAccessTokenError
from app.infrastructure.database.session import get_session
from app.infrastructure.security.token_provider import AccessTokenClaims, read_access_token


bearer = HTTPBearer(bearerFormat="JWT")


async def get_current_identity(credentials: HTTPAuthorizationCredentials = Depends(bearer), session: AsyncSession = Depends(get_session)) -> AccessTokenClaims:
    claims = read_access_token(credentials.credentials)
    users = inspect(User).columns
    sessions = inspect(AuthSession).columns

    query = (
        select(users.id)
        .select_from(User)
        .join(AuthSession)
        .where(
            users.id == claims.user_id,
            users.is_active,
            sessions.id == claims.session_id,
            sessions.revoked_at.is_(None),
            sessions.expires_at > func.now(),
        )
    )
    if await session.scalar(query) is None:
        raise InvalidAccessTokenError()

    return claims
