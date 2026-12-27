"""Store contact form rate limits."""
from alembic import op
import sqlalchemy as sa

revision = "0028_contact_rate"
down_revision = "0027_sub_reminders"
branch_labels = depends_on = None


def upgrade():
    op.create_table(
        "contact_rate_limits",
        sa.Column("key", sa.String(64), primary_key=True),
        sa.Column("oldest", sa.BigInteger(), nullable=False),
        sa.Column("newest", sa.BigInteger(), nullable=True),
    )
    op.create_index("ix_contact_rate_limits_newest", "contact_rate_limits", ["newest"])


def downgrade():
    op.drop_table("contact_rate_limits")
