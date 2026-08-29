from pathlib import Path
import logging
from time import perf_counter

from backend.services.agent import BateyAgent
from backend.services.memory import ConversationMemory
from backend.services.tts import TTSProvider, get_tts_provider

BASE_DIR = Path(__file__).resolve().parents[1]
AUDIO_DIR = BASE_DIR / "audio"
AUDIO_DIR.mkdir(exist_ok=True)
logger = logging.getLogger(__name__)


class VoiceOrchestrator:
    """
    Coordinates one phone conversation.

    Responsibilities:
    - Maintain conversation memory
    - Talk to BateyAgent
    - Convert replies to speech
    """

    def __init__(self):

        self.agent = BateyAgent()
        self.tts: TTSProvider = get_tts_provider()

        # Active conversations
        # key = CallSid
        self.sessions = {}

    def get_memory(self, call_sid: str):

        if call_sid not in self.sessions:
            self.sessions[call_sid] = ConversationMemory()

        return self.sessions[call_sid]

    def process_text(
        self,
        call_sid: str,
        user_text: str,
        settings=None,
    ):
        started_at = perf_counter()
        logger.info("voice_turn_started call_sid=%s chars=%s", call_sid, len(user_text))

        memory = self.get_memory(call_sid)

        # The selected voice is resolved per turn so new calls immediately use
        # the persisted configuration without changing the Twilio flow.
        if settings is not None and getattr(settings, "selected_voice_id", None):
            self.tts = get_tts_provider(settings.selected_voice_id)

        reply, usage_records = self.agent.chat_with_usage(
            user_text,
            memory,
            settings,
        )

        filename = AUDIO_DIR / f"reply_{call_sid}.mp3"
        filename_str = str(filename)

        self.tts.synthesize(
            reply,
            filename_str,
        )

        logger.info("voice_turn_audio_ready call_sid=%s duration_ms=%s", call_sid, round((perf_counter() - started_at) * 1000))

        return reply, filename.name, usage_records

    def end_call(self, call_sid: str):
        if call_sid in self.sessions:
            del self.sessions[call_sid]
