# handlers/system/sentiment.py

from typing import Dict, Any

from guardrails.escalation import escalate_to_human


def handle_critical_sentiment(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle critical emotional or distressed sentiment.

    Once this handler is triggered, automation stops
    and the conversation is handed off to a human agent.
    """

    return escalate_to_human(
        intent="critical_sentiment_escalation",
        session=session,
        reason="Detected critical or distressed user sentiment",
    )
