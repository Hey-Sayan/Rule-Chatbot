# core/normalizer.py

import re
from typing import Optional


_WHITESPACE_RE = re.compile(r"\s+")
_PUNCTUATION_RE = re.compile(r"[^\w\s]")
_EMOJI_RE = re.compile(
    "["
    "\U0001F600-\U0001F64F"  # emoticons
    "\U0001F300-\U0001F5FF"  # symbols & pictographs
    "\U0001F680-\U0001F6FF"  # transport & map symbols
    "\U0001F1E0-\U0001F1FF"  # flags
    "]+",
    flags=re.UNICODE,
)


def normalize_text(text: Optional[str]) -> str:
    """
    Normalize raw user input into a consistent, comparable form.

    Steps:
    1. Handle None safely
    2. Lowercase
    3. Remove emojis
    4. Remove punctuation (keep alphanumerics + spaces)
    5. Collapse whitespace
    6. Trim leading/trailing spaces

    This function intentionally does NOT:
    - Perform spell correction
    - Translate languages
    - Infer intent
    """

    if not text:
        return ""

    # 1. Lowercase for case-insensitive matching
    normalized = text.lower()

    # 2. Remove emojis (handled separately from punctuation)
    normalized = _EMOJI_RE.sub(" ", normalized)

    # 3. Remove punctuation (retain words and numbers)
    normalized = _PUNCTUATION_RE.sub(" ", normalized)

    # 4. Collapse multiple spaces into one
    normalized = _WHITESPACE_RE.sub(" ", normalized)

    # 5. Final trim
    return normalized.strip()
