# llm.py
from llama_cpp import Llama # Llama is the only import you need for this.
import os

class LLMCore:
    def __init__(self, model_path: str):
        # Initialize the Llama model
        self.llm = Llama(
            model_path=model_path,
            n_ctx=4096,
            n_gpu_layers=-1 if os.getenv("USE_GPU", "false").lower() == "true" else 0,
            verbose=False,
            chat_format="chatml",
        )

    def generate_response(self, prompt: str) -> str:
        messages = [
            {"role": "user", "content": prompt}
        ]
        
        # Access the create_chat_completion method directly from the Llama object.
        response_stream = self.llm.create_chat_completion(
            messages=messages,
            stream=False,
            max_tokens=256,
        )
        
        response_text = response_stream["choices"][0]["message"]["content"].strip()
        return response_text