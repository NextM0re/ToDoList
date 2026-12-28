from datetime import UTC, datetime, timedelta
from hashlib import sha256
from secrets import token_urlsafe
from uuid import uuid4

import jwt

from app.domain.entities.auth_session import AuthSession
from app.infrastructure.config import TokenSettings


settings = TokenSettings.settings_cached()


def refresh_expires_at() -> datetime:
    return datetime.now(UTC) + timedelta(
        days=settings.refresh_token_expire_days
    )


def create_access_token(auth: AuthSession) -> str:
    now = datetime.now(UTC)

    claims = {
        "sub": str(auth.user_id),
        "sid": str(auth.id),
        "jti": str(uuid4()),
        "iss": "todolist",
        "aud": "todolist-api",
        "iat": now,
        "exp": now + timedelta(
            minutes=settings.jwt_access_token_expire_minutes
        ),
    }

    return jwt.encode(
        claims,
        settings.jwt_secret.get_secret_value(),
        algorithm="HS256",
    )


def create_refresh_token() -> str:
    return token_urlsafe(32)


def hash_refresh_token(token: str) -> str:
    return sha256(token.encode()).hexdigest()