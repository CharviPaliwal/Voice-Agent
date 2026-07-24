from backend.services.tts import ElevenLabsTTS

tts = ElevenLabsTTS()

file = tts.synthesize(
    "Hello! I'm Sarah from Haveli and Houses. How can I help you today?"
)

print(file)