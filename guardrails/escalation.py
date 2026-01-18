# guardrails/escalation.py

from typing import Dict, Any


def escalate_to_human(
    intent: str,
    session: Dict[str, Any],
    reason: str,
) -> Dict[str, Any]:
    """
    Escalate the current conversation to a human agent.

    Args:
        intent: Resolved intent that triggered escalation
        session: Current session context
        reason: Reason for escalation (audit-friendly)

    Returns:
        Structured escalation response
    """

    return {
        "type": "handoff",
        "target": "human_agent",
        "intent": intent,
        "reason": reason,
        "session_id": session.get("session_id"),
        "message": (
            "I’m connecting you with a human support agent "
            "who can assist you further."
        ),
    }
