"""
utils/history.py
----------------
Lightweight in-session history using Streamlit session_state.
History is lost when the browser tab is closed (no DB needed for a first project).
"""

import streamlit as st


HISTORY_KEY = "sentiment_history"


def _ensure_history():
    if HISTORY_KEY not in st.session_state:
        st.session_state[HISTORY_KEY] = []


def add_to_history(text: str, label: str, score: float) -> None:
    _ensure_history()
    st.session_state[HISTORY_KEY].append(
        {"text": text, "label": label, "score": score}
    )


def get_history() -> list:
    _ensure_history()
    return st.session_state[HISTORY_KEY]


def clear_history() -> None:
    st.session_state[HISTORY_KEY] = []
