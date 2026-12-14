# Combine local classification, LLM fallback, and human review routing.

import time

from openai import APIError

from backend.app.core.settings import settings
from backend.app.services.local_classifier import LocalClassifier
from backend.app.services.llm_classifier import LLMClassifier


class HybridClassifier:

    def __init__(self):

        self.local_classifier = LocalClassifier()
        self.llm_classifier = LLMClassifier()
        self.threshold = settings.confidence_threshold

    def classify(self, subject: str, description: str) -> dict:

        start_time = time.perf_counter()

        local_result = self.local_classifier.classify(
            subject,
            description
        )

        result = {
            "local_category": local_result["category"],
            "local_confidence": local_result["confidence"],
            "llm_category": None,
            "total_tokens": 0,
            "error": None
        }

        if local_result["confidence"] >= self.threshold:

            result.update({
                "category": local_result["category"],
                "route": "local",
                "requires_human_review": False
            })

        else:

            try:

                llm_result = self.llm_classifier.classify(
                    subject,
                    description
                )

                result["llm_category"] = llm_result["category"]
                result["total_tokens"] = llm_result["total_tokens"]

                if (
                    llm_result["valid_category"]
                    and llm_result["finish_reason"] == "stop"
                ):

                    result.update({
                        "category": llm_result["category"],
                        "route": "llm",
                        "requires_human_review": False
                    })

                else:

                    result.update({
                        "category": None,
                        "route": "human_review",
                        "requires_human_review": True,
                        "error": "Invalid or incomplete LLM response"
                    })

            except APIError:

                result.update({
                    "category": None,
                    "route": "human_review",
                    "requires_human_review": True,
                    "error": "LLM service unavailable"
                })

        result["latency_ms"] = (
            time.perf_counter() - start_time
        ) * 1000

        return result