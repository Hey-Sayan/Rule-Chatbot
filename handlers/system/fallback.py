# handlers/system/fallback.py

from typing import Dict, Any


def handle_fallback(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle unrecognized or unsupported user queries.

    This handler is intentionally conservative:
    - No guessing
    - No retries
    - Clear guidance on supported topics
    """

    return {
        "type": "message",
        "intent": "fallback_unhandled",
        "message": (
            "I’m not fully sure I understood that. "
            "I can help with job openings, applications, interviews, "
            "internships, office details, or support queries."
        ),
        "suggested_topics": [
            "Job openings",
            "How to apply",
            "Application status",
            "Interview process",
            "Internships",
            "Office location",
            "Support contact",
        ],
    }
