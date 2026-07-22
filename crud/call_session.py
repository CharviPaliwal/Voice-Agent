from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.call_session import CallSession


async def create_call_session(
    db: AsyncSession,
    lead_id,
    call_sid: str,
):
    session = CallSession(
        lead_id=lead_id,
        twilio_call_sid=call_sid,
        status="initiated",
    )

    db.add(session)
    await db.commit()
    await db.refresh(session)

    return session


async def get_call_session_by_sid(
    db: AsyncSession,
    call_sid: str,
):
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
):
    session = await get_call_session_by_sid(db, call_sid)

    if not session:
        return None

    session.status = status

    await db.commit()
    await db.refresh(session)

    return session