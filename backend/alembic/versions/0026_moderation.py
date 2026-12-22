"""Blocks, reports, admin log."""
from alembic import op
from app.models.moderation import Block, Report, AdminLog

revision = "0026_moderation"
down_revision = "0025_slug_limits"
branch_labels = depends_on = None

def upgrade():
    for m in (Block, Report, AdminLog):
        m.__table__.create(op.get_bind())

def downgrade():
    for m in (AdminLog, Report, Block):
        m.__table__.drop(op.get_bind())
