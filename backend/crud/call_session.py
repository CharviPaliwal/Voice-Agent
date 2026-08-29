from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.call_session import CallSession


async def create_call_session(
    db: AsyncSession,
    lead_id,
    call_sid: str,
    *,
    ai_model: str | None = None,
    conversation_mode: str | None = None,
    voice: str | None = None,
):
    """
    Create a new call session when an outbound call starts.
    """

    session = CallSession(
        lead_id=lead_id,
        twilio_call_sid=call_sid,
        status="initiated",
        ai_model=ai_model,
        conversation_mode=conversation_mode,
        voice=voice,
    )

    db.add(session)
    await db.commit()
    await db.refresh(session)

    return session


async def add_token_usage(db: AsyncSession, session: CallSession, input_tokens: int, output_tokens: int):
    session.input_tokens += input_tokens
    session.output_tokens += output_tokens
    session.total_tokens += input_tokens + output_tokens
    await db.commit()
    await db.refresh(session)
    return session


async def get_call_session_by_sid(
    db: AsyncSession,
    call_sid: str,
):
    """
    Retrieve a call session using the Twilio Call SID.
    """

    result = await db.execute(
        select(CallSession).where(
            CallSession.twilio_call_sid == call_sid
        )
    )

    return result.scalar_one_or_none()


async def update_call_status(
    db: AsyncSession,
    call_sid: str,
    status: str,
    duration: int | None = None,
):
    """
    Update the call status and duration.

    If the call has completed, also set the end time.
    """

    session = await get_call_session_by_sid(
        db,
        call_sid,
    )

    if session is None:
        return None

    session.status = status

    if duration is not None:
        session.duration = duration

    if status.lower() == "completed":
        session.ended_at = datetime.utcnow()

    await db.commit()
    await db.refresh(session)

    return session
