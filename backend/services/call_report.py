import asyncio
import json
import logging
from datetime import datetime

from sqlalchemy import select

from backend.crud.call_report import get_call_report, get_or_create_call_report
from backend.crud.lead_insights import create_or_update_lead_insights
from backend.database.session import AsyncSessionLocal
from backend.models.call_session import CallSession
from backend.models.conversation import ConversationMessage
from backend.models.lead import Lead
from backend.prompts.call_report import CALL_REPORT_PROMPT
from backend.schemas.call_report import CallReportAnalysis
from backend.schemas.lead_insights import LeadInsightsSchema
from backend.services.llm import OpenRouterLLM
from backend.services.token_usage_service import TokenUsageService
from backend.crud.call_session import add_token_usage

logger = logging.getLogger(__name__)
REPORT_GENERATION_TIMEOUT_SECONDS = 45


class CallReportService:
    def __init__(self):
        self.llm = None

    async def queue(self, db, call_session_id, lead_id):
        report = await get_or_create_call_report(db, call_session_id, lead_id)
        return None if report.status == "completed" else report

    async def generate(self, db, call_session_id):
        """Generate a report without allowing a persistence failure to escape.

        The phone call has already completed at this point. A failed report must
        be isolated to this background task and leave the session reusable.
        """
        try:
            report = await get_call_report(db, call_session_id)
            if report is None:
                logger.warning("call_report_missing call_session_id=%s", call_session_id)
                return None

            report.status = "generating"
            report.error_message = None
            await db.commit()

            call, lead, transcript = await self._load_call_data(db, call_session_id)
            if not transcript:
                raise ValueError("No conversation messages were recorded for this call")

            analysis, usage = await self._analyze(transcript, lead)
            if usage is not None:
                token_record = await TokenUsageService.record(
                    db, call_id=call.id, conversation_id=f"report:{call.id}", lead_id=lead.id,
                    model=self.llm.model if self.llm else None, **usage,
                )
                await add_token_usage(db, call, token_record.input_tokens, token_record.output_tokens)
            self._apply_analysis(report, analysis)
            report.input_tokens = call.input_tokens or 0
            report.output_tokens = call.output_tokens or 0
            report.total_tokens = call.total_tokens or 0
            report.ai_model = call.ai_model
            report.conversation_mode = call.conversation_mode
            report.voice = call.voice
            await self._sync_lead_insights(db, lead.id, analysis)
            report.status = "completed"
            report.generated_at = datetime.utcnow()
            call.summary = analysis.executive_summary
            await db.commit()
            await db.refresh(report)
            logger.info("call_report_completed call_session_id=%s", call_session_id)
            return report
        except Exception as error:
            logger.exception("call_report_failed call_session_id=%s", call_session_id)
            return await self._mark_failed(db, call_session_id, error)

    @staticmethod
    async def _mark_failed(db, call_session_id, error):
        """Rollback before recording a failure to avoid PendingRollbackError."""
        try:
            await db.rollback()
            report = await get_call_report(db, call_session_id)
            if report is None:
                logger.error("call_report_failure_not_persisted call_session_id=%s", call_session_id)
                return None

            report.status = "failed"
            # error_message is TEXT; keep the complete diagnostic rather than
            # trimming it to fit a legacy VARCHAR limit.
            report.error_message = str(error)
            await db.commit()
            await db.refresh(report)
            return report
        except Exception:
            # The report write may itself fail (for example during a database
            # outage). Always reset the async session and contain the task error.
            logger.exception("call_report_failure_status_write_failed call_session_id=%s", call_session_id)
            await db.rollback()
            return None

    async def _load_call_data(self, db, call_session_id):
        result = await db.execute(select(CallSession, Lead).join(Lead).where(CallSession.id == call_session_id))
        row = result.one_or_none()
        if row is None:
            raise ValueError("Call session not found")
        call, lead = row
        message_result = await db.execute(select(ConversationMessage).where(ConversationMessage.call_session_id == call_session_id).order_by(ConversationMessage.created_at))
        messages = message_result.scalars().all()
        transcript = "\n".join(f"{'Customer' if message.speaker == 'customer' else 'Batey'}: {message.message}" for message in messages)
        return call, lead, transcript

    async def _analyze(self, transcript, lead):
        if self.llm is None:
            self.llm = OpenRouterLLM()
        messages = [
            {"role": "system", "content": CALL_REPORT_PROMPT},
            {"role": "user", "content": f"Lead context:\nName: {lead.name}\nPhone: {lead.phone}\n\nTranscript:\n{transcript}"},
        ]
        # Provider clients run in a worker thread. Give the report a bounded
        # lifetime so a stalled upstream request cannot leave the CRM report in
        # the "generating" state forever.
        try:
            response = await asyncio.wait_for(
                asyncio.to_thread(self.llm.chat, messages=messages, temperature=0, max_tokens=900),
                timeout=REPORT_GENERATION_TIMEOUT_SECONDS,
            )
        except TimeoutError as error:
            raise TimeoutError("Call report analysis timed out; it can be regenerated safely.") from error
        content = (response.choices[0].message.content or "").strip()
        if content.startswith("```"):
            content = content.strip("`").removeprefix("json").strip()
        return CallReportAnalysis.model_validate(json.loads(content)), {
            "usage": getattr(response, "usage", None),
            "prompt_text": str(messages),
            "completion_text": content,
        }

    @staticmethod
    def _apply_analysis(report, analysis):
        for field, value in analysis.model_dump().items():
            setattr(report, field, value)

    @staticmethod
    async def _sync_lead_insights(db, lead_id, analysis):
        priority = "Hot" if analysis.lead_score >= 80 else "Warm" if analysis.lead_score >= 50 else "Cold"
        await create_or_update_lead_insights(
            db=db,
            lead_id=lead_id,
            insights=LeadInsightsSchema(
                summary=analysis.executive_summary,
                score=analysis.lead_score,
                priority=priority,
                buying_intent=analysis.buying_intent or "Unknown",
                sentiment=analysis.sentiment or "Unknown",
                recommended_action=analysis.next_best_action or "Continue qualification",
                budget=analysis.budget,
                city=None,
                preferred_locality=analysis.preferred_location,
                property_type=analysis.property_type,
                bedrooms=analysis.bedrooms,
                loan_required=analysis.financing_required,
            ),
        )


async def generate_call_report_task(call_session_id):
    """Background task with an independent session; never uses the webhook session."""
    try:
        async with AsyncSessionLocal() as db:
            await CallReportService().generate(db, call_session_id)
    except Exception:
        # A task failure must never affect Twilio's completed-call webhook.
        logger.exception("call_report_background_task_failed call_session_id=%s", call_session_id)
