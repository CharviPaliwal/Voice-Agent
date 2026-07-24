from backend.services.tts import ElevenLabsTTS

tts = ElevenLabsTTS()

tts.synthesize(
    "Hello! Welcome to Haveli and Houses. How can I help you today?",
    "audio/greeting.mp3",
)

print("Greeting generated!")