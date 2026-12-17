"""Limity zmiany adresu: wygasanie historii slugów i licznik zmian.

Revision ID: 0025_slug_limits
Revises: 0024_clear_exp_note
"""
from datetime import timedelta

from alembic import op
import sqlalchemy as sa

revision = "0025_slug_limits"
down_revision = "0024_clear_exp_note"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("cafes", sa.Column("slug_changed_at", sa.DateTime(), nullable=True))
    op.add_column("cafes", sa.Column(
        "slug_correction_used", sa.Boolean(), nullable=False, server_default=sa.false()))
    op.add_column("cafe_slug_history", sa.Column("expires_at", sa.DateTime(), nullable=True))

    # Sprzątanie: adresy kawiarni, które nigdy nie były opublikowane, wracają do puli.
    op.execute("""
        DELETE FROM cafe_slug_history WHERE cafe_id NOT IN (
            SELECT cafe_id FROM cafe_sites WHERE published_at IS NOT NULL)
    """)
    # Zostają maks. 2 najnowsze na kawiarnię, ważne rok od dnia wdrożenia.
    op.execute("""
        DELETE FROM cafe_slug_history WHERE id IN (
            SELECT id FROM (
                SELECT id, ROW_NUMBER() OVER (
                    PARTITION BY cafe_id ORDER BY created_at DESC) AS rn
                FROM cafe_slug_history) ranked
            WHERE rn > 2)
    """)
    from datetime import datetime, timezone
    until = datetime.now(timezone.utc).replace(tzinfo=None) + timedelta(days=365)
    history = sa.table("cafe_slug_history", sa.column("expires_at", sa.DateTime))
    op.execute(history.update().values(expires_at=until))

    with op.batch_alter_table("cafe_slug_history") as batch:
        batch.alter_column("expires_at", existing_type=sa.DateTime(), nullable=False)


def downgrade() -> None:
    with op.batch_alter_table("cafe_slug_history") as batch:
        batch.drop_column("expires_at")
    with op.batch_alter_table("cafes") as batch:
        batch.drop_column("slug_correction_used")
        batch.drop_column("slug_changed_at")
