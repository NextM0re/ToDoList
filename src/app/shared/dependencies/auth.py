from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import func, inspect, select

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.user import User
from app.domain.exceptions.base import InvalidAccessTokenError
from app.infrastructure.security.token_provider import (
    AccessTokenClaims,
    read_access_token,
)

from .database import SessionDep

bearer = HTTPBearer(bearerFormat="JWT")


async def get_current_identity(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(bearer)],
    session: SessionDep,
) -> AccessTokenClaims:
    """Checks that the token's user and session are still active."""
    claims = read_access_token(credentials.credentials)
    users = inspect(User).columns
    sessions = inspect(AuthSession).columns

    # A signed token can outlive a logout or an account deletion.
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


CurrentIdentity = Annotated[AccessTokenClaims, Depends(get_current_identity)]
