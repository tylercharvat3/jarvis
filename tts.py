import sounddevice as sd
import numpy as np
from piper.voice import PiperVoice

class TTS:
    def __init__(self, model_path="./models/en_US-amy-low.onnx"):
        self.voice = PiperVoice.load(model_path)

    def speak(self, text):
        audio_arrays = []

        # Generate audio in chunks
        for chunk in self.voice.synthesize(text):
            # Convert raw int16 bytes to NumPy array
            samples = np.frombuffer(chunk.audio_int16_bytes, dtype=np.int16)
            audio_arrays.append(samples)

        # Concatenate all chunks
        full_audio = np.concatenate(audio_arrays)

        # Normalize to float32 -1.0 .. 1.0
        full_audio = full_audio.astype(np.float32) / 32768.0

        # Play
        sd.play(full_audio, samplerate=chunk.sample_rate)
        sd.wait()
