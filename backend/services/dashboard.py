from datetime import datetime, timedelta

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.lead import Lead
from backend.models.call_session import CallSession


class DashboardService:

    @staticmethod
    async def get_stats(db: AsyncSession):

        today = datetime.utcnow().date()

        total_leads = await db.scalar(
            select(func.count(Lead.id))
        )

        today_calls = await db.scalar(
            select(func.count(CallSession.id))
            .where(func.date(CallSession.started_at) == today)
        )

        completed_calls = await db.scalar(
            select(func.count(CallSession.id))
            .where(CallSession.status == "completed")
        )

        average_duration = await db.scalar(
            select(func.avg(CallSession.duration))
            .where(CallSession.duration.is_not(None))
        )

        return {
            "total_leads": total_leads or 0,
            "today_calls": today_calls or 0,
            "completed_calls": completed_calls or 0,
            "average_duration": round(average_duration or 0),
        }

    @staticmethod
    async def get_recent_leads(
        db: AsyncSession,
        limit: int = 10,
    ):

        result = await db.execute(
            select(Lead)
            .order_by(Lead.created_at.desc())
            .limit(limit)
        )

        leads = result.scalars().all()

        return [
            {
                "id": str(lead.id),
                "name": lead.name,
                "phone": lead.phone,
                "city": lead.city,
                "budget": lead.budget,
                "status": lead.status,
                "created_at": lead.created_at,
            }
            for lead in leads
        ]

    @staticmethod
    async def get_recent_calls(

        db: AsyncSession,

        limit: int = 10,

    ):

        result = await db.execute(

            select(CallSession, Lead)

            .join(Lead, CallSession.lead_id == Lead.id)

            .order_by(CallSession.started_at.desc())

            .limit(limit)

        )

        rows = result.all()

        return [

            {

                "call_id": str(call.id),

                "lead_id": str(lead.id),

                "name": lead.name,

                "phone": lead.phone,

                "city": lead.city,

                "status": call.status,

                "duration": call.duration,

                "started_at": call.started_at,

            }

            for call, lead in rows

        ]
    
    @staticmethod
    async def get_pipeline(db: AsyncSession):
        result = await db.execute(
            select(
                Lead.status,
                func.count(Lead.id),
            ).group_by(Lead.status)
        )

        rows = result.all()

        return [
            {
                "stage": status,
                "count": count,
            }
            for status, count in rows
        ]