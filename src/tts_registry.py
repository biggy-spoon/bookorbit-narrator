"""The one place that lists every TTS provider this sidecar knows how to talk to.
Add a new provider by implementing tts_providers.TTSClient in its own module and
adding it here - TTS_PROVIDER in .env then just names the key."""

from kokoro_client import KokoroClient

TTS_PROVIDERS = {
    "kokoro": KokoroClient,
    # Chatterbox-TTS-Server (https://github.com/devnen/Chatterbox-TTS-Server) exposes
    # the exact same OpenAI-compatible /v1/audio/speech + /v1/audio/voices shape as
    # Kokoro-FastAPI, so it reuses KokoroClient as-is rather than needing its own class.
    "chatterbox": KokoroClient,
}
