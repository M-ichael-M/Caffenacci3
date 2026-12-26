"""subscriptions: znaczniki wysłanych ostrzeżeń o końcu dostępu."""
from alembic import op
import sqlalchemy as sa

revision = "0027_sub_reminders"
down_revision = "0026_moderation"
branch_labels = depends_on = None

COLUMNS = ("reminder_7d_for", "reminder_1d_for")


def upgrade() -> None:
    for name in COLUMNS:
        op.add_column("subscriptions", sa.Column(name, sa.DateTime(), nullable=True))


def downgrade() -> None:
    with op.batch_alter_table("subscriptions") as batch:
        for name in COLUMNS:
            batch.drop_column(name)