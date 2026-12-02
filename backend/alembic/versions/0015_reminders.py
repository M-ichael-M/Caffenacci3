"""Reminder tracking: orders.reminder_sent_at, reservations.reminder_sent_at.

Revision ID: 0015
Revises: 0014
"""
from alembic import op
import sqlalchemy as sa

revision = "0015"
down_revision = "0014"
branch_labels = None
depends_on = None

TABLES = ("orders", "reservations")


def upgrade() -> None:
    for table in TABLES:
        op.add_column(table, sa.Column("reminder_sent_at", sa.DateTime(), nullable=True))
        # istniejące wiersze oznaczamy jako obsłużone — bez wstecznych przypomnień po wdrożeniu
        op.execute(f"UPDATE {table} SET reminder_sent_at = created_at")


def downgrade() -> None:
    for table in TABLES:
        with op.batch_alter_table(table) as batch:
            batch.drop_column("reminder_sent_at")