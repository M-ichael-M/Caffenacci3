"""reviews.owner_reply and reviews.owner_reply_at"""
import sqlalchemy as sa
from alembic import op

revision = "0023_review_owner_reply"
down_revision = "0022_postal_code_optional"
branch_labels = None
depends_on = None


def upgrade() -> None:
    with op.batch_alter_table("reviews") as batch:
        batch.add_column(sa.Column("owner_reply", sa.Text(), nullable=True))
        batch.add_column(sa.Column("owner_reply_at", sa.DateTime(), nullable=True))


def downgrade() -> None:
    with op.batch_alter_table("reviews") as batch:
        batch.drop_column("owner_reply_at")
        batch.drop_column("owner_reply")
