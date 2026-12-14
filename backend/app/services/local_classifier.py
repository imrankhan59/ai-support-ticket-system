# Load trained models and classify support tickets locally.

import joblib
import numpy as np
from sentence_transformers import SentenceTransformer

from backend.app.core.settings import settings


class LocalClassifier:

    def __init__(self):

        self.embedding_model = SentenceTransformer(
            str(settings.embedding_model_path),
            device="cpu"
        )

        self.classifier = joblib.load(
            settings.classifier_path
        )

    def classify(self, subject: str, description: str) -> dict:

        text = f"{subject} {description}"

        embedding = self.embedding_model.encode(
            [text],
            normalize_embeddings=True,
            show_progress_bar=False
        )

        probabilities = self.classifier.predict_proba(
            embedding
        )[0]

        predicted_index = np.argmax(probabilities)

        return {
            "category": str(
                self.classifier.classes_[predicted_index]
            ),
            "confidence": float(
                probabilities[predicted_index]
            ),
            "model": "MiniLM + Logistic Regression"
        }