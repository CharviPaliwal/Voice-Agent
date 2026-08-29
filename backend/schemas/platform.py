from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field


class AgentSettingsUpdate(BaseModel):
    conversation_mode: Literal["efficient", "balanced", "high_quality"] | None = None
    max_response_tokens: int | None = Field(default=None, ge=20, le=4000)
    conversation_token_budget: int | None = Field(default=None, ge=500, le=200000)
    context_window_size: int | None = Field(default=None, ge=2, le=200)
    rag_retrieval_limit: int | None = Field(default=None, ge=1, le=20)
    model: str | None = Field(default=None, max_length=255)
    selected_voice_id: str | None = Field(default=None, max_length=255)
    selected_voice_name: str | None = Field(default=None, max_length=255)
    voice_gender: str | None = Field(default=None, max_length=30)
    agent_display_name: str | None = Field(default=None, max_length=100)
    company_name: str | None = Field(default=None, min_length=1, max_length=255)
    introduction_mode: Literal["business_representative", "named_representative", "custom"] | None = None
    custom_greeting: str | None = Field(default=None, max_length=1000)
    enforcement_strategy: Literal["warn", "block_new_calls"] | None = None


class AutomationSettingsUpdate(BaseModel):
    auto_call_enabled: bool | None = None
    auto_call_delay_minutes: int | None = Field(default=None, ge=0, le=10080)
    auto_call_retry_limit: int | None = Field(default=None, ge=0, le=10)


class ScheduleCallRequest(BaseModel):
    lead_id: UUID
    scheduled_at: datetime | None = None
    delay_minutes: int | None = Field(default=None, ge=0, le=10080)
