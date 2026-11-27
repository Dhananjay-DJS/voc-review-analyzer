# Voice of Customer (VoC) Review Insights Analyzer

A lightweight, object-oriented Python analytics engine and REST API that processes customer feedback, classifies sentiment using a hybrid rating-and-lexicon approach, and extracts recurring product pain points and strengths.

## Tech Stack
* **Language:** Python 3
* **API Framework:** FastAPI, Uvicorn, Pydantic
* **Core Concepts:** Object-Oriented Programming (OOP), Data Structures (`Counter`, Sets, Dictionaries), CSV/JSON Data Processing, RESTful API Design

## Project Structure
```text
voc-review-analyzer/
├── data/
│   └── sample_reviews.csv   # Sample customer feedback dataset
├── src/
│   ├── __init__.py
│   ├── analyzer.py          # Core ReviewAnalyzer OOP class & NLP tokenization logic
│   └── api.py               # FastAPI endpoints for real-time review analysis
├── main.py                  # CLI entry point for batch CSV reporting
├── requirements.txt         # Project dependencies
└── .gitignore
```

## Key Features
* **Hybrid Sentiment Classification:** Combines numeric star ratings with $O(1)$ set-based lexicon matching to catch nuanced feedback (e.g., high-star reviews that still mention pricing or UX friction).
* **Automated Keyword Extraction:** Strips punctuation and stopwords using regex tokenization to surface top customer complaints and product strengths.
* **Dual Interface (CLI + REST API):** Run batch reports directly from the command line or serve live JSON insights over HTTP via FastAPI.

## Setup & Usage

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/Dhananjay-DJS/voc-review-analyzer.git
cd voc-review-analyzer
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run CLI Report
```bash
python main.py
```

### 3. Start the REST API
```bash
uvicorn src.api:app --reload
```
Visit `[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)` to test endpoints interactively:
* `GET /health` — Service health check
* `GET /sample-report` — Returns aggregated VoC metrics from `data/sample_reviews.csv`
* `POST /analyze` — Accepts a JSON array of customer reviews and returns live sentiment and keyword insights