from twilio.rest import Client
from sqlalchemy.ext.asyncio import AsyncSession
from utils.phone import normalize_phone
from config import (
    TWILIO_ACCOUNT_SID,
    TWILIO_AUTH_TOKEN,
    TWILIO_PHONE_NUMBER,
    PUBLIC_URL,
)

from crud.call_session import (
    create_call_session,
    get_call_session_by_sid,
)

from crud.conversation import save_message
from crud.lead import get_lead

from services.orchestrator import VoiceOrchestrator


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

        # Start Twilio Call
        call = self.client.calls.create(
            to=lead.phone,
            from_=TWILIO_PHONE_NUMBER,
            url=f"{PUBLIC_URL}/voice",
        )

        # Save Call Session
        session = await create_call_session(
            db=db,
            lead_id=lead.id,
            call_sid=call.sid,
        )

        return session