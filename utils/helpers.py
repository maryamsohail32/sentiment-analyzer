"""
utils/helpers.py
----------------
Text cleaning and UI helper functions.
"""

import re
import unicodedata


def clean_text(text: str) -> str:
    """
    Light pre-processing before sending to the model.
    - Strips leading/trailing whitespace
    - Collapses multiple spaces/newlines
    - Removes URLs
    - Removes excessive punctuation repetition (e.g. '!!!!!!' → '!!')
    - Normalises unicode
    """
    text = text.strip()
    text = unicodedata.normalize("NFKC", text)
    # remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", "", text)
    # collapse multiple spaces / newlines
    text = re.sub(r"\s+", " ", text)
    # collapse repeated punctuation
    text = re.sub(r"([!?.]){2,}", r"\1\1", text)
    return text.strip()


def get_emoji(label: str) -> str:
    mapping = {
        "POSITIVE": "😊",
        "NEGATIVE": "😞",
        "NEUTRAL":  "😐",
    }
    return mapping.get(label.upper(), "🤔")


def get_color(label: str) -> str:
    mapping = {
        "POSITIVE": "#28a745",
        "NEGATIVE": "#dc3545",
        "NEUTRAL":  "#ffc107",
    }
    return mapping.get(label.upper(), "#6c757d")
