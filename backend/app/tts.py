"""
tts.py
------
Wraps Microsoft Edge-TTS to convert text into an mp3 file.
"""

import edge_tts
import os
import hashlib
import asyncio

AUDIO_DIR = "./audio_output"
VOICE = "en-US-AriaNeural"


def _filename_for_text(text: str) -> str:
    text_hash = hashlib.md5(text.encode("utf-8")).hexdigest()
    return f"{text_hash}.mp3"


async def synthesize_speech(text: str) -> str:
    os.makedirs(AUDIO_DIR, exist_ok=True)
    filename = _filename_for_text(text)
    filepath = os.path.join(AUDIO_DIR, filename)

    if not os.path.exists(filepath):
        try:
            communicate = edge_tts.Communicate(text, VOICE)
            await communicate.save(filepath)
        except Exception as e:
            # Surface the real error instead of a bare 500
            raise RuntimeError(f"Edge-TTS synthesis failed: {e}") from e

    # Sanity check: make sure a real file was written, not a 0-byte stub
    if not os.path.exists(filepath) or os.path.getsize(filepath) == 0:
        raise RuntimeError("Edge-TTS produced an empty audio file")

    return filename