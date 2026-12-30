"""Tests for utils.history with Streamlit session state stubbed."""

import sys
import types

import pytest

_fake_streamlit = types.ModuleType("streamlit")
_fake_streamlit.session_state = {}
sys.modules.setdefault("streamlit", _fake_streamlit)

from utils import history  # noqa: E402


@pytest.fixture(autouse=True)
def clear_session_state():
    history.st.session_state.clear()
    yield
    history.st.session_state.clear()


def test_add_to_history_stores_entry_with_defaults():
    history.add_to_history("great movie", "positive", 0.91)
    entries = history.get_history()
    assert len(entries) == 1
    assert entries[0]["text"] == "great movie"
    assert entries[0]["label"] == "positive"
    assert entries[0]["score"] == 0.91
    assert entries[0]["source"] == "text"
    assert "time" in entries[0]


def test_add_to_history_keeps_newest_first_and_caps_at_50():
    for i in range(55):
        history.add_to_history(f"item {i}", "neutral", 0.5)
    entries = history.get_history()
    assert len(entries) == 50
    assert entries[0]["text"] == "item 54"
    assert entries[-1]["text"] == "item 5"


def test_clear_history_empties_entries():
    history.add_to_history("hello", "positive", 0.8, source="voice")
    history.clear_history()
    assert history.get_history() == []
