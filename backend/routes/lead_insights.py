from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.session import get_db
from backend.crud.lead_insights import get_lead_insights

router = APIRouter(
    prefix="/lead-insights",
    tags=["Lead Insights"],
)


@router.get("/{lead_id}")
async def lead_insights(
    lead_id: int,
    db: AsyncSession = Depends(get_db),
):
    record = await get_lead_insights(
        db,
        lead_id,
    )

    if record is None:
        return {
            "message": "No insights found."
        }

    return record