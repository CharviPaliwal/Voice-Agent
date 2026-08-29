from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from backend.crud.lead import (
    create_lead,
    delete_lead,
    get_lead,
    get_leads,
    update_lead,
)
from backend.database.session import get_db
from backend.schemas.lead import (
    LeadCreate,
    LeadResponse,
    LeadUpdate,
)
from backend.services.automation_service import AutomationService
from backend.services.call_service import CallService
from backend.services.settings_service import SettingsService
import logging

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/leads",
    tags=["Leads"],
)


@router.post("", response_model=LeadResponse)
async def create(
    lead: LeadCreate,
    db: AsyncSession = Depends(get_db),
):
    saved_lead = await create_lead(db, lead)
    try:
        if lead.auto_call_mode == "immediate":
            # A scheduled-now row retains a durable audit record and lets the
            # worker handle temporary provider/trial failures consistently.
            await AutomationService.schedule(db, saved_lead.id, delay_minutes=0)
        elif lead.auto_call_mode == "scheduled":
            await AutomationService.schedule(db, saved_lead.id, scheduled_at=lead.auto_call_scheduled_at, delay_minutes=lead.auto_call_delay_minutes)
        elif lead.auto_call_mode == "default":
            settings = await SettingsService.get(db)
            if settings.auto_call_enabled:
                await AutomationService.schedule(db, saved_lead.id, delay_minutes=settings.auto_call_delay_minutes)
    except Exception:
        # Lead creation remains successful even if automation persistence is
        # unavailable; manual calling remains fully usable.
        logger.exception("lead_auto_call_schedule_failed lead_id=%s", saved_lead.id)
    return saved_lead


@router.get("", response_model=list[LeadResponse])
async def list_leads(
    db: AsyncSession = Depends(get_db),
):
    return await get_leads(db)


@router.get("/{lead_id}", response_model=LeadResponse)
async def get(
    lead_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    lead = await get_lead(db, lead_id)

    if not lead:
        raise HTTPException(404, "Lead not found")

    return lead


@router.patch("/{lead_id}", response_model=LeadResponse)
async def update(
    lead_id: UUID,
    update_data: LeadUpdate,
    db: AsyncSession = Depends(get_db),
):
    lead = await get_lead(db, lead_id)

    if not lead:
        raise HTTPException(404, "Lead not found")

    return await update_lead(db, lead, update_data)


@router.delete("/{lead_id}")
async def delete(
    lead_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    lead = await get_lead(db, lead_id)

    if not lead:
        raise HTTPException(404, "Lead not found")

    await delete_lead(db, lead)

    return {"message": "Lead deleted"}
