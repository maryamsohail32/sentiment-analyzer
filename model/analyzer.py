"""
model/analyzer.py
-----------------
Wraps a HuggingFace pipeline for three-class sentiment analysis.

The base model (distilbert-base-uncased-finetuned-sst-2-english) natively
outputs POSITIVE / NEGATIVE. We add a simple rule-based NEUTRAL bucket:
if the winning confidence is below NEUTRAL_THRESHOLD, we call it NEUTRAL.
"""

from transformers import pipeline


NEUTRAL_THRESHOLD = 0.70   # below this confidence → NEUTRAL
MODEL_NAME = "distilbert-base-uncased-finetuned-sst-2-english"


class SentimentAnalyzer:
    """Loads the model once and exposes a predict() method."""

    def __init__(self, model_name: str = MODEL_NAME):
        self.pipe = pipeline(
            task="text-classification",
            model=model_name,
            top_k=None,          # return all class scores
            truncation=True,
            max_length=512,
        )

    def predict(self, text: str) -> dict:
        """
        Parameters
        ----------
        text : str
            Pre-cleaned input text (max ~400 words works best).

        Returns
        -------
        dict with keys:
            label      : str   – "POSITIVE" | "NEGATIVE" | "NEUTRAL"
            score      : float – confidence of the winning label
            all_scores : dict  – {label: score} for every label
        """
        if not text or not text.strip():
            return {"label": "NEUTRAL", "score": 1.0, "all_scores": {"NEUTRAL": 1.0}}

        raw = self.pipe(text)[0]           # list of {"label": ..., "score": ...}
        scores = {item["label"]: item["score"] for item in raw}

        best_label = max(scores, key=scores.get)
        best_score = scores[best_label]

        # promote to NEUTRAL if model isn't confident enough
        if best_score < NEUTRAL_THRESHOLD:
            final_label = "NEUTRAL"
        else:
            final_label = best_label

        all_scores = dict(scores)
        all_scores["NEUTRAL"] = 1.0 - best_score if final_label != "NEUTRAL" else best_score

        return {
            "label": final_label,
            "score": best_score if final_label != "NEUTRAL" else (1.0 - best_score + best_score) / 2,
            "all_scores": {
                "POSITIVE": scores.get("POSITIVE", 0.0),
                "NEGATIVE": scores.get("NEGATIVE", 0.0),
                "NEUTRAL":  1.0 - best_score,
            },
        }
