from datetime import UTC, datetime, timedelta
from hashlib import sha256
from secrets import token_urlsafe
from uuid import UUID, uuid4

import jwt
from pydantic import BaseModel, Field

from app.domain.entities.auth_session import AuthSession
from app.domain.exceptions.base import InvalidAccessTokenError
from app.infrastructure.config import TokenSettings

settings = TokenSettings.settings_cached()
ALGORITHM = "HS256"
ISSUER = "todolist"
AUDIENCE = "todolist-api"


class AccessTokenClaims(BaseModel):
    user_id: UUID = Field(alias="sub")
    session_id: UUID = Field(alias="sid")


def refresh_expires_at() -> datetime:
    """Returns the UTC expiry for a new or renewed session."""
    return datetime.now(UTC) + timedelta(
        days=settings.refresh_token_expire_days
    )


def create_access_token(auth: AuthSession) -> str:
    """Signs a short-lived JWT for the user and current session."""
    now = datetime.now(UTC)

    claims = {
        "sub": str(auth.user_id),
        "sid": str(auth.id),
        "jti": str(uuid4()),
        "iss": ISSUER,
        "aud": AUDIENCE,
        "iat": now,
        "exp": now
        + timedelta(minutes=settings.jwt_access_token_expire_minutes),
    }

    return jwt.encode(
        claims,
        settings.jwt_secret.get_secret_value(),
        algorithm=ALGORITHM,
    )


def read_access_token(token: str) -> AccessTokenClaims:
    """Verifies the JWT and extracts the user and session IDs."""
    try:
        claims = jwt.decode(
            token,
            settings.jwt_secret.get_secret_value(),
            algorithms=[ALGORITHM],
            issuer=ISSUER,
            audience=AUDIENCE,
            options={
                "require": ["sub", "sid", "jti", "iss", "aud", "iat", "exp"]
            },
        )
        return AccessTokenClaims.model_validate(claims)
    except (
        jwt.InvalidTokenError,
        ValueError,
        TypeError,
        OverflowError,
    ) as exc:
        raise InvalidAccessTokenError() from exc


def create_refresh_token() -> str:
    """Generates a random, URL-safe token for the next refresh."""
    return token_urlsafe(32)


def hash_refresh_token(token: str) -> str:
    """Hashes the token for storage and lookup."""
    return sha256(token.encode()).hexdigest()
