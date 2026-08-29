import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base
# Import related models so SQLAlchemy can resolve string relationships even
# when CallReport is queried independently (for example, dashboard startup).
from backend.models.call_session import CallSession  # noqa: F401
from backend.models.lead import Lead  # noqa: F401


class CallReport(Base):
    __tablename__ = "call_reports"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    call_session_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("call_sessions.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    lead_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("leads.id", ondelete="CASCADE"), nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(20), default="pending", nullable=False)
    executive_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    # These values are model-generated CRM insights, not fixed enum values.
    # Use TEXT so a detailed explanation can never fail a completed call.
    property_type: Mapped[str | None] = mapped_column(Text, nullable=True)
    preferred_location: Mapped[str | None] = mapped_column(Text, nullable=True)
    budget: Mapped[str | None] = mapped_column(Text, nullable=True)
    bedrooms: Mapped[str | None] = mapped_column(Text, nullable=True)
    timeline: Mapped[str | None] = mapped_column(Text, nullable=True)
    buying_purpose: Mapped[str | None] = mapped_column(Text, nullable=True)
    financing_required: Mapped[bool | None] = mapped_column(nullable=True)
    decision_maker: Mapped[str | None] = mapped_column(Text, nullable=True)
    urgency: Mapped[str | None] = mapped_column(Text, nullable=True)
    buying_intent: Mapped[str | None] = mapped_column(Text, nullable=True)
    sentiment: Mapped[str | None] = mapped_column(Text, nullable=True)
    lead_score: Mapped[int | None] = mapped_column(Integer, nullable=True)
    conversation_score: Mapped[int | None] = mapped_column(Integer, nullable=True)
    conversion_likelihood: Mapped[str | None] = mapped_column(Text, nullable=True)
    conversation_quality: Mapped[str | None] = mapped_column(Text, nullable=True)
    next_best_action: Mapped[str | None] = mapped_column(Text, nullable=True)
    recommended_follow_up: Mapped[str | None] = mapped_column(Text, nullable=True)
    confidence_score: Mapped[int | None] = mapped_column(Integer, nullable=True)
    objections: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    questions_asked: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    preferred_amenities: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    action_items: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    risk_factors: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    positive_signals: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    negative_signals: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    recommended_properties: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    input_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    output_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    estimated_cost: Mapped[str | None] = mapped_column(String(50), nullable=True)
    ai_model: Mapped[str | None] = mapped_column(String(255), nullable=True)
    conversation_mode: Mapped[str | None] = mapped_column(String(30), nullable=True)
    voice: Mapped[str | None] = mapped_column(String(255), nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    generated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    call_session = relationship("CallSession", back_populates="report")
    lead = relationship("Lead", back_populates="call_reports")
