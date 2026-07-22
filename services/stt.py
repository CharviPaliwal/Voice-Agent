from deepgram import DeepgramClient
from config import DEEPGRAM_API_KEY

client = DeepgramClient(api_key=DEEPGRAM_API_KEY)


def speech_to_text(audio_file: str):
    with open(audio_file, "rb") as f:
        audio = f.read()

    response = client.listen.v1.media.transcribe_file(
        request=audio,
        model="nova-3",
        language="en",
        smart_format=True,
    )

    return response.results.channels[0].alternatives[0].transcript