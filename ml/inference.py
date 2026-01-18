# ml/inference.py

from typing import Optional

from ml.intent_classifier import IntentClassifier, MLIntentPrediction


class MLInference:
    """
    Safe wrapper around ML intent classification.
    Ensures ML failures never affect core chatbot flow.
    """

    def __init__(self, classifier: IntentClassifier):
        self.classifier = classifier

    def predict(self, text: str) -> Optional[MLIntentPrediction]:
        """
        Execute ML inference safely.

        Returns:
            MLIntentPrediction if successful, else None.
        """

        if not text:
            return None

        try:
            prediction = self.classifier.predict(text)
        except Exception:
            # ML must NEVER break the pipeline
            return None

        if not prediction:
            return None

        # Basic sanity checks
        if not prediction.intent:
            return None

        if prediction.confidence is None:
            return None

        return prediction
