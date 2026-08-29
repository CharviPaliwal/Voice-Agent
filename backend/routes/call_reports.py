from datetime import datetime, timedelta

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from sqlalchemy.exc import ProgrammingError
from sqlalchemy.ext.asyncio import AsyncSession

from backend.crud.call_report import get_call_report, get_lead_call_reports, get_recent_call_reports
from backend.database.session import get_db
from backend.services.call_report import CallReportService, generate_call_report_task

router = APIRouter(prefix="/call-reports", tags=["Call Intelligence"])
STALE_REPORT_AFTER = timedelta(seconds=75)


async def resolve_stale_report(db, report):
    """Do not leave a user-facing report in a permanent loading state."""
    if (
        report.status in {"pending", "generating"}
        and report.updated_at
        and report.updated_at < datetime.utcnow() - STALE_REPORT_AFTER
    ):
        report.status = "failed"
        report.error_message = "Report generation timed out. The transcript is preserved and can be regenerated safely."
        await db.commit()
        await db.refresh(report)
    return report


@router.get("/recent")
async def recent_call_reports(db: AsyncSession = Depends(get_db)):
    try:
        reports = await get_recent_call_reports(db)
    except ProgrammingError:
        # Allows a rolling deployment to keep the dashboard usable until the
        # idempotent startup migration has completed.
        return []
    return [await serialize_report(db, await resolve_stale_report(db, report)) for report in reports]


@router.get("/lead/{lead_id}")
async def lead_call_reports(lead_id: str, db: AsyncSession = Depends(get_db)):
    try:
        reports = await get_lead_call_reports(db, lead_id)
    except ProgrammingError:
        return []
    return [await serialize_report(db, await resolve_stale_report(db, report)) for report in reports]


@router.get("/{call_session_id}")
async def call_report(call_session_id: str, db: AsyncSession = Depends(get_db)):
    report = await get_call_report(db, call_session_id)
    if report is None:
        raise HTTPException(status_code=404, detail="Call report not found")
    report = await resolve_stale_report(db, report)
    return await serialize_report(db, report, include_transcript=True)


@router.post("/{call_session_id}/regenerate")
async def regenerate_call_report(call_session_id: str, background_tasks: BackgroundTasks, db: AsyncSession = Depends(get_db)):
    report = await get_call_report(db, call_session_id)
    if report is None:
        raise HTTPException(status_code=404, detail="Call report not found")
    report.status = "pending"
    report.error_message = None
    await db.commit()
    background_tasks.add_task(generate_call_report_task, report.call_session_id)
    return {"status": "queued", "call_session_id": call_session_id}


async def serialize_report(db, report, include_transcript=False):
    from sqlalchemy import select
    from backend.models.call_session import CallSession
    from backend.models.conversation import ConversationMessage
    from backend.models.lead import Lead

    result = await db.execute(select(CallSession, Lead).join(Lead).where(CallSession.id == report.call_session_id))
    call, lead = result.one()
    payload = {
        "id": str(report.id), "call_session_id": str(report.call_session_id), "lead_id": str(report.lead_id),
        "lead_name": lead.name, "call_status": call.status, "call_duration": call.duration, "call_started_at": call.started_at,
        "report_status": report.status, "error_message": report.error_message, "generated_at": report.generated_at,
        **{column.name: getattr(report, column.name) for column in report.__table__.columns if column.name not in {"id", "call_session_id", "lead_id", "status", "error_message", "generated_at", "created_at", "updated_at"}},
    }
    payload["transcript"] = []
    if include_transcript:
        messages = await db.execute(select(ConversationMessage).where(ConversationMessage.call_session_id == report.call_session_id).order_by(ConversationMessage.created_at))
        payload["transcript"] = [{"speaker": message.speaker, "message": message.message, "created_at": message.created_at} for message in messages.scalars().all()]
    return payload
