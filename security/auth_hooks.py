# security/auth_hooks.py

from typing import Dict, Any


def is_authenticated(session: Dict[str, Any]) -> bool:
    """
    Check whether the current session is authenticated.

    This is a hook function.
    Real authentication (OTP, SSO, tokens) should be
    integrated here in future iterations.
    """

    return bool(session.get("is_authenticated", False))


def requires_auth(intent: str) -> bool:
    """
    Determine whether a given intent requires authentication.

    Only sensitive or account-level intents should return True.
    """

    AUTH_REQUIRED_INTENTS = {
        "account_delete",
        "close_account",
        "data_removal",
        "application_status_guidance",
    }

    return intent in AUTH_REQUIRED_INTENTS
