# core/confidence.py

from dataclasses import dataclass


@dataclass(frozen=True)
class ConfidencePolicy:
    """
    Central definition of confidence thresholds.
    Adjusting these values changes system behavior globally.
    """

    MIN_CONFIDENCE: float = 0.75
    CLARIFICATION_CONFIDENCE: float = 0.4


def is_confident(confidence: float) -> bool:
    """
    Decide whether a confidence score is strong enough
    to proceed with an automated intent.

    Returns:
        True  -> safe to act
        False -> require fallback or clarification
    """

    if confidence is None:
        return False

    return confidence >= ConfidencePolicy.MIN_CONFIDENCE


def needs_clarification(confidence: float) -> bool:
    """
    Decide whether the confidence score is in a gray zone
    where clarification may help.
    """

    if confidence is None:
        return False

    return (
        ConfidencePolicy.CLARIFICATION_CONFIDENCE
        <= confidence
        < ConfidencePolicy.MIN_CONFIDENCE
    )
