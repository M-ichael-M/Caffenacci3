"""menu item variants

Revision ID: menu_item_variants
Revises: 0030_auth_rate
Create Date: 2026-12-28 22:53:40.887990
"""
from alembic import op
import sqlalchemy as sa

revision = "menu_item_variants"
down_revision = "0030_auth_rate"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # W dev na SQLite tabelę mógł już utworzyć create_all.
    if sa.inspect(op.get_bind()).has_table("menu_item_variants"):
        return
    op.create_table(
        "menu_item_variants",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("item_id", sa.String(36),
                  sa.ForeignKey("menu_items.id", ondelete="CASCADE"), nullable=False),
        sa.Column("name", sa.String(50), nullable=False),
        sa.Column("price", sa.Numeric(12, 2), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False),
    )
    op.create_index("ix_menu_item_variants_item_id", "menu_item_variants", ["item_id"])


def downgrade() -> None:
    op.drop_table("menu_item_variants")
