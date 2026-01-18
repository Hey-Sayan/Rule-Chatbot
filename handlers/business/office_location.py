# handlers/business/office_location.py

from typing import Dict, Any


def handle_office_location(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle office location inquiries.

    This handler provides high-level location information only.
    It does not provide directions or precise coordinates.
    """

    return {
        "type": "message",
        "intent": "office_location",
        "message": (
            "Our office locations are listed on the Contact page of our website. "
            "You can find city-level details and office addresses there."
        ),
        "next_steps": [
            "Visit Contact page",
            "Select your city",
            "View office address details",
        ],
    }
