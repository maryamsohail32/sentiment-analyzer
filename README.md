# 🧠 AI Sentiment Analyzer

<div align="center">

**A real-time NLP web app that detects the emotional tone of any text — powered by DistilBERT and Streamlit.**

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-Streamlit-FF4B4B?style=for-the-badge)](https://msa-sentiment-analyzers.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![HuggingFace](https://img.shields.io/badge/HuggingFace-Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

[**Try it Live →**](https://msa-sentiment-analyzers.streamlit.app/)

</div>

---

## 📸 Overview

Paste any text — a tweet, product review, news headline, or message — and the AI instantly classifies it as **Positive**, **Negative**, or **Neutral**, along with a confidence score and full probability breakdown.

---

## ✨ Features

- **Real-time analysis** — results appear in under a second
- **Three-class output** — Positive 😊 / Negative 😞 / Neutral 😐 with confidence scores
- **Batch mode** — analyze multiple texts at once, get a summary breakdown
- **Session history** — sidebar tracks your last 10 analyses
- **Example presets** — one-click demo sentences to explore the model
- **CLI mode** — run from the terminal without opening a browser
- **Unit tested** — pytest test suite for all utility functions

---

## 🏗️ Project Structure

```
sentiment-analyzer/
│
├── app/
│   └── main.py              # Streamlit web UI
│
├── model/
│   └── analyzer.py          # HuggingFace DistilBERT wrapper
│
├── utils/
│   ├── helpers.py           # Text cleaning, emoji & color helpers
│   └── history.py           # Session history via st.session_state
│
├── tests/
│   └── test_helpers.py      # pytest unit tests
│
├── cli.py                   # CLI demo (no browser needed)
├── requirements.txt
└── README.md
```

---

## 🧠 How It Works

```
User Input
    │
    ▼
Text Cleaning       →   Remove URLs · collapse spaces · fix punctuation
    │
    ▼
DistilBERT Model    →   distilbert-base-uncased-finetuned-sst-2-english
    │                   66M parameters · fine-tuned on SST-2 · ~91% accuracy
    ▼
Confidence Check    →   score < 70%  →  classified as NEUTRAL
    │
    ▼
Result              →   Label + Confidence + Full Score Breakdown
```

**Model:** [`distilbert-base-uncased-finetuned-sst-2-english`](https://huggingface.co/distilbert-base-uncased-finetuned-sst-2-english)
- Fine-tuned on the Stanford Sentiment Treebank (SST-2 benchmark)
- Runs on CPU in ~0.2 seconds per sentence
- Downloads automatically on first run (~67 MB, cached after)

---

## 🚀 Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/sentiment-analyzer.git
cd sentiment-analyzer
```

### 2. Create a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Launch the app
```bash
streamlit run app/main.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

### 5. Or use the CLI
```bash
# Run built-in demo texts
python cli.py

# Analyze your own text
python cli.py "Pakistan just won the cricket World Cup!"
```

---

## 🧪 Running Tests

```bash
pytest tests/ -v
```

---

## 📊 Example Results

| Text | Label | Confidence |
|------|-------|------------|
| "I absolutely love this, it changed my life!" | 😊 POSITIVE | 99.8% |
| "Worst experience I've ever had." | 😞 NEGATIVE | 99.1% |
| "The meeting is scheduled for 3pm." | 😐 NEUTRAL | — |
| "Pakistan just won the match!" | 😊 POSITIVE | 97.4% |
| "The product is okay I guess." | 😐 NEUTRAL | — |
<img width="412" height="311" alt="sentiment-analyzer-appscreenshot" src="https://github.com/user-attachments/assets/00a4b5df-6e0b-4af3-bc93-1757f4bc694f" />



---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core language |
| HuggingFace Transformers | Pre-trained DistilBERT model |
| PyTorch | Deep learning backend |
| Streamlit | Interactive web UI |
| pytest | Unit testing |

---

## 🔮 Planned Improvements

- [ ] Urdu / multilingual text support
- [ ] Sentiment trend chart over a session
- [ ] Export batch results to CSV
- [ ] Fine-tune on a custom local dataset
- [ ] REST API with FastAPI

---

## 👩‍💻 About

Developed by **Maryam Sohail Ahmed**, Bachelor of Science in Artificial Intelligence (DUET).
This project demonstrates end-to-end skills in **NLP, deployment, and professional branding** — built as part of a portfolio to showcase readiness for AI internships and real-world applications.

If this project inspired you, please consider giving it a ⭐ — it helps a lot!

---

## 📄 License

This project is licensed under the MIT License.
Feel free to fork, adapt, and build upon it.

---

## 🔗 Connect

- [LinkedIn](https://www.linkedin.com/in/maryam-sohail-ahmed-685524341)
