from twilio.rest import Client
from sqlalchemy.ext.asyncio import AsyncSession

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

        print("Calling from:", repr(TWILIO_PHONE_NUMBER))
        print("Calling to:", repr(lead.phone))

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
        )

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

        # Save customer message
        if speech.strip():
            await save_message(
                db=db,
                call_session_id=session.id,
                speaker="customer",
                message=speech,
            )

        # Generate Sarah's reply
        reply, audio_file = self.orchestrator.process_text(
            call_sid,
            speech,
        )

        # Save Sarah's reply
        await save_message(
            db=db,
            call_session_id=session.id,
            speaker="assistant",
            message=reply,
        )

        return reply, audio_file