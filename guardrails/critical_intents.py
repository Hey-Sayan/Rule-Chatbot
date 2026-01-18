# guardrails/critical_intents.py

"""
This module defines intents that are considered critical or high-risk.
These intents must never be handled fully by automation and should
always be escalated to a human agent.
"""

# High-risk intents that require human intervention
CRITICAL_INTENTS = {
    # Account / data safety
    "critical_human_handoff",
    "account_delete",
    "close_account",
    "data_removal",

    # Security incidents
    "security_breach",
    "account_hacked",
    "unauthorized_access",

    # Legal / compliance
    "legal_complaint",
    "lawsuit_threat",
    "regulatory_complaint",

    # Severe emotional risk
    "critical_sentiment_escalation",
}


def is_critical_intent(intent: str) -> bool:
    """
    Check whether an intent is classified as critical.

    Args:
        intent: Resolved intent name

    Returns:
        True if intent is high-risk, else False
    """
    return intent in CRITICAL_INTENTS
