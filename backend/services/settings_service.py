from backend.config import OPENROUTER_MODEL, SARVAM_TTS_SPEAKER
from backend.models.platform_config import AgentSettings
from backend.services.greeting_service import build_greeting


QUALITY_PRESETS = {
    "efficient": {"max_response_tokens": 80, "conversation_token_budget": 6000, "context_window_size": 12, "rag_retrieval_limit": 2},
    "balanced": {"max_response_tokens": 120, "conversation_token_budget": 12000, "context_window_size": 24, "rag_retrieval_limit": 3},
    "high_quality": {"max_response_tokens": 220, "conversation_token_budget": 24000, "context_window_size": 40, "rag_retrieval_limit": 5},
}


class SettingsService:
    @staticmethod
    async def get(db):
        settings = await db.get(AgentSettings, 1)
        if settings is None:
            settings = AgentSettings(id=1, model=OPENROUTER_MODEL, selected_voice_id=SARVAM_TTS_SPEAKER, selected_voice_name=SARVAM_TTS_SPEAKER)
            db.add(settings)
            await db.commit()
            await db.refresh(settings)
        return settings

    @staticmethod
    async def update(db, values: dict):
        settings = await SettingsService.get(db)
        mode = values.get("conversation_mode")
        if mode in QUALITY_PRESETS:
            for key, value in QUALITY_PRESETS[mode].items():
                if key not in values:
                    setattr(settings, key, value)
        for key, value in values.items():
            if value is not None and hasattr(settings, key):
                setattr(settings, key, value)
        await db.commit()
        await db.refresh(settings)
        return settings

    @staticmethod
    def serialize(settings):
        payload = {column.name: getattr(settings, column.name) for column in settings.__table__.columns}
        payload["greeting_preview"] = build_greeting(settings)
        return payload

    @staticmethod
    def voices(settings):
        # Sarvam's current configured speaker is the only voice guaranteed by
        # this deployment. This endpoint intentionally exposes no invented names.
        voice_id = settings.selected_voice_id or SARVAM_TTS_SPEAKER
        return {"voices": [{"id": voice_id, "name": settings.selected_voice_name or voice_id, "gender": settings.voice_gender or "unspecified", "preview_url": None}]}
