"""Additive persistence models for configurable agent usage and calling."""

from datetime import datetime
from uuid import uuid4

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from backend.database.base import Base


class AgentSettings(Base):
    __tablename__ = "agent_settings"

    # The application currently has one workspace. Keeping this a row rather
    # than environment-only configuration makes a future tenant key additive.
    id: Mapped[int] = mapped_column(Integer, primary_key=True, default=1)
    conversation_mode: Mapped[str] = mapped_column(String(30), default="balanced", nullable=False)
    max_response_tokens: Mapped[int] = mapped_column(Integer, default=120, nullable=False)
    conversation_token_budget: Mapped[int] = mapped_column(Integer, default=12000, nullable=False)
    context_window_size: Mapped[int] = mapped_column(Integer, default=24, nullable=False)
    rag_retrieval_limit: Mapped[int] = mapped_column(Integer, default=3, nullable=False)
    model: Mapped[str | None] = mapped_column(String(255), nullable=True)
    selected_voice_id: Mapped[str | None] = mapped_column(String(255), nullable=True)
    selected_voice_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    voice_gender: Mapped[str | None] = mapped_column(String(30), nullable=True)
    agent_display_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
    company_name: Mapped[str] = mapped_column(String(255), default="Haveli and Houses", nullable=False)
    introduction_mode: Mapped[str] = mapped_column(String(40), default="business_representative", nullable=False)
    custom_greeting: Mapped[str | None] = mapped_column(Text, nullable=True)
    auto_call_enabled: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    auto_call_delay_minutes: Mapped[int] = mapped_column(Integer, default=5, nullable=False)
    auto_call_retry_limit: Mapped[int] = mapped_column(Integer, default=2, nullable=False)
    enforcement_strategy: Mapped[str] = mapped_column(String(30), default="warn", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)


class TokenUsage(Base):
    __tablename__ = "token_usage"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    call_id: Mapped[UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("call_sessions.id", ondelete="SET NULL"), nullable=True, index=True)
    conversation_id: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
    lead_id: Mapped[UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("leads.id", ondelete="SET NULL"), nullable=True, index=True)
    input_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    output_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    model: Mapped[str | None] = mapped_column(String(255), nullable=True)
    source: Mapped[str] = mapped_column(String(30), default="provider", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False, index=True)


class SubscriptionUsage(Base):
    __tablename__ = "subscription_usage"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, default=1)
    plan_name: Mapped[str] = mapped_column(String(100), default="Starter", nullable=False)
    total_token_limit: Mapped[int] = mapped_column(Integer, default=500000, nullable=False)
    tokens_used: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    renewal_date: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    plan_status: Mapped[str] = mapped_column(String(30), default="active", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)


class ScheduledCall(Base):
    __tablename__ = "scheduled_calls"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    lead_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("leads.id", ondelete="CASCADE"), nullable=False, index=True)
    scheduled_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(30), default="scheduled", nullable=False, index=True)
    retry_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    retry_limit: Mapped[int] = mapped_column(Integer, default=2, nullable=False)
    last_error: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
