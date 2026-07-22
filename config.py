from dotenv import load_dotenv
import os

load_dotenv()

# AI
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv(
    "OPENROUTER_MODEL",
    "openai/gpt-4.1-mini"
)

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")

# Twilio
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")

# Database
DATABASE_URL = os.getenv("DATABASE_URL")

# Public URL
PUBLIC_URL = os.getenv("PUBLIC_URL")
print("TWILIO_ACCOUNT_SID:", repr(TWILIO_ACCOUNT_SID))
print("TWILIO_PHONE_NUMBER:", repr(TWILIO_PHONE_NUMBER))
print("PUBLIC_URL:", repr(PUBLIC_URL))