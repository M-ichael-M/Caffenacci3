"""Normalize cafes.country to canonical Polish country names.

Revision ID: 0020
Revises: 0019
"""
from alembic import op
import sqlalchemy as sa

revision = "0020"
down_revision = "0019"
branch_labels = None
depends_on = None


def upgrade() -> None:
    from app.core.countries import resolve_country_name

    bind = op.get_bind()
    for cafe_id, country in bind.execute(sa.text("SELECT id, country FROM cafes")).fetchall():
        canon = resolve_country_name(country)
        if canon is None:
            print(f"[0020] nierozpoznany kraj, bez zmian: {cafe_id!r} -> {country!r}")
        elif canon != country:
            bind.execute(sa.text("UPDATE cafes SET country = :c WHERE id = :i"), {"c": canon, "i": cafe_id})


def downgrade() -> None:
    pass  # normalizacji nie da się cofnąć
