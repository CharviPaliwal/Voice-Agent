from fastapi import APIRouter, Depends, Form
from fastapi.responses import Response
from sqlalchemy.ext.asyncio import AsyncSession
from twilio.twiml.voice_response import Gather, VoiceResponse

from backend.config import PUBLIC_URL
from backend.crud.call_session import update_call_status
from backend.database.session import get_db
from backend.services.call_service import CallService
from backend.services.orchestrator import VoiceOrchestrator

router = APIRouter()


call_service = CallService()


@router.post("/voice")
async def voice():

    response = VoiceResponse()

    # Play Sarah's greeting
    response.play(f"{PUBLIC_URL}/audio/greeting.mp3")

    gather = Gather(
        input="speech",
        action=f"{PUBLIC_URL}/process",
        method="POST",
        speech_timeout="1",
        language="en-IN",
    )

    response.append(gather)

    return Response(
        content=str(response),
        media_type="application/xml",
    )


@router.post("/process")
async def process(
    SpeechResult: str = Form(default=""),
    CallSid: str = Form(...),
    db: AsyncSession = Depends(get_db),
):
    print(f"Customer: {SpeechResult}")

    reply, audio_file = await call_service.process_customer_message(
        db=db,
        call_sid=CallSid,
        speech=SpeechResult,
    )

    response = VoiceResponse()

    response.play(f"{PUBLIC_URL}/audio/{audio_file}")

    gather = Gather(
        input="speech",
        action=f"{PUBLIC_URL}/process",
        method="POST",
        speech_timeout="1",
        language="en-IN",
    )

    response.append(gather)

    return Response(
        content=str(response),
        media_type="application/xml",
    )

@router.post("/call-status")
async def call_status(
    CallSid: str = Form(...),
    CallStatus: str = Form(...),
    CallDuration: str = Form(default="0"),
    db: AsyncSession = Depends(get_db),
):
    print("\n" + "=" * 60)
    print("CALL STATUS UPDATE")
    print(f"SID      : {CallSid}")
    print(f"STATUS   : {CallStatus}")
    print(f"DURATION : {CallDuration}")
    print("=" * 60)

    session = await update_call_status(
        db=db,
        call_sid=CallSid,
        status=CallStatus,
        duration=int(CallDuration or 0),
    )
    from backend.services.lead_insights import LeadInsightsService
    if (
        CallStatus.lower() == "completed"
        and session is not None
    ):
        await LeadInsightsService().analyze_call(
            db=db,
            call_session_id=session.id,
            lead_id=session.lead_id,
        )
    # Next sprint:
    # if CallStatus == "completed" and session:
    #     await LeadInsightsService().analyze_call(
    #         db=db,
    #         call_session_id=session.id,
    #         lead_id=session.lead_id,
    #     )

    return {
        "status": "ok",
        "updated": session is not None,
    }