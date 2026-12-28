from sqlalchemy import (
    CheckConstraint,
    Column,
    Enum,
    ForeignKey,
    Identity,
    Index,
    Integer,
    Table,
    Text,
)

from app.domain.entities.task import Task
from app.domain.enums.task_status import TaskStatus
from app.infrastructure.database.base import Base

task_status = Enum(
    TaskStatus,
    values_callable=lambda statuses: [status.value for status in statuses],
    native_enum=False,
    create_constraint=True,
    name="ck_tasks_status",
)

tasks = Table(
    "tasks",
    Base.metadata,
    Column("id", Integer, Identity(), primary_key=True),
    Column("name", Text, nullable=False),
    Column("description", Text, nullable=True),
    Column(
        "category_id",
        Integer,
        ForeignKey("tasks.categories.id", ondelete="CASCADE"),
        nullable=False,
    ),
    Column(
        "status",
        task_status,
        nullable=False,
        server_default=TaskStatus.NEW.value,
    ),
    CheckConstraint("btrim(name) <> ''", name="ck_tasks_name_not_blank"),
    Index("ix_tasks_category_id_id", "category_id", "id"),
    schema="tasks",
)

Base.registry.map_imperatively(Task, tasks)
