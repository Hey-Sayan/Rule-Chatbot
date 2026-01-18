# utils/constants.py

"""
Global constants used across the chatbot system.
These values should remain stable across deployments.
"""

# ------------------------
# Intent names (system)
# ------------------------

INTENT_GREETINGS = "greetings"
INTENT_GOODBYES = "goodbyes"
INTENT_GRATITUDE = "gratitude"
INTENT_PROFANITY = "profanity"
INTENT_CRITICAL_SENTIMENT = "critical_sentiment_escalation"
INTENT_FALLBACK = "fallback_unhandled"

# ------------------------
# Intent names (business)
# ------------------------

INTENT_JOB_APPLICATION = "job_application_process"
INTENT_JOB_OPENINGS = "job_openings_inquiry"
INTENT_INTERNSHIPS = "internship_opportunities"
INTENT_APPLICATION_STATUS = "application_status_guidance"
INTENT_INTERVIEW_PROCESS = "interview_process_details"
INTENT_OFFER_LETTER = "offer_letter_information"
INTENT_SUPPORT_CONTACT = "technical_support_contact"
INTENT_BUSINESS_HOURS = "business_hours_information"
INTENT_OFFICE_LOCATION = "office_location"

# ------------------------
# Response types
# ------------------------

RESPONSE_TYPE_MESSAGE = "message"
RESPONSE_TYPE_HANDOFF = "handoff"

# ------------------------
# Channels (for validation)
# ------------------------

SUPPORTED_CHANNELS = {
    "web",
    "mobile",
    "whatsapp",
    "api",
}
# utils/constants.py

SESSION_TERMINATION_KEYWORDS = {
    "stop",
    "end",
    "quit",
    "exit",
    "close",
    "bye bye",
}
