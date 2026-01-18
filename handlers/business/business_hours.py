# handlers/business/business_hours.py

from typing import Dict, Any


def handle_business_hours(
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Handle queries related to business working hours.

    This handler provides general working hours information.
    It does not account for holidays or special schedules.
    """

    return {
        "type": "message",
        "intent": "business_hours_information",
        "message": (
            "Our standard business hours are Monday to Friday, "
            "from 9:00 AM to 6:00 PM. "
            "Hours may vary on public holidays."
        ),
    }
