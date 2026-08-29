"""Provider-neutral text-to-speech boundary for the voice call pipeline."""

from __future__ import annotations

import logging
import os
from pathlib import Path
from time import perf_counter
from typing import Protocol

import httpx

from backend.config import (
    SARVAM_API_KEY,
    SARVAM_TTS_LANGUAGE_CODE,
    SARVAM_TTS_MODEL,
    SARVAM_TTS_PACE,
    SARVAM_TTS_SAMPLE_RATE,
    SARVAM_TTS_SPEAKER,
    SARVAM_TTS_TIMEOUT_SECONDS,
    TTS_PROVIDER,
)

BASE_DIR = Path(__file__).resolve().parents[1]
SARVAM_STREAM_URL = "https://api.sarvam.ai/text-to-speech/stream"
logger = logging.getLogger(__name__)


class TTSProvider(Protocol):
    """The small interface used by the orchestrator, independent of a vendor."""

    def synthesize(self, text: str, output_file: str = "output.mp3") -> str:
        """Write spoken audio to ``output_file`` and return that path."""


class TTSConfigurationError(RuntimeError):
    """Raised only when synthesis is requested with incomplete TTS settings."""


class SarvamTTSProvider:
    """Sarvam HTTP-streaming implementation for the existing Twilio ``<Play>`` flow.

    This app gives Twilio a completed MP3 URL, rather than maintaining a Twilio
    Media Stream. Sarvam's HTTP streaming endpoint is therefore the lowest-risk
    option: it streams provider bytes directly to disk without base64 decoding or
    audio transcoding, while leaving all Twilio, STT, and agent behavior unchanged.
    """

    def __init__(
        self,
        *,
        api_key: str | None = None,
        client: httpx.Client | None = None,
    ) -> None:
        self.api_key = api_key if api_key is not None else SARVAM_API_KEY
        self.model = SARVAM_TTS_MODEL
        self.speaker = SARVAM_TTS_SPEAKER
        self.language_code = SARVAM_TTS_LANGUAGE_CODE
        self.sample_rate = SARVAM_TTS_SAMPLE_RATE
        self.pace = SARVAM_TTS_PACE
        self._client = client or httpx.Client(timeout=SARVAM_TTS_TIMEOUT_SECONDS)

    def synthesize(self, text: str, output_file: str = "output.mp3") -> str:
        if not text or not text.strip():
            raise ValueError("Cannot synthesize empty text")
        if not self.api_key:
            raise TTSConfigurationError("SARVAM_API_KEY is required when TTS is used")

        output_path = Path(output_file)
        if not output_path.is_absolute():
            output_path = BASE_DIR / output_path
        output_path.parent.mkdir(parents=True, exist_ok=True)
        temporary_path = output_path.with_suffix(f"{output_path.suffix}.part")

        payload = {
            "text": text,
            "language_code": self.language_code,
            "speaker": self.speaker,
            "model": self.model,
            "speech_sample_rate": self.sample_rate,
            "pace": self.pace,
            "enable_preprocessing": True,
            "output_audio_codec": "mp3",
        }
        headers = {"api-subscription-key": self.api_key}
        started_at = perf_counter()
        bytes_written = 0
        first_audio_logged = False
        completed = False

        logger.info("tts_request_started provider=sarvam chars=%s", len(text))
        try:
            with self._client.stream(
                "POST", SARVAM_STREAM_URL, headers=headers, json=payload
            ) as response:
                response.raise_for_status()
                with temporary_path.open("wb") as audio_file:
                    for chunk in response.iter_bytes():
                        if not chunk:
                            continue
                        if not first_audio_logged:
                            logger.info(
                                "tts_first_audio_received provider=sarvam latency_ms=%s",
                                round((perf_counter() - started_at) * 1000),
                            )
                            first_audio_logged = True
                        audio_file.write(chunk)
                        bytes_written += len(chunk)
            if bytes_written == 0:
                raise RuntimeError("Sarvam TTS returned an empty audio stream")
            os.replace(temporary_path, output_path)
            completed = True
        except httpx.HTTPStatusError as exc:
            logger.warning("tts_error provider=sarvam status=%s", exc.response.status_code)
            raise RuntimeError("Sarvam TTS rejected the synthesis request") from exc
        except httpx.HTTPError as exc:
            logger.warning("tts_error provider=sarvam reason=transport_error")
            raise RuntimeError("Sarvam TTS request failed") from exc
        except Exception:
            logger.exception("tts_error provider=sarvam reason=unexpected_error")
            raise
        finally:
            if not completed:
                temporary_path.unlink(missing_ok=True)

        logger.info(
            "tts_audio_stream_completed provider=sarvam bytes=%s duration_ms=%s",
            bytes_written,
            round((perf_counter() - started_at) * 1000),
        )
        return output_file


def get_tts_provider(speaker: str | None = None) -> TTSProvider:
    """Return the configured provider without coupling callers to Sarvam."""
    if TTS_PROVIDER != "sarvam":
        raise TTSConfigurationError(
            "Unsupported TTS_PROVIDER. Set TTS_PROVIDER=sarvam for this deployment."
        )
    provider = SarvamTTSProvider()
    if speaker:
        provider.speaker = speaker
    return provider
