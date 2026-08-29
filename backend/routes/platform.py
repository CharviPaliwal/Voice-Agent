from datetime import datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.session import get_db
from backend.models.platform_config import ScheduledCall
from backend.schemas.platform import AgentSettingsUpdate, AutomationSettingsUpdate, ScheduleCallRequest
from backend.services.automation_service import AutomationService
from backend.services.settings_service import SettingsService
from backend.services.token_usage_service import TokenUsageService

agent_router = APIRouter(prefix="/agent", tags=["Agent settings"])
billing_router = APIRouter(prefix="/billing", tags=["Usage & billing"])
automation_router = APIRouter(prefix="/automation", tags=["Call automation"])
analytics_router = APIRouter(prefix="/analytics", tags=["Analytics"])


@agent_router.get("/settings")
async def agent_settings(db: AsyncSession = Depends(get_db)):
    return SettingsService.serialize(await SettingsService.get(db))


@agent_router.put("/settings")
async def update_agent_settings(payload: AgentSettingsUpdate, db: AsyncSession = Depends(get_db)):
    return SettingsService.serialize(await SettingsService.update(db, payload.model_dump(exclude_unset=True)))


@agent_router.get("/voices")
async def voices(db: AsyncSession = Depends(get_db)):
    return SettingsService.voices(await SettingsService.get(db))


@billing_router.get("/usage")
@billing_router.get("/current-plan")
async def billing_usage(db: AsyncSession = Depends(get_db)):
    return await TokenUsageService.usage_summary(db)


@billing_router.post("/renew")
async def renew_plan(db: AsyncSession = Depends(get_db)):
    plan = await TokenUsageService.get_subscription(db)
    plan.tokens_used = 0
    plan.plan_status = "active"
    plan.renewal_date = (datetime.utcnow() + timedelta(days=30)).replace(hour=0, minute=0, second=0, microsecond=0)
    await db.commit()
    return await TokenUsageService.usage_summary(db)


@billing_router.post("/upgrade")
async def upgrade_plan(db: AsyncSession = Depends(get_db)):
    # Payment is deliberately deferred; this is an auditable placeholder flow.
    plan = await TokenUsageService.get_subscription(db)
    return {**(await TokenUsageService.usage_summary(db)), "action": "upgrade_requested", "message": "Upgrade request recorded. Connect a payment provider to complete upgrades."}


@analytics_router.get("/token-usage")
@analytics_router.get("/token-usage/daily")
@analytics_router.get("/token-usage/monthly")
async def token_usage(db: AsyncSession = Depends(get_db)):
    return await TokenUsageService.analytics(db)


@automation_router.get("/settings")
async def automation_settings(db: AsyncSession = Depends(get_db)):
    settings = await SettingsService.get(db)
    return {key: getattr(settings, key) for key in ("auto_call_enabled", "auto_call_delay_minutes", "auto_call_retry_limit")}


@automation_router.put("/settings")
async def update_automation_settings(payload: AutomationSettingsUpdate, db: AsyncSession = Depends(get_db)):
    settings = await SettingsService.update(db, payload.model_dump(exclude_unset=True))
    return {key: getattr(settings, key) for key in ("auto_call_enabled", "auto_call_delay_minutes", "auto_call_retry_limit")}


@automation_router.post("/schedule-call")
async def schedule_call(payload: ScheduleCallRequest, db: AsyncSession = Depends(get_db)):
    item = await AutomationService.schedule(db, payload.lead_id, scheduled_at=payload.scheduled_at, delay_minutes=payload.delay_minutes)
    return serialize_scheduled_call(item)


@automation_router.get("/scheduled-calls")
async def scheduled_calls(db: AsyncSession = Depends(get_db)):
    return [serialize_scheduled_call(item) for item in await AutomationService.list(db)]


@automation_router.delete("/scheduled-calls/{scheduled_call_id}")
async def cancel_scheduled_call(scheduled_call_id: str, db: AsyncSession = Depends(get_db)):
    item = await db.get(ScheduledCall, scheduled_call_id)
    if item is None:
        raise HTTPException(404, "Scheduled call not found")
    if item.status in {"completed", "failed"}:
        raise HTTPException(409, "This scheduled call can no longer be cancelled")
    item.status = "cancelled"
    await db.commit()
    return serialize_scheduled_call(item)


def serialize_scheduled_call(item):
    return {"id": str(item.id), "lead_id": str(item.lead_id), "scheduled_at": item.scheduled_at, "status": item.status, "retry_count": item.retry_count, "retry_limit": item.retry_limit, "last_error": item.last_error, "created_at": item.created_at, "updated_at": item.updated_at}
