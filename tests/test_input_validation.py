from utils.input_validation import validate_text


def test_validate_text_trims_valid_text():
    assert validate_text("  I loved this  ") == (True, "I loved this")


def test_validate_text_rejects_empty_text():
    assert validate_text("   ")[0] is False


def test_validate_text_rejects_non_string():
    assert validate_text(None)[0] is False


def test_validate_text_rejects_text_over_limit():
    assert validate_text("abcdef", max_length=5)[0] is False


def test_validate_text_accepts_text_at_the_limit():
	assert validate_text("abcde", max_length=5) == (True, "abcde")


def test_validate_text_ignores_surrounding_whitespace_for_limit():
	assert validate_text("  abcde  ", max_length=5) == (True, "abcde")


def test_validate_text_reports_specific_reasons():
	assert validate_text(None) == (False, "Text must be a string.")
	assert validate_text("   ") == (False, "Text must not be empty.")
	assert validate_text("abcdef", max_length=5) == (
		False,
		"Text must be at most 5 characters.",
	)
