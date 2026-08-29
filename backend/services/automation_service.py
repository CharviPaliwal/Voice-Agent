"""Database-backed outbound scheduling; no in-memory timers are relied on."""

from __future__ import annotations

import asyncio
import logging
from datetime import datetime, timedelta

from sqlalchemy import select

from backend.database.session import AsyncSessionLocal
from backend.models.platform_config import ScheduledCall
from backend.services.settings_service import SettingsService

logger = logging.getLogger(__name__)


class AutomationService:
    @staticmethod
    async def schedule(db, lead_id, *, scheduled_at=None, delay_minutes=None, retry_limit=None):
        settings = await SettingsService.get(db)
        scheduled_at = scheduled_at or datetime.utcnow() + timedelta(minutes=delay_minutes if delay_minutes is not None else settings.auto_call_delay_minutes)
        item = ScheduledCall(lead_id=lead_id, scheduled_at=scheduled_at, retry_limit=retry_limit if retry_limit is not None else settings.auto_call_retry_limit)
        db.add(item)
        await db.commit()
        await db.refresh(item)
        return item

    @staticmethod
    async def list(db):
        result = await db.execute(select(ScheduledCall).order_by(ScheduledCall.scheduled_at.desc()))
        return result.scalars().all()

    @staticmethod
    async def process_due():
        async with AsyncSessionLocal() as db:
            result = await db.execute(select(ScheduledCall).where(ScheduledCall.status == "scheduled", ScheduledCall.scheduled_at <= datetime.utcnow()).order_by(ScheduledCall.scheduled_at).limit(20))
            scheduled = result.scalars().all()
            for item in scheduled:
                item.status = "processing"
            await db.commit()
            for item in scheduled:
                try:
                    # Local import avoids a router/service import cycle.
                    from backend.services.call_service import CallService
                    await CallService().start_call(db, item.lead_id)
                    item.status = "completed"
                    item.last_error = None
                except Exception:
                    logger.exception("scheduled_call_failed scheduled_call_id=%s", item.id)
                    item.retry_count += 1
                    item.last_error = "Outbound call could not be initiated. Check telephony provider account permissions."
                    if item.retry_count <= item.retry_limit:
                        item.status = "scheduled"
                        item.scheduled_at = datetime.utcnow() + timedelta(minutes=min(30, 2 ** item.retry_count))
                    else:
                        item.status = "failed"
                await db.commit()


async def scheduler_loop(stop_event: asyncio.Event):
    while not stop_event.is_set():
        try:
            await AutomationService.process_due()
        except Exception:
            logger.exception("scheduled_call_poll_failed")
        try:
            await asyncio.wait_for(stop_event.wait(), timeout=20)
        except TimeoutError:
            pass
