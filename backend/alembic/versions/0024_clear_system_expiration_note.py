"""Clear the legacy owner note from automatically expired reservations."""
from alembic import op

revision = "0024_clear_system_expiration_note"
down_revision = "0023_review_owner_reply"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        "UPDATE reservations SET owner_note = NULL WHERE cancelled_by = 'system' "
        "AND owner_note = 'Rezerwacja wygasła — kawiarnia nie odpowiedziała przed terminem.'"
    )


def downgrade() -> None:
    pass
