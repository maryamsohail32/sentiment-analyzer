"""Edge cases for clean_text and sentiment colours."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from utils.helpers import clean_text, get_sentiment_color


def test_clean_text_removes_www_links():
    assert clean_text("See www.example.com please") == "See please"


def test_clean_text_collapses_tabs_and_newlines():
    assert clean_text("good\t\n day") == "good day"


def test_clean_text_none_returns_empty():
    assert clean_text(None) == ""


def test_unknown_sentiment_uses_default_colour():
    assert get_sentiment_color("mixed") == "#6B7280"
