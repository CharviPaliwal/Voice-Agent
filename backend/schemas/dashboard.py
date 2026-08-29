from datetime import datetime
from pydantic import BaseModel


class DashboardStats(BaseModel):
    total_leads: int
    today_calls: int
    completed_calls: int
    average_duration: int


class RecentLead(BaseModel):
    id: str
    name: str
    phone: str
    city: str | None
    budget: str | None
    status: str
    created_at: datetime


class RecentCall(BaseModel):
    call_id: str
    lead_id: str
    name: str
    phone: str
    city: str | None
    status: str
    duration: int | None
    started_at: datetime