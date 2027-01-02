from utils.helpers import clean_text, get_color


def test_clean_text_keeps_two_punctuation_marks():
    assert clean_text("  Great!!!!!!  ") == "Great!!"
    assert clean_text("Really??") == "Really??"


def test_clean_text_removes_urls_and_collapses_space():
    assert clean_text("see https://example.com/a  now") == "see now"
    assert clean_text("visit www.example.com today") == "visit today"


def test_get_color_is_case_insensitive_with_fallback():
    assert get_color("positive") == "#28a745"
    assert get_color("UNKNOWN") == "#6c757d"
