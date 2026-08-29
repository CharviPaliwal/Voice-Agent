"""Provider-neutral token accounting and subscription allowance checks."""

from __future__ import annotations

from datetime import datetime, timedelta
from math import ceil

from sqlalchemy import func, select

from backend.models.platform_config import SubscriptionUsage, TokenUsage


def normalize_usage(usage, prompt_text: str = "", completion_text: str = "") -> dict:
    """Use provider metadata when present; mark a conservative fallback otherwise."""
    prompt = getattr(usage, "prompt_tokens", None) if usage is not None else None
    completion = getattr(usage, "completion_tokens", None) if usage is not None else None
    if prompt is not None or completion is not None:
        prompt, completion = int(prompt or 0), int(completion or 0)
        return {"input_tokens": prompt, "output_tokens": completion, "total_tokens": prompt + completion, "source": "provider"}
    prompt, completion = ceil(len(prompt_text) / 4), ceil(len(completion_text) / 4)
    return {"input_tokens": prompt, "output_tokens": completion, "total_tokens": prompt + completion, "source": "estimated"}


class TokenUsageService:
    @staticmethod
    async def get_subscription(db):
        plan = await db.get(SubscriptionUsage, 1)
        if plan is None:
            plan = SubscriptionUsage(id=1)
            db.add(plan)
            await db.commit()
            await db.refresh(plan)
        return plan

    @staticmethod
    async def record(db, *, call_id=None, conversation_id=None, lead_id=None, model=None, usage=None, prompt_text="", completion_text=""):
        details = normalize_usage(usage, prompt_text, completion_text)
        plan = await TokenUsageService.get_subscription(db)
        record = TokenUsage(call_id=call_id, conversation_id=conversation_id, lead_id=lead_id, model=model, **details)
        db.add(record)
        plan.tokens_used += details["total_tokens"]
        ratio = plan.tokens_used / max(plan.total_token_limit, 1)
        plan.plan_status = "limit_reached" if ratio >= 1 else "approaching_limit" if ratio >= .8 else "active"
        await db.commit()
        return record

    @staticmethod
    async def usage_summary(db):
        plan = await TokenUsageService.get_subscription(db)
        now = datetime.utcnow()
        start_today = datetime(now.year, now.month, now.day)
        start_month = datetime(now.year, now.month, 1)
        today = await db.scalar(select(func.coalesce(func.sum(TokenUsage.total_tokens), 0)).where(TokenUsage.created_at >= start_today))
        month = await db.scalar(select(func.coalesce(func.sum(TokenUsage.total_tokens), 0)).where(TokenUsage.created_at >= start_month))
        calls = await db.scalar(select(func.count(func.distinct(TokenUsage.call_id))).where(TokenUsage.call_id.is_not(None))) or 0
        remaining = max(plan.total_token_limit - plan.tokens_used, 0)
        return {"plan_name": plan.plan_name, "total_token_limit": plan.total_token_limit, "tokens_used": plan.tokens_used, "tokens_remaining": remaining, "usage_percentage": round(plan.tokens_used / max(plan.total_token_limit, 1) * 100, 1), "renewal_date": plan.renewal_date, "plan_status": plan.plan_status, "today_tokens": int(today or 0), "month_tokens": int(month or 0), "average_tokens_per_call": round((month or 0) / calls) if calls else 0}

    @staticmethod
    async def analytics(db):
        summary = await TokenUsageService.usage_summary(db)
        start = datetime.utcnow() - timedelta(days=6)
        rows = await db.execute(select(func.date(TokenUsage.created_at), func.sum(TokenUsage.total_tokens)).where(TokenUsage.created_at >= start).group_by(func.date(TokenUsage.created_at)).order_by(func.date(TokenUsage.created_at)))
        expensive = await db.execute(select(TokenUsage.call_id, TokenUsage.lead_id, func.sum(TokenUsage.total_tokens).label("tokens")).where(TokenUsage.call_id.is_not(None)).group_by(TokenUsage.call_id, TokenUsage.lead_id).order_by(func.sum(TokenUsage.total_tokens).desc()).limit(5))
        return {**summary, "daily_trend": [{"date": str(day), "tokens": int(tokens)} for day, tokens in rows.all()], "most_expensive_conversations": [{"call_id": str(call_id), "lead_id": str(lead_id) if lead_id else None, "total_tokens": int(tokens)} for call_id, lead_id, tokens in expensive.all()]}
