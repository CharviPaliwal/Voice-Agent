from backend.services.llm import ask_llm
from backend.services.tts import text_to_speech

user_message = "I'm looking for a 3 BHK apartment in Jaipur under 80 lakh."

reply = ask_llm(user_message)

print("\nBatey:\n")
print(reply)

audio_file = text_to_speech(reply, "reply.mp3")

print(f"\nVoice saved as {audio_file}")
