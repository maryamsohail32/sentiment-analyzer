from utils.input_validation import validate_text


def test_validate_text_trims_valid_text():
    assert validate_text("  I loved this  ") == (True, "I loved this")


def test_validate_text_rejects_empty_text():
    assert validate_text("   ")[0] is False


def test_validate_text_rejects_non_string():
    assert validate_text(None)[0] is False


def test_validate_text_rejects_text_over_limit():
    assert validate_text("abcdef", max_length=5)[0] is False
