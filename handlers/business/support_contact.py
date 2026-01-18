# handlers/business/support_contact.py

from typing import Dict, Any


def handle_support_contact(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle technical support contact inquiries.

    This handler redirects users to official support channels
    without collecting issue details or personal information.
    """

    return {
        "type": "message",
        "intent": "technical_support_contact",
        "message": (
            "For technical assistance, please reach out through our official "
            "support channels listed on the Help or Contact page. "
            "Our support team will be able to assist you further."
        ),
        "next_steps": [
            "Visit Help or Contact page",
            "Choose the appropriate support option",
            "Follow the instructions provided",
        ],
    }
