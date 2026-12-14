# Load the evaluated LLM configuration and classify tickets using Groq.

import json
import time

from dotenv import load_dotenv
from langfuse.openai import OpenAI

from backend.app.core.settings import settings, BACKEND_ROOT


class LLMClassifier:

    def __init__(self):

        # Load environment variables required by Langfuse.
        load_dotenv(BACKEND_ROOT / ".env")

        # Load our previously evaluated LLM configuration.
        with open(settings.llm_config_path, encoding="utf-8") as file:
            self.config = json.load(file)

        # Initialize the Groq client with Langfuse instrumentation.
        self.client = OpenAI(
            base_url=settings.groq_base_url,
            api_key=settings.groq_api_key.get_secret_value()
        )

    def classify(self, subject: str, description: str) -> dict:

        start_time = time.perf_counter()

        response = self.client.chat.completions.create(
            model=self.config["model"],
            messages=[
                {
                    "role": "system",
                    "content": self.config["plain_text_prompt"]
                },
                {
                    "role": "user",
                    "content": (
                        f"\nSubject: {subject}"
                        f"\nDescription: {description}\n"
                    )
                }
            ],
            temperature=self.config["temperature"],
            reasoning_effort=self.config["reasoning_effort"],
            max_completion_tokens=self.config["max_completion_tokens"]
        )

        prediction = (
            response.choices[0].message.content or ""
        ).strip()

        return {
            "category": prediction,
            "valid_category": prediction in self.config["categories"],
            "finish_reason": response.choices[0].finish_reason,
            "model": response.model,
            "latency_ms": (
                time.perf_counter() - start_time
            ) * 1000,
            "total_tokens": response.usage.total_tokens
        }