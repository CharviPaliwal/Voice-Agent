from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field, model_validator


TEXT_FIELDS = (
    "executive_summary", "property_type", "preferred_location", "budget", "bedrooms",
    "timeline", "buying_purpose", "decision_maker", "urgency", "buying_intent",
    "sentiment", "conversion_likelihood", "conversation_quality", "next_best_action",
    "recommended_follow_up",
)
LIST_FIELDS = (
    "objections", "questions_asked", "preferred_amenities", "action_items",
    "risk_factors", "positive_signals", "negative_signals", "recommended_properties",
)
SCORE_FIELDS = ("lead_score", "conversation_score", "confidence_score")


def _as_text(value: Any, field_name: str) -> str | None:
    """Normalize imperfect LLM JSON for the string columns used by the CRM."""
    if value is None:
        return None
    if isinstance(value, str):
        return value.strip() or None
    if field_name == "budget" and isinstance(value, dict):
        minimum = value.get("min")
        maximum = value.get("max")
        initial = value.get("initial") or value.get("value")
        if minimum is not None and maximum is not None:
            return f"₹{minimum:,.0f}–₹{maximum:,.0f}" if all(isinstance(item, (int, float)) for item in (minimum, maximum)) else f"{minimum}–{maximum}"
        if initial is not None:
            return f"₹{initial:,.0f}" if isinstance(initial, (int, float)) else str(initial)
    if isinstance(value, dict):
        return ", ".join(f"{key}: {_as_text(item, field_name) or 'Unknown'}" for key, item in value.items()) or None
    if isinstance(value, (list, tuple, set)):
        return ", ".join(filter(None, (_as_text(item, field_name) for item in value))) or None
    return str(value)


def _as_score(value: Any) -> int:
    try:
        score = int(float(value))
    except (TypeError, ValueError):
        return 0
    return max(0, min(score, 100))


def _as_list(value: Any) -> list[str]:
    if value is None:
        return []
    values = value if isinstance(value, (list, tuple, set)) else [value]
    return [text for item in values if (text := _as_text(item, "list_item"))]


class CallReportAnalysis(BaseModel):
    executive_summary: str = "No executive summary could be generated from this call."
    property_type: str | None = None
    preferred_location: str | None = None
    budget: str | None = None
    bedrooms: str | None = None
    timeline: str | None = None
    buying_purpose: str | None = None
    financing_required: bool | None = None
    decision_maker: str | None = None
    urgency: str | None = None
    buying_intent: str | None = None
    sentiment: str | None = None
    lead_score: int = Field(default=0, ge=0, le=100)
    conversation_score: int = Field(default=0, ge=0, le=100)
    conversion_likelihood: str | None = None
    conversation_quality: str | None = None
    next_best_action: str | None = None
    recommended_follow_up: str | None = None
    confidence_score: int = Field(default=0, ge=0, le=100)
    objections: list[str] = Field(default_factory=list)
    questions_asked: list[str] = Field(default_factory=list)
    preferred_amenities: list[str] = Field(default_factory=list)
    action_items: list[str] = Field(default_factory=list)
    risk_factors: list[str] = Field(default_factory=list)
    positive_signals: list[str] = Field(default_factory=list)
    negative_signals: list[str] = Field(default_factory=list)
    recommended_properties: list[str] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def normalize_llm_payload(cls, values: Any):
        """Accept valid JSON variations from providers without exposing failures.

        The database intentionally stores CRM-facing fields such as budget and
        conversation quality as text. Providers sometimes return a numeric
        amount, a range object, or numeric quality score, so normalize those
        values before Pydantic validates the persistent report shape.
        """
        if not isinstance(values, dict):
            return values
        normalized = dict(values)
        for field_name in TEXT_FIELDS:
            if field_name in normalized:
                normalized[field_name] = _as_text(normalized[field_name], field_name)
        for field_name in SCORE_FIELDS:
            if field_name in normalized:
                normalized[field_name] = _as_score(normalized[field_name])
        for field_name in LIST_FIELDS:
            if field_name in normalized:
                normalized[field_name] = _as_list(normalized[field_name])

        financing = normalized.get("financing_required")
        if isinstance(financing, str):
            normalized["financing_required"] = financing.strip().lower() in {"true", "yes", "required", "needed"}
        return normalized


class CallReportResponse(CallReportAnalysis):
    id: str
    call_session_id: str
    lead_id: str
    lead_name: str | None = None
    call_status: str | None = None
    call_duration: int | None = None
    call_started_at: datetime | None = None
    report_status: str
    error_message: str | None = None
    generated_at: datetime | None = None
    transcript: list[dict] = Field(default_factory=list)
