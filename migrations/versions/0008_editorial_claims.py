"""Add bounded per-candidate claims for editorial model runs."""

import sqlalchemy as sa
from alembic import op

revision = "0008_editorial_claims"
down_revision = "0007_delivery_timing"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "editorial_claims",
        sa.Column("candidate_id", sa.Uuid(), sa.ForeignKey("candidates.id"), primary_key=True),
        sa.Column("run_id", sa.Uuid(), nullable=False),
        sa.Column("expires_at", sa.Text(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("editorial_claims")
