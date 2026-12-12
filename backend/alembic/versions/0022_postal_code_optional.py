"""cafes.postal_code nullable"""
import sqlalchemy as sa
from alembic import op

revision = "0022_postal_code_optional"
down_revision = "0021"
branch_labels = None
depends_on = None


def upgrade() -> None:
    with op.batch_alter_table("cafes") as batch:
        batch.alter_column("postal_code", existing_type=sa.String(20), nullable=True)


def downgrade() -> None:
    op.execute("UPDATE cafes SET postal_code = '' WHERE postal_code IS NULL")
    with op.batch_alter_table("cafes") as batch:
        batch.alter_column("postal_code", existing_type=sa.String(20), nullable=False)
