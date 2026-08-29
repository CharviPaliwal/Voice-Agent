import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base

if TYPE_CHECKING:
    from .call_session import CallSession
    from .call_report import CallReport


class Lead(Base):
    __tablename__ = "leads"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    phone: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False,
    )

    email: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    city: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    budget: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    property_type: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    bedrooms: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True,
    )

    source: Mapped[str] = mapped_column(
        String(50),
        default="Manual",
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="NEW",
    )

    assigned_to: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    calls: Mapped[list["CallSession"]] = relationship(
        back_populates="lead",
        cascade="all, delete-orphan",
    )

    call_reports: Mapped[list["CallReport"]] = relationship(
        back_populates="lead",
        cascade="all, delete-orphan",
    )
