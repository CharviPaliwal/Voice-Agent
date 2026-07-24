from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.lead_insights import LeadInsights


class LeadInsightsRepository:

    @staticmethod
    async def get_by_lead(
        db: AsyncSession,
        lead_id,
    ):

        result = await db.execute(
            select(LeadInsights).where(
                LeadInsights.lead_id == lead_id
            )
        )

        return result.scalar_one_or_none()

    @staticmethod
    async def save(
        db: AsyncSession,
        insight: LeadInsights,
    ):

        db.add(insight)

        await db.commit()

        await db.refresh(insight)

        return insight