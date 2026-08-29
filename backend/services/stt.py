from pathlib import Path

from deepgram import DeepgramClient
from backend.config import DEEPGRAM_API_KEY

client = DeepgramClient(api_key=DEEPGRAM_API_KEY)


def speech_to_text(audio_file: str):
    audio_path = Path(audio_file)
    if not audio_path.is_absolute():
        audio_path = Path(__file__).resolve().parents[1] / audio_path

    with open(audio_path, "rb") as f:
        audio = f.read()

    response = client.listen.v1.media.transcribe_file(
        request=audio,
        model="nova-3",
        language="en",
        smart_format=True,
    )

    return response.results.channels[0].alternatives[0].transcript