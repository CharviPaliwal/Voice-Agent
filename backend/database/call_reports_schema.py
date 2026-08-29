"""Idempotent additive schema setup for call intelligence and usage controls."""

from sqlalchemy import text
from backend.database.session import engine
from backend.models.call_report import CallReport
from backend.models.call_session import CallSession
from backend.models.platform_config import AgentSettings, ScheduledCall, SubscriptionUsage, TokenUsage


async def ensure_call_reports_table() -> None:
    """Create new tables and append nullable/defaulted metrics to existing calls."""
    async with engine.begin() as connection:
        await connection.run_sync(CallReport.__table__.create, checkfirst=True)
        await connection.run_sync(AgentSettings.__table__.create, checkfirst=True)
        await connection.run_sync(TokenUsage.__table__.create, checkfirst=True)
        await connection.run_sync(SubscriptionUsage.__table__.create, checkfirst=True)
        await connection.run_sync(ScheduledCall.__table__.create, checkfirst=True)
        statements = [
            "ALTER TABLE agent_settings ADD COLUMN IF NOT EXISTS agent_display_name VARCHAR(100)",
            "ALTER TABLE agent_settings ADD COLUMN IF NOT EXISTS company_name VARCHAR(255) NOT NULL DEFAULT 'Haveli and Houses'",
            "ALTER TABLE agent_settings ADD COLUMN IF NOT EXISTS introduction_mode VARCHAR(40) NOT NULL DEFAULT 'business_representative'",
            "ALTER TABLE agent_settings ADD COLUMN IF NOT EXISTS custom_greeting TEXT",
            "ALTER TABLE call_sessions ADD COLUMN IF NOT EXISTS ai_model VARCHAR(255)",
            "ALTER TABLE call_sessions ADD COLUMN IF NOT EXISTS conversation_mode VARCHAR(30)",
            "ALTER TABLE call_sessions ADD COLUMN IF NOT EXISTS voice VARCHAR(255)",
            "ALTER TABLE call_sessions ADD COLUMN IF NOT EXISTS input_tokens INTEGER NOT NULL DEFAULT 0",
            "ALTER TABLE call_sessions ADD COLUMN IF NOT EXISTS output_tokens INTEGER NOT NULL DEFAULT 0",
            "ALTER TABLE call_sessions ADD COLUMN IF NOT EXISTS total_tokens INTEGER NOT NULL DEFAULT 0",
            "ALTER TABLE call_reports ADD COLUMN IF NOT EXISTS input_tokens INTEGER NOT NULL DEFAULT 0",
            "ALTER TABLE call_reports ADD COLUMN IF NOT EXISTS output_tokens INTEGER NOT NULL DEFAULT 0",
            "ALTER TABLE call_reports ADD COLUMN IF NOT EXISTS total_tokens INTEGER NOT NULL DEFAULT 0",
            "ALTER TABLE call_reports ADD COLUMN IF NOT EXISTS estimated_cost VARCHAR(50)",
            "ALTER TABLE call_reports ADD COLUMN IF NOT EXISTS ai_model VARCHAR(255)",
            "ALTER TABLE call_reports ADD COLUMN IF NOT EXISTS conversation_mode VARCHAR(30)",
            "ALTER TABLE call_reports ADD COLUMN IF NOT EXISTS voice VARCHAR(255)",
        ]
        for statement in statements:
            if connection.dialect.name == "postgresql":
                await connection.execute(text(statement))
