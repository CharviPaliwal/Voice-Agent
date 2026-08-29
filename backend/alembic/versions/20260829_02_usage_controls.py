"""Add configurable agent usage, token accounting, and durable call scheduling.

Revision ID: 20260829_02
Revises: 20260724_01
Create Date: 2026-08-29
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision = "20260829_02"
down_revision = "20260724_01"
branch_labels = None
depends_on = None


def _tables():
    return sa.inspect(op.get_bind()).get_table_names()


def _add_column_if_missing(table, column):
    if column.name not in {item["name"] for item in sa.inspect(op.get_bind()).get_columns(table)}:
        op.add_column(table, column)


def upgrade() -> None:
    tables = _tables()
    if "agent_settings" not in tables:
        op.create_table("agent_settings", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("conversation_mode", sa.String(30), nullable=False, server_default="balanced"), sa.Column("max_response_tokens", sa.Integer(), nullable=False, server_default="120"), sa.Column("conversation_token_budget", sa.Integer(), nullable=False, server_default="12000"), sa.Column("context_window_size", sa.Integer(), nullable=False, server_default="24"), sa.Column("rag_retrieval_limit", sa.Integer(), nullable=False, server_default="3"), sa.Column("model", sa.String(255)), sa.Column("selected_voice_id", sa.String(255)), sa.Column("selected_voice_name", sa.String(255)), sa.Column("voice_gender", sa.String(30)), sa.Column("auto_call_enabled", sa.Boolean(), nullable=False, server_default=sa.false()), sa.Column("auto_call_delay_minutes", sa.Integer(), nullable=False, server_default="5"), sa.Column("auto_call_retry_limit", sa.Integer(), nullable=False, server_default="2"), sa.Column("enforcement_strategy", sa.String(30), nullable=False, server_default="warn"), sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")), sa.Column("updated_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")))
    if "subscription_usage" not in tables:
        op.create_table("subscription_usage", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("plan_name", sa.String(100), nullable=False, server_default="Starter"), sa.Column("total_token_limit", sa.Integer(), nullable=False, server_default="500000"), sa.Column("tokens_used", sa.Integer(), nullable=False, server_default="0"), sa.Column("renewal_date", sa.DateTime()), sa.Column("plan_status", sa.String(30), nullable=False, server_default="active"), sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")), sa.Column("updated_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")))
    if "token_usage" not in tables:
        op.create_table("token_usage", sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True), sa.Column("call_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("call_sessions.id", ondelete="SET NULL")), sa.Column("conversation_id", sa.String(255)), sa.Column("lead_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("leads.id", ondelete="SET NULL")), sa.Column("input_tokens", sa.Integer(), nullable=False, server_default="0"), sa.Column("output_tokens", sa.Integer(), nullable=False, server_default="0"), sa.Column("total_tokens", sa.Integer(), nullable=False, server_default="0"), sa.Column("model", sa.String(255)), sa.Column("source", sa.String(30), nullable=False, server_default="provider"), sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")))
        op.create_index("ix_token_usage_call_id", "token_usage", ["call_id"])
        op.create_index("ix_token_usage_lead_id", "token_usage", ["lead_id"])
        op.create_index("ix_token_usage_created_at", "token_usage", ["created_at"])
    if "scheduled_calls" not in tables:
        op.create_table("scheduled_calls", sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True), sa.Column("lead_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("leads.id", ondelete="CASCADE"), nullable=False), sa.Column("scheduled_at", sa.DateTime(), nullable=False), sa.Column("status", sa.String(30), nullable=False, server_default="scheduled"), sa.Column("retry_count", sa.Integer(), nullable=False, server_default="0"), sa.Column("retry_limit", sa.Integer(), nullable=False, server_default="2"), sa.Column("last_error", sa.Text()), sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")), sa.Column("updated_at", sa.DateTime(), nullable=False, server_default=sa.text("CURRENT_TIMESTAMP")))
        op.create_index("ix_scheduled_calls_lead_id", "scheduled_calls", ["lead_id"])
        op.create_index("ix_scheduled_calls_scheduled_at", "scheduled_calls", ["scheduled_at"])
        op.create_index("ix_scheduled_calls_status", "scheduled_calls", ["status"])

    for name, column in (("ai_model", sa.Column("ai_model", sa.String(255))), ("conversation_mode", sa.Column("conversation_mode", sa.String(30))), ("voice", sa.Column("voice", sa.String(255))), ("input_tokens", sa.Column("input_tokens", sa.Integer(), nullable=False, server_default="0")), ("output_tokens", sa.Column("output_tokens", sa.Integer(), nullable=False, server_default="0")), ("total_tokens", sa.Column("total_tokens", sa.Integer(), nullable=False, server_default="0"))):
        _add_column_if_missing("call_sessions", column)
    for name, column in (("input_tokens", sa.Column("input_tokens", sa.Integer(), nullable=False, server_default="0")), ("output_tokens", sa.Column("output_tokens", sa.Integer(), nullable=False, server_default="0")), ("total_tokens", sa.Column("total_tokens", sa.Integer(), nullable=False, server_default="0")), ("estimated_cost", sa.Column("estimated_cost", sa.String(50))), ("ai_model", sa.Column("ai_model", sa.String(255))), ("conversation_mode", sa.Column("conversation_mode", sa.String(30))), ("voice", sa.Column("voice", sa.String(255)))):
        _add_column_if_missing("call_reports", column)


def downgrade() -> None:
    raise NotImplementedError("This additive usage migration preserves call analytics; restore a database backup to reverse it.")
