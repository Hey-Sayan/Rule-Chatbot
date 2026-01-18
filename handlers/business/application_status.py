# handlers/business/application_status.py

from typing import Dict, Any


def handle_application_status(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle queries related to job application status.

    This handler provides guidance only.
    It does not access applicant records or personal data.
    """

    return {
        "type": "message",
        "intent": "application_status_guidance",
        "message": (
            "You can check the status of your application by logging into "
            "the Careers portal using the account you applied with. "
            "Any updates will also be shared via email."
        ),
        "next_steps": [
            "Log in to Careers portal",
            "Check application dashboard",
            "Watch for email updates",
        ],
    }

