"""Validation helpers for user-supplied sentiment text."""

MAX_TEXT_LENGTH = 5000


def validate_text(text, max_length=MAX_TEXT_LENGTH):
    cleaned = text.strip() if isinstance(text, str) else ""
    return (
        (False, "Text must be a string.") if not isinstance(text, str)
        else (False, "Text must not be empty.") if not cleaned
        else (False, f"Text must be at most {max_length} characters.") if len(cleaned) > max_length
        else (True, cleaned)
    )
