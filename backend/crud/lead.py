from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError

from backend.models.lead import Lead
from backend.schemas.lead import LeadCreate, LeadUpdate
from backend.utils.phone import normalize_phone


async def create_lead(db: AsyncSession, lead: LeadCreate):

    data = lead.model_dump(exclude={"auto_call_mode", "auto_call_delay_minutes", "auto_call_scheduled_at"})

    # Normalize phone number
    data["phone"] = normalize_phone(data["phone"])

    new_lead = Lead(**data)

    db.add(new_lead)

    try:
        await db.commit()
        await db.refresh(new_lead)

    except IntegrityError:
        await db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Lead with this phone number already exists.",
        )

    return new_lead


async def get_leads(db: AsyncSession):
    result = await db.execute(select(Lead))
    return result.scalars().all()


async def get_lead(db: AsyncSession, lead_id):
    result = await db.execute(
        select(Lead).where(Lead.id == lead_id)
    )
    return result.scalar_one_or_none()


async def update_lead(
    db: AsyncSession,
    db_lead: Lead,
    update: LeadUpdate,
):
    data = update.model_dump(exclude_unset=True)

    # Normalize phone if it is being updated
    if "phone" in data:
        data["phone"] = normalize_phone(data["phone"])

    for key, value in data.items():
        setattr(db_lead, key, value)

    try:
        await db.commit()
        await db.refresh(db_lead)

    except IntegrityError:
        await db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Lead with this phone number already exists.",
        )

    return db_lead


async def delete_lead(
    db: AsyncSession,
    db_lead: Lead,
):
    await db.delete(db_lead)
    await db.commit()
