"""Portal school ids are UUIDs: store them as text.

Revision ID: m9b0c1d2e3f4
Revises: l8a9b0c1d2e3
Create Date: 2026-11-29

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "m9b0c1d2e3f4"
down_revision: Union[str, None] = "l8a9b0c1d2e3"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column("schools", "portal_school_id", type_=sa.String(64), postgresql_using="portal_school_id::text")


def downgrade() -> None:
    op.execute("UPDATE schools SET portal_school_id = NULL WHERE portal_school_id !~ '^[0-9]+$'")
    op.alter_column("schools", "portal_school_id", type_=sa.Integer(), postgresql_using="portal_school_id::integer")
