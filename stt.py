import subprocess

class STT:
    def __init__(self,
                 model_path=r"C:/Users/tyler/Desktop/Dev/Jarvis/models/ggml-base.en.bin",
                 whisper_path=r"C:/Users/tyler/Desktop/Dev/Jarvis/whisper.cpp/build/bin/Release/whisper-cli.exe"):
        self.model_path = model_path
        self.whisper_path = whisper_path

    def transcribe(self, audio_path="input.wav"):
        cmd = [
            self.whisper_path,
            "-m", self.model_path,
            "-f", audio_path,
            "--language", "en"
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout.strip()
