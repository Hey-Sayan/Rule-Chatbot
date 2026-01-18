# handlers/business/job_openings.py

from typing import Dict, Any


def handle_job_openings(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle job openings inquiry.

    This handler provides directional guidance only.
    It does not fetch real-time job listings or perform searches.
    """

    return {
        "type": "message",
        "intent": "job_openings_inquiry",
        "message": (
            "You can explore our current job openings on the Careers page. "
            "Roles are updated regularly based on business needs."
        ),
        "next_steps": [
            "Visit Careers page",
            "Filter roles by location or domain",
            "Apply for a suitable position",
        ],
    }
