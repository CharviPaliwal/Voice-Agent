from twilio.rest import Client
from sqlalchemy.ext.asyncio import AsyncSession
import asyncio
import logging

from backend.config import (
    TWILIO_ACCOUNT_SID,
    TWILIO_AUTH_TOKEN,
    TWILIO_PHONE_NUMBER,
    PUBLIC_URL,
)

from backend.crud.call_session import (
    create_call_session,
    get_call_session_by_sid,
)

from backend.crud.conversation import save_message
from backend.crud.lead import get_lead

from backend.services.orchestrator import VoiceOrchestrator
from backend.services.settings_service import SettingsService
from backend.services.token_usage_service import TokenUsageService
from backend.crud.call_session import add_token_usage
from backend.services.greeting_service import generate_greeting

logger = logging.getLogger(__name__)


class CallService:

    def __init__(self):
        self.client = Client(
            TWILIO_ACCOUNT_SID,
            TWILIO_AUTH_TOKEN,
        )

        self.orchestrator = VoiceOrchestrator()

    async def start_call(
        self,
        db: AsyncSession,
        lead_id,
    ):
        lead = await get_lead(db, lead_id)

        if not lead:
            raise Exception("Lead not found.")

        logger.info("outbound_call_starting lead_id=%s", lead_id)
        settings = await SettingsService.get(db)
        usage = await TokenUsageService.usage_summary(db)
        if usage["plan_status"] == "limit_reached" and settings.enforcement_strategy == "block_new_calls":
            raise RuntimeError("Token limit reached. Upgrade or renew your plan before starting new calls.")

        call = self.client.calls.create(
            to=lead.phone,
            from_=TWILIO_PHONE_NUMBER,
            url=f"{PUBLIC_URL}/voice",
            status_callback=f"{PUBLIC_URL}/call-status",
            status_callback_event=[
                "initiated",
                "ringing",
                "answered",
                "completed",
            ],
            status_callback_method="POST",
        )

        session = await create_call_session(
            db=db,
            lead_id=lead.id,
            call_sid=call.sid,
            ai_model=settings.model,
            conversation_mode=settings.conversation_mode,
            voice=settings.selected_voice_name or settings.selected_voice_id,
        )
        try:
            # The greeting is rendered with the configured Sarvam speaker before
            # Twilio reaches /voice. A rendering failure does not cancel a call;
            # the webhook supplies the same neutral spoken fallback.
            await asyncio.to_thread(generate_greeting, call.sid, settings)
        except Exception:
            logger.exception("outbound_greeting_generation_failed call_sid=%s", call.sid)

        return session

    async def process_customer_message(
        self,
        db: AsyncSession,
        call_sid: str,
        speech: str,
    ):
        """
        Handles one turn of the conversation.
        """

        session = await get_call_session_by_sid(
            db,
            call_sid,
        )

        if session is None:
            raise Exception("Call session not found.")

        # Persist the customer utterance before processing so a later provider failure
        # does not lose the conversation record.
        if speech.strip():
            await save_message(
                db=db,
                call_session_id=session.id,
                speaker="customer",
                message=speech,
            )

        # LLM, retrieval, and TTS clients are synchronous. Run them off the
        # FastAPI event loop so parallel Twilio webhooks are not blocked.
        settings = await SettingsService.get(db)
        reply, audio_file, usage_records = await asyncio.to_thread(
            self.orchestrator.process_text,
            call_sid,
            speech,
            settings,
        )

        for usage in usage_records:
            record = await TokenUsageService.record(
                db, call_id=session.id, conversation_id=call_sid, lead_id=session.lead_id,
                model=settings.model, **usage,
            )
            await add_token_usage(db, session, record.input_tokens, record.output_tokens)

        # Save Batey's reply
        await save_message(
            db=db,
            call_session_id=session.id,
            speaker="assistant",
            message=reply,
        )

        logger.info("voice_turn_completed call_sid=%s", call_sid)

        return reply, audio_file
