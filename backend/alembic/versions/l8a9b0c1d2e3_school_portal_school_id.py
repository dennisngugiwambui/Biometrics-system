"""Remember which portal school an attendance school belongs to.

Before this, a second staff member of the same portal school (say the secretary
after the principal) signing in with portal credentials got a brand-new,
unlicensed attendance school instead of joining the existing one.

Revision ID: l8a9b0c1d2e3
Revises: k7f8a9b0c1d2
Create Date: 2026-11-29

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "l8a9b0c1d2e3"
down_revision: Union[str, None] = "k7f8a9b0c1d2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("schools", sa.Column("portal_school_id", sa.Integer(), nullable=True))
    op.create_index("ix_schools_portal_school_id", "schools", ["portal_school_id"], unique=True)


def downgrade() -> None:
    op.drop_index("ix_schools_portal_school_id", table_name="schools")
    op.drop_column("schools", "portal_school_id")
