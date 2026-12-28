from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Column,
    ForeignKey,
    Identity,
    Index,
    Integer,
    Table,
    Text,
    Uuid,
    false,
    func,
)

from app.domain.entities.category import Category
from app.infrastructure.database.base import Base

categories = Table(
    "categories",
    Base.metadata,
    Column("id", Integer, Identity(), primary_key=True),
    Column("name", Text(collation="pg_c_utf8"), nullable=False),
    Column("user_id", Uuid, ForeignKey("identity.users.id"), nullable=False),
    Column("is_default", Boolean, nullable=False, server_default=false()),
    CheckConstraint("btrim(name) <> ''", name="ck_categories_name_not_blank"),
    schema="tasks",
)

Index(
    "uq_categories_user_name",
    categories.c.user_id,
    func.lower(func.btrim(categories.c.name)),
    unique=True,
)
Index(
    "uq_categories_default_per_user",
    categories.c.user_id,
    unique=True,
    postgresql_where=categories.c.is_default.is_(True),
)

Base.registry.map_imperatively(Category, categories)
