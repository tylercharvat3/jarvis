# main.py
import sounddevice as sd
import wave
from wake import WakeWordDetector
from stt import STT
from tts import TTS
from llm import LLMCore  # Import the new LLM class
from handler import ActionHandler  # Import the new Action Handler class
import os
from dotenv import load_dotenv

load_dotenv()

# Your existing configurations
ACCESS_KEY = os.getenv("ACCESS_KEY")
KEYWORD_PATH = "./jarvis.ppn"
STT_MODEL_PATH = r"C:/Users/tyler/Desktop/Dev/Jarvis/models/ggml-base.en.bin"
LLM_MODEL_PATH = r"C:/Users/tyler/Desktop/Dev/Jarvis/models/Phi-3-mini-4k-instruct-q4.gguf" # Example LLM model path
TTS_MODEL_PATH = "./models/en-us-amy-low.onnx"

def record_audio(filename, duration=2, samplerate=16000):
    """Record microphone input to a WAV file."""
    print("Listening...")
    audio = sd.rec(int(duration * samplerate),
                   samplerate=samplerate,
                   channels=1,
                   dtype='int16')
    sd.wait()
    with wave.open(filename, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(samplerate)
        wf.writeframes(audio.tobytes())

def main():
    wake = WakeWordDetector(KEYWORD_PATH, ACCESS_KEY)
    stt = STT(model_path=STT_MODEL_PATH)
    tts = TTS(TTS_MODEL_PATH)
    llm = LLMCore(LLM_MODEL_PATH)  # Instantiate the LLM
    handler = ActionHandler()      # Instantiate the Action Handler

    print("Jarvis is running... Say 'Hey Jarvis'")

    try:
        while True:
            if wake.listen():
                print("Wake word detected!")
                
                # 1. Record and transcribe the user's command
                record_audio("input.wav")
                transcribed_text = stt.transcribe("input.wav")
                print("You said:", transcribed_text)

                # 2. Process the transcribed text with the Action Handler
                # We need to strip the Whisper timestamp from the output
                if "]" in transcribed_text:
                    clean_text = transcribed_text.split("]")[1].strip()
                else:
                    clean_text = transcribed_text.strip()
                
                response_text = handler.handle_input(clean_text)

                # 3. If no command was triggered, use the LLM for a conversational response
                if response_text == "conversational":
                    print("Generating LLM response...")
                    llm_response = llm.generate_response(clean_text)
                    print("Jarvis responded:", llm_response)
                    tts.speak(llm_response)
                else:
                    # 4. A command was triggered, speak the handler's response
                    print("Jarvis responded:", response_text)
                    tts.speak(response_text)
                    
    except KeyboardInterrupt:
        wake.close()

if __name__ == "__main__":
    main()