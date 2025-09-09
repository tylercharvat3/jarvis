import pvporcupine
import pyaudio
import struct
import os

class WakeWordDetector:
    def __init__(self, keyword_path, access_key):
        self.porcupine = pvporcupine.create(
            access_key=access_key,
            keyword_paths=[keyword_path]
        )
        self.pa = pyaudio.PyAudio()
        self.stream = self.pa.open(
            rate=self.porcupine.sample_rate,
            channels=1,
            format = pyaudio.paInt16,
            input=True,
            frames_per_buffer=self.porcupine.frame_length
        )
    def listen(self):
        pcm = self.stream.read(self.porcupine.frame_length, exception_on_overflow=False)
        pcm = struct.unpack_from("h" * self.porcupine.frame_length, pcm)
        result = self.porcupine.process(pcm)
        return result >= 0

    def close(self):
        self.stream.close()
        self.pa.terminate()
        self.porcupine.delete()