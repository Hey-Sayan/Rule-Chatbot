# handlers/system/goodbyes.py

from typing import Dict, Any


def handle_goodbyes(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle goodbye / conversation-ending messages.

    This handler provides a polite closure without
    altering session state or triggering any actions.
    """

    return {
        "type": "message",
        "intent": "goodbyes",
        "message": "Goodbye! If you need help again, feel free to reach out.",
    }
