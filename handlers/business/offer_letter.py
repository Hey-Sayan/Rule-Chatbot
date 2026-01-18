# handlers/business/offer_letter.py

from typing import Dict, Any


def handle_offer_letter(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle queries related to offer letters.

    This handler provides general information only.
    It does not confirm offers or share documents.
    """

    return {
        "type": "message",
        "intent": "offer_letter_information",
        "message": (
            "Offer letters are shared directly with selected candidates "
            "via official email communication. If you have completed all "
            "interview stages, please watch for updates from our HR team."
        ),
        "next_steps": [
            "Check your email inbox",
            "Look for official HR communication",
            "Follow instructions mentioned in the email",
        ],
    }
