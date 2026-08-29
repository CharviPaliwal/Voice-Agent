from fastapi import APIRouter, BackgroundTasks, Depends, Form
from fastapi.responses import Response
import logging
from sqlalchemy.ext.asyncio import AsyncSession
from twilio.twiml.voice_response import Gather, VoiceResponse

from backend.config import PUBLIC_URL
from backend.crud.call_session import update_call_status
from backend.database.session import get_db
from backend.services.call_service import CallService
from backend.services.call_report import CallReportService, generate_call_report_task
from backend.services.greeting_service import DEFAULT_GREETING, AUDIO_DIR, generate_greeting, greeting_filename
from backend.services.settings_service import SettingsService
import asyncio

router = APIRouter()


call_service = CallService()
logger = logging.getLogger(__name__)


def _gather_response(response: VoiceResponse):
    gather = Gather(
        input="speech",
        action=f"{PUBLIC_URL}/process",
        method="POST",
        speech_timeout="auto",
        timeout=6,
        action_on_empty_result=True,
        language="en-IN",
    )
    response.append(gather)


@router.post("/voice")
async def voice(
    CallSid: str = Form(default=""),
    db: AsyncSession = Depends(get_db),
):

    response = VoiceResponse()

    filename = greeting_filename(CallSid) if CallSid else ""
    try:
        if CallSid and not (AUDIO_DIR / filename).exists():
            settings = await SettingsService.get(db)
            await asyncio.to_thread(generate_greeting, CallSid, settings)
        if filename and (AUDIO_DIR / filename).exists():
            response.play(f"{PUBLIC_URL}/audio/{filename}")
        else:
            response.say(DEFAULT_GREETING)
    except Exception:
        logger.exception("outbound_greeting_playback_failed call_sid=%s", CallSid)
        response.say(DEFAULT_GREETING)

    _gather_response(response)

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
    response = VoiceResponse()
    if not SpeechResult.strip():
        response.say("I did not catch that. Could you please say that again?", voice="Polly.Aditi")
        _gather_response(response)
        return Response(content=str(response), media_type="application/xml")

    try:
        reply, audio_file = await call_service.process_customer_message(db=db, call_sid=CallSid, speech=SpeechResult)
        response.play(f"{PUBLIC_URL}/audio/{audio_file}")
    except Exception:
        # Twilio must still receive valid TwiML when a provider lookup, LLM, or
        # audio generation fails; otherwise it treats the webhook as failed and
        # may end the call.
        logger.exception("voice_turn_failed call_sid=%s", CallSid)
        response.say("I’m sorry, I had a brief technical issue. Could you please repeat that?", voice="Polly.Aditi")

    _gather_response(response)

    return Response(
        content=str(response),
        media_type="application/xml",
    )

@router.post("/call-status")
async def call_status(
    background_tasks: BackgroundTasks,
    CallSid: str = Form(...),
    CallStatus: str = Form(...),
    CallDuration: str = Form(default="0"),
    db: AsyncSession = Depends(get_db),
):
    logger.info("twilio_call_status call_sid=%s status=%s duration=%s", CallSid, CallStatus, CallDuration)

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
        # Queue call intelligence after responding to Twilio. This does not
        # participate in the live voice turn or add customer-facing latency.
        try:
            report = await CallReportService().queue(db=db, call_session_id=session.id, lead_id=session.lead_id)
            if report is not None:
                background_tasks.add_task(generate_call_report_task, report.call_session_id)
        except Exception:
            logger.exception("call_report_queue_failed call_sid=%s", CallSid)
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
