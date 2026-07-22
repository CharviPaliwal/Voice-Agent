from urllib import response

from fastapi import APIRouter, Form
from fastapi.responses import Response
from twilio.twiml.voice_response import VoiceResponse, Gather

from config import PUBLIC_URL
from services.orchestrator import VoiceOrchestrator

router = APIRouter()

orchestrator = VoiceOrchestrator()


@router.post("/voice")
async def voice():

    response = VoiceResponse()

    # Play Sarah's greeting
    response.play(f"{PUBLIC_URL}/audio/greeting.mp3")

    gather = Gather(
        input="speech",
        action=f"{PUBLIC_URL}/process",
        method="POST",
        speech_timeout="1",
        language="en-IN",
    )

    response.append(gather)

    return Response(
        content=str(response),
        media_type="application/xml",
    )

@router.post("/process")
async def process(
    SpeechResult: str = Form(default=""),
    CallSid: str = Form(...)
):

    print(f"Customer: {SpeechResult}")

    reply, audio_file = orchestrator.process_text(
        CallSid,
        SpeechResult,
    )

    response = VoiceResponse()

    response.play(f"{PUBLIC_URL}/audio/{audio_file}")

    gather = Gather(
        input="speech",
        action=f"{PUBLIC_URL}/process",
        method="POST",
        speech_timeout="1",
        language="en-IN",
    )

    response.append(gather)

    return Response(
        content=str(response),
        media_type="application/xml",
    )