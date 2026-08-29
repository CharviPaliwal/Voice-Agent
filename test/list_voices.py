"""Sarvam speakers are configured directly with SARVAM_TTS_SPEAKER.

See Sarvam's current TTS documentation for the model-specific supported speakers.
"""

from backend.config import SARVAM_TTS_MODEL, SARVAM_TTS_SPEAKER

print(f"Sarvam TTS model: {SARVAM_TTS_MODEL}")
print(f"Configured speaker: {SARVAM_TTS_SPEAKER}")
