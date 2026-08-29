from pathlib import Path

from backend.services.tts import get_tts_provider

BASE_DIR = Path(__file__).resolve().parent
AUDIO_DIR = BASE_DIR / "audio"
AUDIO_DIR.mkdir(exist_ok=True)

tts = get_tts_provider()

output = tts.synthesize(
    text="Hi, I’m calling from Haveli and Houses. Is this a good time to talk?",
    output_file=str(AUDIO_DIR / "greeting.mp3"),
)

print(f"Greeting saved to: {output}")
