from uuid import uuid4
from datetime import datetime
from typing import TYPE_CHECKING, Optional

from sqlalchemy import String, DateTime, ForeignKey, Text, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship, Mapped, mapped_column

from backend.database.base import Base
# Register related mappers when CallSession is imported directly. This keeps
# report/dashboard queries independent of application import order.
from backend.models.conversation import ConversationMessage  # noqa: F401
from backend.models.lead import Lead  # noqa: F401

if TYPE_CHECKING:
    from .call_report import CallReport


class CallSession(Base):
    __tablename__ = "call_sessions"

    id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )

    lead_id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("leads.id", ondelete="CASCADE"),
        nullable=False,
    )

    twilio_call_sid: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="initiated",
    )

    started_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    ended_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=True,
    )

    duration: Mapped[int] = mapped_column(
        nullable=True,
    )

    summary: Mapped[str] = mapped_column(
        Text,
        nullable=True,
    )

    recording_url: Mapped[str] = mapped_column(
        Text,
        nullable=True,
    )

    # Snapshots taken at call creation keep historical reports truthful when
    # workspace settings are changed later.
    ai_model: Mapped[str | None] = mapped_column(String(255), nullable=True)
    conversation_mode: Mapped[str | None] = mapped_column(String(30), nullable=True)
    voice: Mapped[str | None] = mapped_column(String(255), nullable=True)
    input_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    output_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    total_tokens: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    lead = relationship(
        "Lead",
        back_populates="calls",
    )

    messages = relationship(
        "ConversationMessage",
        back_populates="call",
        cascade="all, delete-orphan",
    )

    report: Mapped[Optional["CallReport"]] = relationship(
        back_populates="call_session",
        uselist=False,
    )
