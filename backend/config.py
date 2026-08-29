from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR.parent / ".env")

# AI
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
# Keep the selected provider model in deployment configuration. Do not add a
# code fallback here: a missing value should be detected explicitly rather than
# silently changing the model used for customer conversations.
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL")

TTS_PROVIDER = os.getenv("TTS_PROVIDER", "sarvam").lower()
SARVAM_API_KEY = os.getenv("SARVAM_API_KEY")
SARVAM_TTS_MODEL = os.getenv("SARVAM_TTS_MODEL", "bulbul:v3")
SARVAM_TTS_SPEAKER = os.getenv("SARVAM_TTS_SPEAKER", "shubh")
SARVAM_TTS_LANGUAGE_CODE = os.getenv("SARVAM_TTS_LANGUAGE_CODE", "en-IN")
SARVAM_TTS_SAMPLE_RATE = int(os.getenv("SARVAM_TTS_SAMPLE_RATE", "24000"))
SARVAM_TTS_PACE = float(os.getenv("SARVAM_TTS_PACE", "1.0"))
SARVAM_TTS_TIMEOUT_SECONDS = float(os.getenv("SARVAM_TTS_TIMEOUT_SECONDS", "30"))
DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")

# Twilio
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")

# Database
DATABASE_URL = os.getenv("DATABASE_URL")

# Public URL
PUBLIC_URL = os.getenv("PUBLIC_URL")
