"""Menu item allergens (optional list of EU allergen keys).

Revision ID: 0021
Revises: 0020
"""
from alembic import op
import sqlalchemy as sa

revision = "0021"
down_revision = "0020"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # server_default "[]" = istniejące pozycje bez zadeklarowanych alergenów
    op.add_column("menu_items", sa.Column(
        "allergens", sa.JSON(), nullable=False, server_default="[]"))


def downgrade() -> None:
    with op.batch_alter_table("menu_items") as batch:
        batch.drop_column("allergens")
