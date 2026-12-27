from sqlalchemy import Boolean, Column, DateTime, String, Table, Uuid

from app.domain.entities.user import User
from app.infrastructure.database.base import Base

users = Table(
    "users",
    Base.metadata,
    Column("id", Uuid, primary_key=True),
    Column("email", String, nullable=False, unique=True),
    Column("password_hash", String, nullable=False),
    Column("is_active", Boolean, nullable=False),
    Column("created_at", DateTime(timezone=True), nullable=False),
    schema="identity"
)

Base.registry.map_imperatively(User, users)