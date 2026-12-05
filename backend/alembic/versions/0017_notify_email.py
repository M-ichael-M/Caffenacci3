"""Café notification e-mail switches.

Revision ID: 0017
Revises: 0016
"""
from alembic import op
import sqlalchemy as sa

revision = "0017"
down_revision = "0016"
branch_labels = None
depends_on = None


def upgrade() -> None:
    for table in ("order_settings", "reservation_settings"):
        op.add_column(table, sa.Column("notify_email", sa.Boolean(), nullable=False, server_default=sa.false()))


def downgrade() -> None:
    for table in ("reservation_settings", "order_settings"):
        with op.batch_alter_table(table) as batch:
            batch.drop_column("notify_email")