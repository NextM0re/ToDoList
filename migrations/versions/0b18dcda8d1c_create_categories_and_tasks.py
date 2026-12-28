"""Create categories and tasks

Revision ID: 0b18dcda8d1c
Revises: 485933d09cb8
Create Date: 2026-12-28 08:24:39.477893

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '0b18dcda8d1c'
down_revision: Union[str, Sequence[str], None] = '485933d09cb8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'categories',
        sa.Column('id', sa.Integer(), sa.Identity(), primary_key=True),
        sa.Column('name', sa.Text(collation='pg_c_utf8'), nullable=False),
        sa.Column('user_id', sa.Uuid(), sa.ForeignKey('identity.users.id'), nullable=False),
        sa.Column('is_default', sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.CheckConstraint("btrim(name) <> ''", name='ck_categories_name_not_blank'),
        schema='tasks',
    )
    op.create_index(
        'uq_categories_user_name',
        'categories',
        ['user_id', sa.text('lower(btrim(name))')],
        unique=True,
        schema='tasks',
    )
    op.create_index(
        'uq_categories_default_per_user',
        'categories',
        ['user_id'],
        unique=True,
        schema='tasks',
        postgresql_where=sa.text('is_default IS TRUE'),
    )
    op.execute("""
        INSERT INTO tasks.categories (user_id, name, is_default)
        SELECT id, 'Без категории', TRUE FROM identity.users
    """)

    op.create_table(
        'tasks',
        sa.Column('id', sa.Integer(), sa.Identity(), primary_key=True),
        sa.Column('name', sa.Text(), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column(
            'category_id', sa.Integer(),
            sa.ForeignKey('tasks.categories.id', ondelete='CASCADE'), nullable=False,
        ),
        sa.Column(
            'status',
            sa.Enum(
                'New', 'InProgress', 'Completed',
                native_enum=False, create_constraint=True, name='ck_tasks_status',
            ),
            nullable=False,
            server_default='New',
        ),
        sa.CheckConstraint("btrim(name) <> ''", name='ck_tasks_name_not_blank'),
        schema='tasks',
    )
    op.create_index('ix_tasks_category_id_id', 'tasks', ['category_id', 'id'], schema='tasks')


def downgrade() -> None:
    op.drop_table('tasks', schema='tasks')
    op.drop_table('categories', schema='tasks')
