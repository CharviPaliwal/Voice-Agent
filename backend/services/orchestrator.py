from pathlib import Path

from backend.services.agent import SarahAgent
from backend.services.memory import ConversationMemory
from backend.services.tts import ElevenLabsTTS

BASE_DIR = Path(__file__).resolve().parents[1]
AUDIO_DIR = BASE_DIR / "audio"
AUDIO_DIR.mkdir(exist_ok=True)


class VoiceOrchestrator:
    """
    Coordinates one phone conversation.

    Responsibilities:
    - Maintain conversation memory
    - Talk to SarahAgent
    - Convert replies to speech
    """

    def __init__(self):

        self.agent = SarahAgent()
        self.tts = ElevenLabsTTS()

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
    ):
        print("\n" + "=" * 60)
        print(f"CALL : {call_sid}")
        print(f"CUSTOMER : {user_text}")

        memory = self.get_memory(call_sid)

        reply = self.agent.chat(
            user_text,
            memory,
        )

        print(f"SARAH : {reply}")

        filename = AUDIO_DIR / f"reply_{call_sid}.mp3"
        filename_str = str(filename)

        self.tts.synthesize(
            reply,
            filename_str,
        )

        print(f"Generated Audio : {filename_str}")
        print("=" * 60 + "\n")

        return reply, filename.name

    def end_call(self, call_sid: str):
        if call_sid in self.sessions:
            del self.sessions[call_sid]