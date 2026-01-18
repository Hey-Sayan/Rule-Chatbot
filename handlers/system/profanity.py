# handlers/system/profanity.py

from typing import Dict, Any


def handle_profanity(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle profane or abusive user input.

    This handler is intentionally calm and neutral.
    It discourages abusive language without escalating
    or terminating the conversation.
    """

    return {
        "type": "message",
        "intent": "profanity",
        "message": (
            "Let’s keep the conversation respectful. "
            "I’m here to help if you have a question."
        ),
    }
