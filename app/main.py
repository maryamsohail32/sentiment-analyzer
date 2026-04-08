import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from model.analyzer import SentimentAnalyzer
from utils.helpers import clean_text, get_emoji, get_color
from utils.history import add_to_history, get_history, clear_history

st.set_page_config(
    page_title="AI Sentiment Analyzer",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .result-box {
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        text-align: center;
    }
    .positive { background: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
    .negative { background: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
    .neutral  { background: #fff3cd; color: #856404; border: 1px solid #ffeeba; }
    .big-emoji { font-size: 3rem; }
    .label    { font-size: 1.6rem; font-weight: 700; margin: 0.3rem 0; }
    .score    { font-size: 0.95rem; opacity: 0.75; }
    .history-item { padding: 0.6rem 0; border-bottom: 1px solid #eee; font-size: 0.9rem; }
</style>
""", unsafe_allow_html=True)


@st.cache_resource(show_spinner="Loading AI model...")
def load_model():
    return SentimentAnalyzer()


def main():
    analyzer = load_model()

    # ── Sidebar ──────────────────────────────────────────────
    with st.sidebar:
        st.title("🧠 Sentiment Analyzer")
        st.caption("BSAI First Project · Powered by HuggingFace Transformers")
        st.divider()
        st.subheader("📋 History")
        history = get_history()
        if history:
            if st.button("🗑️ Clear History"):
                clear_history()
                st.rerun()
            for item in reversed(history[-10:]):
                emoji = get_emoji(item["label"])
                st.markdown(
                    f"<div class='history-item'>{emoji} <b>{item['label']}</b><br>"
                    f"<span style='color:#888'>{item['text'][:60]}{'...' if len(item['text'])>60 else ''}</span></div>",
                    unsafe_allow_html=True,
                )
        else:
            st.info("No history yet. Analyze some text!")
        st.divider()
        st.markdown("**Model:** `distilbert-base-uncased-finetuned-sst-2-english`")
        st.markdown("**Made by:** BSAI Student")

    # ── Main area ────────────────────────────────────────────
    st.title("AI Sentiment Analyzer 🧠")
    st.markdown(
        "Paste **any text** — a tweet, review, headline, or message — "
        "and the AI will detect its emotional tone instantly."
    )

    tab_single, tab_batch = st.tabs(["Single Text", "Batch Analysis"])

    # ── Tab 1: Single ────────────────────────────────────────
    with tab_single:
        examples = [
            "Select an example...",
            "I absolutely love this product! It changed my life.",
            "This is the worst experience I've ever had.",
            "The weather today is okay, nothing special.",
            "Pakistan won the match! What an incredible team!",
            "The food was cold and the service was terrible.",
        ]
        chosen = st.selectbox("Try an example:", examples)

        default_text = "" if chosen == examples[0] else chosen
        user_text = st.text_area(
            "Or type your own text:",
            value=default_text,
            height=140,
            placeholder="Type or paste text here...",
            max_chars=2000,
        )

        col1, col2 = st.columns([1, 3])
        with col1:
            analyze_btn = st.button("Analyze ✨", use_container_width=True, type="primary")
        with col2:
            char_count = len(user_text)
            st.caption(f"{char_count}/2000 characters")

        if analyze_btn:
            if not user_text.strip():
                st.warning("Please enter some text first.")
            else:
                with st.spinner("Thinking..."):
                    cleaned = clean_text(user_text)
                    result = analyzer.predict(cleaned)

                label = result["label"]
                score = result["score"]
                emoji = get_emoji(label)
                css_class = label.lower()
                color = get_color(label)

                st.markdown(
                    f"<div class='result-box {css_class}'>"
                    f"<div class='big-emoji'>{emoji}</div>"
                    f"<div class='label'>{label}</div>"
                    f"<div class='score'>Confidence: {score:.1%}</div>"
                    f"</div>",
                    unsafe_allow_html=True,
                )

                st.subheader("Confidence Breakdown")
                all_scores = result.get("all_scores", {})
                for lbl, sc in all_scores.items():
                    st.markdown(f"**{get_emoji(lbl)} {lbl}**")
                    st.progress(sc, text=f"{sc:.1%}")

                add_to_history(user_text, label, score)

                with st.expander("🔍 What the model saw"):
                    st.markdown(f"**Cleaned input:** `{cleaned[:300]}`")
                    st.markdown(f"**Raw scores:** `{all_scores}`")

    # ── Tab 2: Batch ─────────────────────────────────────────
    with tab_batch:
        st.markdown("Analyze multiple texts at once — one per line.")
        batch_input = st.text_area(
            "Enter texts (one per line):",
            height=200,
            placeholder="This movie was amazing!\nI hated every moment.\nThe package arrived on time.",
        )
        if st.button("Analyze All 🚀", type="primary"):
            lines = [l.strip() for l in batch_input.strip().split("\n") if l.strip()]
            if not lines:
                st.warning("Please enter at least one line.")
            else:
                with st.spinner(f"Analyzing {len(lines)} texts..."):
                    results = [analyzer.predict(clean_text(l)) for l in lines]

                pos = sum(1 for r in results if r["label"] == "POSITIVE")
                neg = sum(1 for r in results if r["label"] == "NEGATIVE")
                neu = sum(1 for r in results if r["label"] == "NEUTRAL")

                m1, m2, m3 = st.columns(3)
                m1.metric("😊 Positive", pos)
                m2.metric("😐 Neutral", neu)
                m3.metric("😞 Negative", neg)

                st.divider()
                for text, res in zip(lines, results):
                    emoji = get_emoji(res["label"])
                    color = get_color(res["label"])
                    st.markdown(
                        f"**{emoji} {res['label']}** ({res['score']:.0%}) — {text[:100]}"
                    )


if __name__ == "__main__":
    main()
