from datetime import datetime
from typing import Literal, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr


class LeadBase(BaseModel):
    name: str
    phone: str
    email: Optional[EmailStr] = None
    city: Optional[str] = None
    budget: Optional[str] = None
    property_type: Optional[str] = None
    bedrooms: Optional[str] = None
    source: str = "Manual"
    assigned_to: Optional[str] = None
    notes: Optional[str] = None


class LeadCreate(LeadBase):
    # These are intentionally request-only controls, not Lead columns. The
    # durable scheduled_calls record owns automation state.
    auto_call_mode: Literal["default", "immediate", "scheduled", "none"] = "default"
    auto_call_delay_minutes: Optional[int] = None
    auto_call_scheduled_at: Optional[datetime] = None


class LeadUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    city: Optional[str] = None
    budget: Optional[str] = None
    property_type: Optional[str] = None
    bedrooms: Optional[str] = None
    status: Optional[str] = None
    assigned_to: Optional[str] = None
    notes: Optional[str] = None


class LeadResponse(LeadBase):
    id: UUID
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
