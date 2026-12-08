"""Denormalized review stats on cafes + composite index for hour exceptions.

Revision ID: 0019
Revises: 0018
"""
from alembic import op
import sqlalchemy as sa

revision = "0019"
down_revision = "0018"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("cafes", sa.Column("review_count", sa.Integer(), nullable=False, server_default="0"))
    op.add_column("cafes", sa.Column("review_sum", sa.Integer(), nullable=False, server_default="0"))
    op.add_column("cafes", sa.Column("avg_rating", sa.Float(), nullable=True))
    # Backfill z istniejących opinii
    op.execute("""
        UPDATE cafes SET
            review_count = (SELECT COUNT(*) FROM reviews r WHERE r.cafe_id = cafes.id),
            review_sum   = COALESCE((SELECT SUM(r.rating) FROM reviews r WHERE r.cafe_id = cafes.id), 0),
            avg_rating   = (SELECT AVG(r.rating) FROM reviews r WHERE r.cafe_id = cafes.id)
    """)
    # Filtr „otwarte teraz” sprawdza wyjątek dla (profil, data)
    op.create_index(
        "ix_profile_hour_exceptions_profile_date",
        "profile_hour_exceptions", ["profile_id", "date"],
    )


def downgrade() -> None:
    op.drop_index("ix_profile_hour_exceptions_profile_date", table_name="profile_hour_exceptions")
    with op.batch_alter_table("cafes") as batch:
        batch.drop_column("avg_rating")
        batch.drop_column("review_sum")
        batch.drop_column("review_count")