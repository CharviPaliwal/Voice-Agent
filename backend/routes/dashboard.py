from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.session import get_db
from backend.services.dashboard import DashboardService

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)


@router.get("/stats")
async def dashboard_stats(
    db=Depends(get_db),
):
    return await DashboardService.get_stats(db)


@router.get("/recent-leads")
async def recent_leads(
    db=Depends(get_db),
):
    return await DashboardService.get_recent_leads(db)


@router.get("/recent-calls")
async def recent_calls(
    db=Depends(get_db),
):
    return await DashboardService.get_recent_calls(db)

