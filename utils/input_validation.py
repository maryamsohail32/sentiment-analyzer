"""Validation helpers for user-supplied sentiment text."""

MAX_TEXT_LENGTH = 5000


def validate_text(text, max_length=MAX_TEXT_LENGTH):
    """Return (is_valid, cleaned_text_or_error_message).

    Rejects non-strings, empty or whitespace-only text, and text longer
    than max_length after trimming surrounding whitespace.
    """
    if not isinstance(text, str):
        return False, "Text must be a string."
    cleaned = text.strip()
    if not cleaned:
        return False, "Text must not be empty."
    if len(cleaned) > max_length:
        return False, f"Text must be at most {max_length} characters."
    return True, cleaned
