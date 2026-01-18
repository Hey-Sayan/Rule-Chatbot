# core/router.py

from typing import Dict, Any, Callable

# System handlers
from handlers.system.greetings import handle_greetings
from handlers.system.goodbyes import handle_goodbyes
from handlers.system.profanity import handle_profanity
from handlers.system.sentiment import handle_critical_sentiment
from handlers.system.fallback import handle_fallback

# Business handlers
from handlers.business.job_application import handle_job_application
from handlers.business.job_openings import handle_job_openings
from handlers.business.internships import handle_internships
from handlers.business.application_status import handle_application_status
from handlers.business.interview_process import handle_interview_process
from handlers.business.offer_letter import handle_offer_letter
from handlers.business.support_contact import handle_support_contact
from handlers.business.business_hours import handle_business_hours
from handlers.business.office_location import handle_office_location


# Central intent → handler registry
INTENT_HANDLER_MAP: Dict[str, Callable[..., Dict[str, Any]]] = {
    # ---- System intents ----
    "greetings": handle_greetings,
    "goodbyes": handle_goodbyes,
    "gratitude": handle_greetings,  # polite reuse, no extra logic
    "profanity": handle_profanity,
    "critical_sentiment_escalation": handle_critical_sentiment,
    "fallback_unhandled": handle_fallback,

    # ---- Business intents ----
    "job_application_process": handle_job_application,
    "job_openings_inquiry": handle_job_openings,
    "internship_opportunities": handle_internships,
    "application_status_guidance": handle_application_status,
    "interview_process_details": handle_interview_process,
    "offer_letter_information": handle_offer_letter,
    "technical_support_contact": handle_support_contact,
    "business_hours_information": handle_business_hours,
    "office_location": handle_office_location,
}


def route_intent(
    intent: str,
    payload: Any,
    session: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Route a resolved intent to its corresponding handler.

    Args:
        intent: Final resolved intent name
        payload: Optional data produced by rule/ML layer
        session: Current session context

    Returns:
        Handler response dictionary
    """

    handler = INTENT_HANDLER_MAP.get(intent)

    if handler is None:
        # Absolute safety net: route unknown intents to fallback
        return handle_fallback(payload=payload, session=session)

    return handler(payload=payload, session=session)
