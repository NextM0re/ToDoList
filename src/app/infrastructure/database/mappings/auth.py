from sqlalchemy import Column, DateTime, ForeignKey, String, Table, Uuid

from app.domain.entities.auth_session import AuthSession
from app.domain.entities.refresh_token import RefreshToken
from app.infrastructure.database.base import Base

sessions = Table(
    "sessions",
    Base.metadata,
    Column("id", Uuid, primary_key=True),
    Column(
        "user_id",
        Uuid,
        ForeignKey("identity.users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    ),
    Column("expires_at", DateTime(timezone=True), nullable=False),
    Column("revoked_at", DateTime(timezone=True)),
    schema="identity",
)


refresh_tokens = Table(
    "refresh_tokens",
    Base.metadata,
    Column("token_hash", String(64), primary_key=True),
    Column(
        "session_id",
        Uuid,
        ForeignKey("identity.sessions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    ),
    Column("used_at", DateTime(timezone=True)),
    schema="identity",
)

Base.registry.map_imperatively(AuthSession, sessions)
Base.registry.map_imperatively(RefreshToken, refresh_tokens)
