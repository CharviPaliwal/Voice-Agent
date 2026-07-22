from elevenlabs.client import ElevenLabs

from config import ELEVENLABS_API_KEY


class ElevenLabsTTS:

    def __init__(self):
        self.client = ElevenLabs(
            api_key=ELEVENLABS_API_KEY
        )

        # Rachel voice (change later if you prefer)
        self.voice_id = "Wys14OAp2Fbxt6ODa86I"

    def synthesize(
        self,
        text: str,
        output_file: str = "output.mp3",
    ) -> str:

        audio = self.client.text_to_speech.convert(
            voice_id=self.voice_id,
            model_id="eleven_multilingual_v2",
            text=text,
        )

        with open(output_file, "wb") as f:
            for chunk in audio:
                if chunk:
                    f.write(chunk)

        return output_file