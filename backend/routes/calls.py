from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.session import get_db
from backend.services.call_service import CallService

router = APIRouter(
    prefix="/calls",
    tags=["Calls"],
)

service = CallService()


@router.post("/start/{lead_id}")
async def start_call(
    lead_id: UUID,
    db: AsyncSession = Depends(get_db),
):

    session = await service.start_call(
        db,
        lead_id,
    )

    return {
        "message": "Call started successfully.",
        "call_session_id": session.id,
        "twilio_call_sid": session.twilio_call_sid,
    }