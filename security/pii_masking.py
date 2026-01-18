# security/pii_masking.py

import re
from typing import Optional


# Basic PII patterns (intentionally conservative)
_EMAIL_REGEX = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b")
_PHONE_REGEX = re.compile(r"\b\d{10}\b")


def mask_pii(text: Optional[str]) -> Optional[str]:
    """
    Mask basic PII patterns in text.

    This function is designed for:
    - Logs
    - Traces
    - Debug output

    It is NOT a full PII detection system.
    """

    if not text:
        return text

    masked = _EMAIL_REGEX.sub("[EMAIL_REDACTED]", text)
    masked = _PHONE_REGEX.sub("[PHONE_REDACTED]", masked)

    return masked
