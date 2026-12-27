"""Persistent authentication rate limits."""
from alembic import op
import sqlalchemy as sa

revision = "0030_auth_rate"
down_revision = "0029_order_comment"
branch_labels = depends_on = None


def upgrade():
    op.create_table(
        "auth_rate_limits",
        sa.Column("key", sa.String(64), primary_key=True),
        sa.Column("count", sa.Integer(), nullable=False),
        sa.Column("reset_at", sa.BigInteger(), nullable=False),
    )
    op.create_index("ix_auth_rate_limits_reset_at", "auth_rate_limits", ["reset_at"])


def downgrade():
    op.drop_table("auth_rate_limits")
