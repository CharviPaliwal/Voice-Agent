from deepgram import DeepgramClient
from backend.config import DEEPGRAM_API_KEY

client = DeepgramClient(api_key=DEEPGRAM_API_KEY)

print(dir(client.listen.v1.media))