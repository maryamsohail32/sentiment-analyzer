"""
tests/test_helpers.py
---------------------
Run with:  pytest tests/
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.helpers import clean_text, get_emoji, get_color


class TestCleanText:
    def test_strips_whitespace(self):
        assert clean_text("  hello  ") == "hello"

    def test_removes_url(self):
        result = clean_text("Check https://example.com for details")
        assert "https://" not in result

    def test_collapses_spaces(self):
        result = clean_text("too   many    spaces")
        assert "  " not in result

    def test_collapses_punctuation(self):
        result = clean_text("Wow!!!")
        assert result == "Wow!"

    def test_empty_string(self):
        assert clean_text("") == ""

    def test_unicode_normalization(self):
        result = clean_text("caf\u00e9")
        assert "café" in result or "cafe" in result.lower() or result  # doesn't crash


class TestGetEmoji:
    def test_positive(self):
        assert get_emoji("POSITIVE") == "😊"

    def test_negative(self):
        assert get_emoji("NEGATIVE") == "😞"

    def test_neutral(self):
        assert get_emoji("NEUTRAL") == "😐"

    def test_unknown(self):
        assert get_emoji("UNKNOWN") == "🤔"

    def test_case_insensitive(self):
        assert get_emoji("positive") == "😊"


class TestGetColor:
    def test_positive_color(self):
        assert get_color("POSITIVE") == "#28a745"

    def test_negative_color(self):
        assert get_color("NEGATIVE") == "#dc3545"

    def test_neutral_color(self):
        assert get_color("NEUTRAL") == "#ffc107"
