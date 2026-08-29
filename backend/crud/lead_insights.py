from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import logging

from backend.models.lead_insights import LeadInsights
from backend.schemas.lead_insights import LeadInsightsSchema

logger = logging.getLogger(__name__)


async def get_lead_insights(
    db: AsyncSession,
    lead_id: int,
):
    result = await db.execute(
        select(LeadInsights).where(
            LeadInsights.lead_id == lead_id
        )
    )

    return result.scalar_one_or_none()


async def create_or_update_lead_insights(
    db: AsyncSession,
    lead_id: int,
    insights: LeadInsightsSchema,
):
    record = await get_lead_insights(
        db,
        lead_id,
    )

    if record is None:

        record = LeadInsights(
            lead_id=lead_id,
        )

        db.add(record)

    record.summary = insights.summary
    record.score = insights.score
    record.priority = insights.priority
    record.buying_intent = insights.buying_intent
    record.sentiment = insights.sentiment
    record.recommended_action = insights.recommended_action

    record.budget = insights.budget
    record.city = insights.city
    record.preferred_locality = insights.preferred_locality
    record.property_type = insights.property_type
    record.bedrooms = insights.bedrooms
    record.loan_required = insights.loan_required

    try:
        await db.commit()
        await db.refresh(record)
    except Exception:
        await db.rollback()
        logger.exception("lead_insights_save_failed lead_id=%s", lead_id)
        raise

    return record
