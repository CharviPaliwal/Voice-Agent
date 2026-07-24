from pathlib import Path

from backend.services.tts import ElevenLabsTTS

BASE_DIR = Path(__file__).resolve().parent
AUDIO_DIR = BASE_DIR / "audio"
AUDIO_DIR.mkdir(exist_ok=True)

tts = ElevenLabsTTS()

output = tts.synthesize(
    text="Hello! Welcome to Haveli and Houses. How can I help you today?",
    output_file=str(AUDIO_DIR / "greeting.mp3"),
)

print(f"Greeting saved to: {output}")