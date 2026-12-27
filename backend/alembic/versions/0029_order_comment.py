"""Add optional customer comments to orders."""
from alembic import op
import sqlalchemy as sa

revision = "0029_order_comment"
down_revision = "0028_contact_rate"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("orders", sa.Column("comment", sa.String(1000), nullable=True))


def downgrade():
    op.drop_column("orders", "comment")
