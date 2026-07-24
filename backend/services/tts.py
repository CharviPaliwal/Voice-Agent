from pathlib import Path

from elevenlabs.client import ElevenLabs

from backend.config import ELEVENLABS_API_KEY

BASE_DIR = Path(__file__).resolve().parents[1]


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
            model_id="eleven_flash_v2_5",
            text=text,
        )

        output_path = Path(output_file)
        if not output_path.is_absolute():
            output_path = BASE_DIR / output_path

        with open(output_path, "wb") as f:
            for chunk in audio:
                if chunk:
                    f.write(chunk)

        return output_file