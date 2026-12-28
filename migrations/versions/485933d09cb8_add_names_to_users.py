"""Add first and last names to users

Revision ID: 485933d09cb8
Revises: 3a4c944555a2
Create Date: 2026-12-28 07:07:46.276020

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '485933d09cb8'
down_revision: Union[str, Sequence[str], None] = '3a4c944555a2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('users', sa.Column('first_name', sa.String(), nullable=True), schema='identity')
    op.add_column('users', sa.Column('last_name', sa.String(), nullable=True), schema='identity')


def downgrade() -> None:
    op.drop_column('users', 'last_name', schema='identity')
    op.drop_column('users', 'first_name', schema='identity')
