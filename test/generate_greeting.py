from backend.services.tts import get_tts_provider

tts = get_tts_provider()

tts.synthesize(
    "Hello! Welcome to Haveli and Houses. How can I help you today?",
    "audio/greeting.mp3",
)

print("Greeting generated!")
