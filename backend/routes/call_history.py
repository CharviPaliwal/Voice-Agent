from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.session import get_db
from backend.models.call_session import CallSession
from backend.models.lead import Lead

router = APIRouter(
    prefix="/calls",
    tags=["Call History"],
)


@router.get("/history")
async def call_history(
    db: AsyncSession = Depends(get_db),
):

    result = await db.execute(
        select(CallSession, Lead)
        .join(Lead)
        .order_by(CallSession.started_at.desc())
    )

    rows = result.all()

    return [
        {
            "call_id": str(call.id),
            "lead_name": lead.name,
            "phone": lead.phone,
            "city": lead.city,
            "status": call.status,
            "duration": call.duration,
            "started_at": call.started_at,
            "summary": call.summary,
        }
        for call, lead in rows
    ]