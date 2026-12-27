import pytest

from utils.confidence import confidence_band, needs_review


@pytest.mark.parametrize(
    "score,expected",
    [(0.0, "low"), (0.54, "low"), (0.55, "medium"), (0.79, "medium"), (0.80, "high"), (1.0, "high")],
)
def test_confidence_band_boundaries(score, expected):
    assert confidence_band(score) == expected


@pytest.mark.parametrize("score", [-0.1, 1.1, None])
def test_confidence_band_rejects_invalid_scores(score):
    with pytest.raises(ValueError):
        confidence_band(score)


def test_needs_review_flags_uncertain_predictions():
    assert needs_review(0.40) is True
    assert needs_review(0.90) is False
