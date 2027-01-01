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


def test_needs_review_honours_custom_threshold():
    assert needs_review(0.70, threshold=0.75) is True
    assert needs_review(0.75, threshold=0.75) is False


@pytest.mark.parametrize("score,threshold", [(True, 0.55), (0.40, True), (0.40, 1.5)])
def test_needs_review_rejects_booleans_and_bad_thresholds(score, threshold):
    with pytest.raises(ValueError):
        needs_review(score, threshold=threshold)
