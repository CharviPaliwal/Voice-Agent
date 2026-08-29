import tempfile
import unittest
from pathlib import Path

import httpx

from backend.services.tts import SarvamTTSProvider


class SarvamTTSProviderTests(unittest.TestCase):
    def test_synthesize_streams_mp3_to_the_requested_file(self):
        request = {}

        def handler(received_request: httpx.Request) -> httpx.Response:
            request["url"] = str(received_request.url)
            request["api_key"] = received_request.headers["api-subscription-key"]
            return httpx.Response(200, content=b"mock-mp3-audio")

        client = httpx.Client(transport=httpx.MockTransport(handler))
        provider = SarvamTTSProvider(api_key="test-key", client=client)

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "reply.mp3"
            result = provider.synthesize("Hello from Batey", str(output))

            self.assertEqual(result, str(output))
            self.assertEqual(output.read_bytes(), b"mock-mp3-audio")
            self.assertFalse(output.with_suffix(".mp3.part").exists())

        self.assertEqual(request["url"], "https://api.sarvam.ai/text-to-speech/stream")
        self.assertEqual(request["api_key"], "test-key")
