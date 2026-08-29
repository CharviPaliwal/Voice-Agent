from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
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

    try:
        session = await service.start_call(
            db,
            lead_id,
        )
    except RuntimeError as error:
        if "Token limit reached" in str(error):
            raise HTTPException(status_code=429, detail={"code": "token_limit_reached", "message": str(error)}) from error
        raise

    return {
        "message": "Call started successfully.",
        "call_session_id": session.id,
        "twilio_call_sid": session.twilio_call_sid,
    }
