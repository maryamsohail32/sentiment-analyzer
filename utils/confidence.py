"""Turn raw model confidence into a label users can act on."""


def confidence_band(score):
    """Return 'low', 'medium', or 'high' for a probability in [0, 1].

    Raises ValueError for scores outside that range instead of silently
    clamping them, so a broken model response is visible during testing.
    """
    if score is None or isinstance(score, bool) or not 0.0 <= float(score) <= 1.0:
        raise ValueError("confidence score must be between 0 and 1")
    score = float(score)
    if score >= 0.80:
        return "high"
    if score >= 0.55:
        return "medium"
    return "low"


def needs_review(score, threshold=0.55):
    """True when a prediction is too uncertain to show without a caveat."""
    return confidence_band(score) == "low" or float(score) < threshold
