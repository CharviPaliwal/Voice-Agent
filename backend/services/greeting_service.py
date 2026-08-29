"""Centralized, provider-independent identity and opening greeting handling."""

from __future__ import annotations

from pathlib import Path

from backend.services.tts import get_tts_provider

BASE_DIR = Path(__file__).resolve().parents[1]
AUDIO_DIR = BASE_DIR / "audio"
DEFAULT_COMPANY_NAME = "Haveli and Houses"
DEFAULT_GREETING = "Hi, I’m calling from Haveli and Houses. Is this a good time to talk?"


def build_greeting(settings) -> str:
    company_name = (getattr(settings, "company_name", None) or DEFAULT_COMPANY_NAME).strip()
    mode = getattr(settings, "introduction_mode", None) or "business_representative"
    if mode == "custom":
        custom = (getattr(settings, "custom_greeting", None) or "").strip()
        if custom:
            return custom
    if mode == "named_representative":
        agent_name = (getattr(settings, "agent_display_name", None) or "").strip()
        if agent_name:
            return f"Hi, I’m {agent_name} from {company_name}. Is this a good time to talk?"
    # Keep the default wording exactly stable for existing workspaces while
    # allowing an explicitly configured company to be substituted.
    if company_name == DEFAULT_COMPANY_NAME:
        return DEFAULT_GREETING
    return f"Hi, I’m calling from {company_name}. Is this a good time to talk?"


def greeting_filename(call_sid: str) -> str:
    return f"greeting_{call_sid}.mp3"


def generate_greeting(call_sid: str, settings) -> str:
    """Render an outbound greeting with the chosen TTS voice, not agent name."""
    AUDIO_DIR.mkdir(exist_ok=True)
    filename = greeting_filename(call_sid)
    get_tts_provider(getattr(settings, "selected_voice_id", None)).synthesize(
        build_greeting(settings), str(AUDIO_DIR / filename)
    )
    return filename
