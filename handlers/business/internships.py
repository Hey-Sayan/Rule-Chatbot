# handlers/business/internships.py

from typing import Dict, Any


def handle_internships(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle internship opportunity inquiries.

    This handler offers guidance only and does not
    accept or process applications.
    """

    return {
        "type": "message",
        "intent": "internship_opportunities",
        "message": (
            "Internship opportunities are announced on our Careers page "
            "when available. Each listing includes eligibility details "
            "and application instructions."
        ),
        "next_steps": [
            "Visit Careers page",
            "Check internship listings",
            "Review eligibility criteria",
        ],
    }
