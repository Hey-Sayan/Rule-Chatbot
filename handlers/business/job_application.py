# handlers/business/job_application.py

from typing import Dict, Any


def handle_job_application(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle queries related to the job application process.

    This handler provides guidance only.
    It does NOT submit applications or collect personal data.
    """

    return {
        "type": "message",
        "intent": "job_application_process",
        "message": (
            "To apply for a job, please visit our Careers page and "
            "select the role that matches your profile. "
            "You can then submit your application online."
        ),
        "next_steps": [
            "Visit the Careers page",
            "Browse open roles",
            "Submit application online",
        ],
    }
