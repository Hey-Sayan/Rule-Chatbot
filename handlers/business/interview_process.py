# handlers/business/interview_process.py

from typing import Dict, Any


def handle_interview_process(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle queries about the interview process.

    This handler provides a general overview only.
    Specific steps may vary depending on the role.
    """

    return {
        "type": "message",
        "intent": "interview_process_details",
        "message": (
            "Our interview process typically involves multiple stages, "
            "which may include resume screening, technical or role-based "
            "interviews, and final discussions. The exact steps can vary "
            "depending on the position."
        ),
        "next_steps": [
            "Review role requirements",
            "Prepare for interviews",
            "Watch for interview-related emails",
        ],
    }
