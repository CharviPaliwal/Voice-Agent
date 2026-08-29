from pydantic import BaseModel


class LeadInsightsSchema(BaseModel):
    summary: str

    score: int

    priority: str

    buying_intent: str

    sentiment: str

    recommended_action: str

    budget: str | None = None

    city: str | None = None

    preferred_locality: str | None = None

    property_type: str | None = None

    bedrooms: str | None = None

    loan_required: bool | None = None