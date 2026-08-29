from backend.services.transcript_builder import TranscriptBuilder
from backend.services.llm_extract import LLMExtractor
from backend.crud.lead_insights import create_or_update_lead_insights

class LeadInsightsService:

    def __init__(self):
        self.extractor = LLMExtractor()

    async def analyze_call(
        self,
        db,
        call_session_id: int,
        lead_id: int,
    ):
        # Build transcript
        transcript = await TranscriptBuilder.build(
            db=db,
            call_session_id=call_session_id,
        )

        # Extract structured insights
        insights = await self.extractor.extract(transcript)

        record = await create_or_update_lead_insights(
            db=db,
            lead_id=lead_id,
            insights=insights,
        )

        return record