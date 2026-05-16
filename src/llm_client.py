import os
import requests
import tiktoken
from dotenv import load_dotenv

load_dotenv()

class LLMClient:
    def _init_(self):
        self.host = os.getenv("OLLAMA_HOST")
        self.model = os.getenv("MODEL_NAME")

    def contar_tokens(self, texto):
        encoding = tiktoken.get_encoding("cl100k_base")
        return len(encoding.encode(texto))

    def chat(self, prompt, system="", temp=0.5, max_tokens=300):
        url = f"{self.host}/api/chat"

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": system,
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
            "stream": False,
            "options": {
                "temperature": temp,
                "num_predict": max_tokens,
            },
        }

        try:
            response = requests.post(
                url,
                json=payload,
                timeout=60,
            )

            data = response.json()

            texto = data["message"]["content"]

            return {
                "resposta": texto,
                "tokens_prompt": self.contar_tokens(prompt),
                "tokens_resposta": self.contar_tokens(texto),
            }

        except Exception as e:
            return {
                "resposta": f"Erro: {e}",
                "tokens_prompt": 0,
                "tokens_resposta": 0,
            }