"""Store revoked session identifiers."""
from alembic import op
import sqlalchemy as sa

revision = "0031_revoked_sessions"
down_revision = "menu_item_variants"
branch_labels = depends_on = None


def upgrade():
    op.create_table(
        "revoked_sessions",
        sa.Column("session_id", sa.String(64), primary_key=True),
        sa.Column("expires_at", sa.BigInteger(), nullable=False),
    )
    op.create_index("ix_revoked_sessions_expires_at", "revoked_sessions", ["expires_at"])


def downgrade():
    op.drop_table("revoked_sessions")
