# ml/intent_classifier.py

from dataclasses import dataclass
from typing import Optional, Dict, Any


@dataclass
class MLIntentPrediction:
    """
    Standardized ML intent prediction result.
    """
    intent: str
    confidence: float
    payload: Optional[Dict[str, Any]] = None


class IntentClassifier:
    """
    Abstract ML intent classifier interface.

    Any ML model (fastText, sklearn, transformer, LLM)
    must conform to this interface to be safely plugged
    into the system.
    """

    def predict(self, text: str) -> Optional[MLIntentPrediction]:
        """
        Predict intent from normalized text.

        Args:
            text: Normalized user input

        Returns:
            MLIntentPrediction if confident signal exists,
            else None.

        NOTE:
        - This method must NEVER raise.
        - Confidence calibration is expected to be handled
          during model training, not here.
        """
        raise NotImplementedError(
            "IntentClassifier.predict() must be implemented"
        )
