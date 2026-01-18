# handlers/system/greetings.py

from typing import Dict, Any


def handle_greetings(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle greeting messages.

    This handler is intentionally simple and deterministic.
    It does not depend on session history or payload content.
    """

    return {
        "type": "message",
        "intent": "greetings",
        "message": "Hello! How can I help you today?",
    }
