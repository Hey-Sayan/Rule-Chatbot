# utils/text_utils.py

from typing import Optional


def safe_lower(text: Optional[str]) -> str:
    """
    Safely lowercase a string.
    Returns an empty string if input is None.
    """
    return text.lower() if text else ""


def normalize_whitespace(text: str) -> str:
    """
    Normalize excessive whitespace inside a string.
    """
    return " ".join(text.split()) if text else ""


def is_empty_or_whitespace(text: Optional[str]) -> bool:
    """
    Check whether the input is empty or contains only whitespace.
    """
    return not text or not text.strip()
