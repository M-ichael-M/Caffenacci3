"""Immutable unaccent + trigram indexes matching the search expressions.

Revision ID: 0018
Revises: 0017
"""
from alembic import op

revision = "0018"
down_revision = "0017"
branch_labels = None
depends_on = None

# kolumna -> nazwa indeksu
INDEXES = {
    "cafe_name":   "ix_cafes_name_norm_trgm",
    "city":        "ix_cafes_city_norm_trgm",
    "street":      "ix_cafes_street_norm_trgm",
    "postal_code": "ix_cafes_postal_norm_trgm",
}
OLD = ("ix_cafes_name_trgm", "ix_cafes_city_trgm", "ix_cafes_street_trgm")


def upgrade() -> None:
    if op.get_bind().dialect.name != "postgresql":
        return
    op.execute("CREATE EXTENSION IF NOT EXISTS pg_trgm")
    op.execute("CREATE EXTENSION IF NOT EXISTS unaccent")
    # Wrapper IMMUTABLE: dozwolone, bo słownik jest podany jawnie i schema-qualified.
    # Jeśli unaccent leży w innym schemacie niż public, zmień kwalifikator.
    op.execute("""
        CREATE OR REPLACE FUNCTION immutable_unaccent(text)
        RETURNS text
        LANGUAGE sql IMMUTABLE PARALLEL SAFE STRICT
        AS $$ SELECT public.unaccent('public.unaccent'::regdictionary, $1) $$
    """)
    for name in OLD:
        op.execute(f"DROP INDEX IF EXISTS {name}")
    for col, name in INDEXES.items():
        op.execute(
            f"CREATE INDEX IF NOT EXISTS {name} ON cafes "
            f"USING gin (immutable_unaccent(lower({col})) gin_trgm_ops)"
        )


def downgrade() -> None:
    if op.get_bind().dialect.name != "postgresql":
        return
    for name in INDEXES.values():
        op.execute(f"DROP INDEX IF EXISTS {name}")
    for col, name in zip(("cafe_name", "city", "street"), OLD):
        op.execute(f"CREATE INDEX IF NOT EXISTS {name} ON cafes USING gin ({col} gin_trgm_ops)")
    op.execute("DROP FUNCTION IF EXISTS immutable_unaccent(text)")