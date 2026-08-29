from backend.services.orchestrator import VoiceOrchestrator

orchestrator = VoiceOrchestrator()

reply, audio = orchestrator.process_text(
    "TEST_CALL",
    "Hi Batey. I need a 3 BHK apartment in Jaipur under 80 lakh."
)

print(reply)
print(audio)
