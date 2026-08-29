"""Expand Call Intelligence columns for detailed AI output.

Revision ID: 20260724_01
Revises: 
Create Date: 2026-07-24
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


revision = "20260724_01"
down_revision = None
branch_labels = None
depends_on = None


CALL_REPORT_TEXT_COLUMNS = {
    "property_type": 100,
    "preferred_location": 150,
    "budget": 100,
    "bedrooms": 50,
    "timeline": 100,
    "buying_purpose": 100,
    "decision_maker": 100,
    "urgency": 50,
    "buying_intent": 50,
    "sentiment": 50,
    "conversion_likelihood": 50,
    "conversation_quality": 50,
    "recommended_follow_up": 150,
}

LEAD_INSIGHTS_TEXT_COLUMNS = {
    "buying_intent": 50,
    "sentiment": 30,
    "budget": 100,
    "city": 100,
    "preferred_locality": 150,
    "property_type": 100,
    "bedrooms": 50,
}

CALL_REPORT_JSONB_COLUMNS = (
    "objections",
    "questions_asked",
    "preferred_amenities",
    "action_items",
    "risk_factors",
    "positive_signals",
    "negative_signals",
    "recommended_properties",
)


def _table_exists(table_name: str) -> bool:
    return table_name in sa.inspect(op.get_bind()).get_table_names()


def upgrade() -> None:
    """Widen text fields and convert report lists from JSON to JSONB safely."""
    if _table_exists("call_reports"):
        for column_name, previous_length in CALL_REPORT_TEXT_COLUMNS.items():
            op.alter_column(
                "call_reports",
                column_name,
                existing_type=sa.String(length=previous_length),
                type_=sa.Text(),
                existing_nullable=True,
                postgresql_using=f"{column_name}::text",
            )
        for column_name in CALL_REPORT_JSONB_COLUMNS:
            op.alter_column(
                "call_reports",
                column_name,
                existing_type=sa.JSON(),
                type_=postgresql.JSONB(),
                existing_nullable=False,
                postgresql_using=f"{column_name}::jsonb",
            )

    if _table_exists("lead_insights"):
        for column_name, previous_length in LEAD_INSIGHTS_TEXT_COLUMNS.items():
            op.alter_column(
                "lead_insights",
                column_name,
                existing_type=sa.String(length=previous_length),
                type_=sa.Text(),
                existing_nullable=True,
                postgresql_using=f"{column_name}::text",
            )


def downgrade() -> None:
    """Intentionally blocked: narrowing TEXT could destroy existing AI data."""
    raise NotImplementedError(
        "This migration preserves detailed AI output and cannot be safely downgraded "
        "to fixed-length VARCHAR columns. Restore from a database backup instead."
    )
