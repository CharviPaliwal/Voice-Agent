from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import logging

from backend.models.call_report import CallReport

logger = logging.getLogger(__name__)


async def get_call_report(db: AsyncSession, call_session_id):
    result = await db.execute(select(CallReport).where(CallReport.call_session_id == call_session_id))
    return result.scalar_one_or_none()


async def get_recent_call_reports(db: AsyncSession, limit: int = 10):
    result = await db.execute(select(CallReport).order_by(CallReport.created_at.desc()).limit(limit))
    return result.scalars().all()


async def get_lead_call_reports(db: AsyncSession, lead_id):
    result = await db.execute(select(CallReport).where(CallReport.lead_id == lead_id).order_by(CallReport.created_at.desc()))
    return result.scalars().all()


async def get_or_create_call_report(db: AsyncSession, call_session_id, lead_id):
    report = await get_call_report(db, call_session_id)
    if report is None:
        report = CallReport(call_session_id=call_session_id, lead_id=lead_id, status="pending")
        db.add(report)
        try:
            await db.commit()
            await db.refresh(report)
        except Exception:
            await db.rollback()
            logger.exception("call_report_create_failed call_session_id=%s", call_session_id)
            raise
    return report
