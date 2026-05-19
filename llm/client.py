import os
import time
from groq import Groq
from dotenv import load_dotenv
load_dotenv()

class LLMClient:

    def __init__(self, model: str = "openai/gpt-oss-120b",max_retries: int = 2):
        self.model = model
        self.max_retries = max_retries
        api_key = os.getenv("GROQ_API_KEY")
        self.client = Groq(api_key=api_key)

    def call(self, prompt: str, temperature: float = 0.2):

        for attempt in range(self.max_retries + 1):

            try:

                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a QA testing assistant."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=temperature
                )

                return response.choices[0].message.content

            except Exception as e:

                if attempt == self.max_retries:
                    raise RuntimeError(f"LLM failed: {str(e)}")

                time.sleep(2)


_client = None


def get_client():
    global _client

    if _client is None:
        _client = LLMClient()

    return _client


def call_llm(prompt: str):
    return get_client().call(prompt)