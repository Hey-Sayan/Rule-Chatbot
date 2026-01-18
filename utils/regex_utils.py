# utils/regex_utils.py

import re
from typing import List


def match_any_pattern(
    text: str,
    patterns: List[re.Pattern],
) -> bool:
    """
    Check if any compiled regex pattern matches the text.

    Args:
        text: Normalized user input
        patterns: List of precompiled regex patterns

    Returns:
        True if any pattern matches, else False
    """
    for pattern in patterns:
        if pattern.search(text):
            return True
    return False


def contains_any_keyword(
    text: str,
    keywords: List[str],
) -> bool:
    """
    Check if any keyword exists as a substring in the text.

    Args:
        text: Normalized user input
        keywords: List of lowercase keywords

    Returns:
        True if any keyword is found, else False
    """
    for keyword in keywords:
        if keyword and keyword in text:
            return True
    return False

