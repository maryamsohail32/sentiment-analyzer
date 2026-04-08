#!/usr/bin/env python3
"""
cli.py
------
Quick CLI demo — no Streamlit needed.

Usage:
    python cli.py
    python cli.py "I love this project!"
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from model.analyzer import SentimentAnalyzer
from utils.helpers import clean_text, get_emoji

DEMO_TEXTS = [
    "I absolutely love using this app, it's amazing!",
    "This is the worst product I have ever bought.",
    "The package arrived. It was a box.",
    "Pakistan just won the World Cup — unbelievable scenes!",
    "I'm not sure how I feel about this change.",
]


def analyze_and_print(analyzer: SentimentAnalyzer, text: str) -> None:
    cleaned = clean_text(text)
    result = analyzer.predict(cleaned)
    emoji = get_emoji(result["label"])
    bar = "█" * int(result["score"] * 20) + "░" * (20 - int(result["score"] * 20))
    print(f"\n  Text    : {text[:80]}")
    print(f"  Result  : {emoji}  {result['label']}  [{bar}]  {result['score']:.1%}")
    for lbl, sc in result["all_scores"].items():
        mini = "▓" * int(sc * 10) + "░" * (10 - int(sc * 10))
        print(f"           {lbl:<10} {mini} {sc:.0%}")


def main():
    print("\n" + "="*55)
    print("  🧠  AI Sentiment Analyzer — CLI Demo")
    print("="*55)
    print("\n  Loading model (first run downloads ~67 MB)...")

    analyzer = SentimentAnalyzer()
    print("  Model loaded!\n")

    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
        analyze_and_print(analyzer, text)
    else:
        print("  Running on demo texts...\n")
        for text in DEMO_TEXTS:
            analyze_and_print(analyzer, text)

    print("\n" + "="*55 + "\n")


if __name__ == "__main__":
    main()
