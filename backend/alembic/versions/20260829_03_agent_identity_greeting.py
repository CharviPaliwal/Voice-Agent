"""Add agent identity fields for provider-independent greetings.

Revision ID: 20260829_03
Revises: 20260829_02
Create Date: 2026-08-29
"""

from alembic import op
import sqlalchemy as sa


revision = "20260829_03"
down_revision = "20260829_02"
branch_labels = None
depends_on = None


def upgrade() -> None:
    existing = {column["name"] for column in sa.inspect(op.get_bind()).get_columns("agent_settings")}
    if "agent_display_name" not in existing:
        op.add_column("agent_settings", sa.Column("agent_display_name", sa.String(100)))
    if "company_name" not in existing:
        op.add_column("agent_settings", sa.Column("company_name", sa.String(255), nullable=False, server_default="Haveli and Houses"))
    if "introduction_mode" not in existing:
        op.add_column("agent_settings", sa.Column("introduction_mode", sa.String(40), nullable=False, server_default="business_representative"))
    if "custom_greeting" not in existing:
        op.add_column("agent_settings", sa.Column("custom_greeting", sa.Text()))


def downgrade() -> None:
    raise NotImplementedError("Identity settings are additive; restore a database backup to reverse this migration.")
