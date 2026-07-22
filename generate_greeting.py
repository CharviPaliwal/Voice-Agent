from services.tts import ElevenLabsTTS

tts = ElevenLabsTTS()

output = tts.synthesize(
    text="Hello! Welcome to Haveli and Houses. How can I help you today?",
    output_file="audio/greeting.mp3",
)

print(f"Greeting saved to: {output}")