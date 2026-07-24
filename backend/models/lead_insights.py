import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base


class LeadInsights(Base):
    __tablename__ = "lead_insights"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    lead_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("leads.id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
    )

    score: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    priority: Mapped[str] = mapped_column(
        String(20),
        default="Cold",
    )

    summary: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    buying_intent: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    sentiment: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )

    recommended_action: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    budget: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    city: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    preferred_locality: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    property_type: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    bedrooms: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    loan_required: Mapped[bool | None] = mapped_column(
    Boolean,
    nullable=True,
)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    lead = relationship("Lead")