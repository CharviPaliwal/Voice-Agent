from backend.services.stt import speech_to_text

text = speech_to_text("output.mp3")

print(text)