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

router = APIRouter(
    prefix="/leads",
    tags=["Leads"],
)


@router.post("", response_model=LeadResponse)
async def create(
    lead: LeadCreate,
    db: AsyncSession = Depends(get_db),
):
    return await create_lead(db, lead)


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