from pathlib import Path
import io
import wave

from piper import PiperVoice, SynthesisConfig


BASE_DIR = Path(__file__).resolve().parent.parent
VOICE_PATH = BASE_DIR / "voices" / "en_US-lessac-medium.onnx"

import re


def clean_text_for_speech(text):
    text = re.sub(r"\be\.g\.", "for example", text, flags=re.IGNORECASE)
    text = re.sub(r"\bi\.e\.", "that is", text, flags=re.IGNORECASE)

    text = re.sub(r"\*+", "", text)
    text = re.sub(r"#+\s*", "", text)
    text = re.sub(r"`+", "", text)
    text = re.sub(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", "", text)

    return text.strip()

def generate_speech(text):
    voice = PiperVoice.load(str(VOICE_PATH))

    audio_buffer = io.BytesIO()

    syn_config = SynthesisConfig(
        length_scale=1.3,
        sentence_silence=0.4
    )

    with wave.open(audio_buffer, "wb") as wav_file:
        voice.synthesize_wav(
            clean_text_for_speech(text),
            wav_file,
            syn_config=syn_config
        )

    audio_buffer.seek(0)

    return audio_buffer.getvalue()