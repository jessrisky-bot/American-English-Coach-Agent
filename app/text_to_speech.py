from pathlib import Path
import io
import wave

from piper import PiperVoice, SynthesisConfig


BASE_DIR = Path(__file__).resolve().parent.parent
VOICE_PATH = BASE_DIR / "voices" / "en_US-lessac-medium.onnx"


def generate_speech(text):
    voice = PiperVoice.load(str(VOICE_PATH))

    audio_buffer = io.BytesIO()

    syn_config = SynthesisConfig(
        length_scale=1.3,
        sentence_silence=0.4
    )

    with wave.open(audio_buffer, "wb") as wav_file:
        voice.synthesize_wav(
            text,
            wav_file,
            syn_config=syn_config
        )

    audio_buffer.seek(0)

    return audio_buffer.getvalue()