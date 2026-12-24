# DebatePulse AI

A debate-analysis MVP built with **React, FastAPI, and Python NLP techniques**. It accepts a debate statement or short argument and returns an exploratory analysis of sentiment, stance cues, argument signals, and frequent terms.

The starter version uses transparent lexical heuristics rather than a trained or fine-tuned language model. This keeps the project easy to run and makes the limitations visible. It is a foundation for adding a validated NLP model and a labelled debate dataset.

## Features

- Paste a debate statement for analysis
- Sentiment classification using a small transparent lexicon
- Stance cue detection (support / oppose / mixed or unclear)
- Argument signal and evidence cue counts
- Extract frequent terms for quick review
- React dashboard and FastAPI endpoint
- Optional MongoDB history storage

## Tech stack

- Frontend: React + Vite
- Backend: Python + FastAPI
- NLP baseline: text preprocessing, lexical sentiment, stance and argument-cue analysis
- Database: MongoDB + PyMongo (optional)

## Project structure

```text
DebatePulse_AI/
├── client/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── .env.example
│   └── package.json
├── server/
│   ├── app/
│   │   ├── main.py
│   │   ├── analyzer.py
│   │   └── database.py
│   ├── requirements.txt
│   └── .env.example
├── .gitignore
└── README.md
```

## Run locally

### Requirements

- Python 3.10+
- Node.js 18+
- npm
- Optional: MongoDB or MongoDB Atlas

### 1. Start the backend

```bash
cd server
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\\Scripts\\Activate.ps1
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env`. MongoDB is optional.

```env
MONGODB_URI=
```

Run:

```bash
uvicorn app.main:app --reload
```

API: `http://localhost:8000`  
API documentation: `http://localhost:8000/docs`

### 2. Start the frontend

Open a second terminal:

```bash
cd client
npm install
```

Copy `.env.example` to `.env`:

```env
VITE_API_URL=http://localhost:8000
```

Start:

```bash
npm run dev
```

Open `http://localhost:5173`.

## API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | API status |
| POST | `/analyze` | Analyze a debate statement |
| GET | `/history` | Recent analyses (MongoDB required) |

Example request:

```json
{
  "text": "Public transport should receive more investment because it reduces congestion and improves access to jobs."
}
```

## How the baseline works

1. Normalizes text and tokenizes words.
2. Checks a small sentiment lexicon.
3. Detects explicit support/opposition phrases.
4. Counts argument and evidence cue phrases.
5. Extracts frequent non-stopwords.

This is an educational heuristic baseline. It does not reliably understand sarcasm, context, complex claims, factual correctness, or the speaker's true intent. Do not treat the labels as objective judgments.

## Research and evaluation

For a research-grade version:
- Use a properly licensed and documented debate dataset.
- Define annotation guidelines for stance, sentiment, claim, evidence, and rebuttal.
- Have multiple annotators label a representative sample.
- Report inter-annotator agreement.
- Compare baseline results against validated models using held-out data.
- Report precision, recall, F1, confusion matrices, and known limitations.
- Avoid claims of accuracy until measured on an independent test set.

## Future improvements

- Transformer-based sentiment and stance models
- Claim and evidence extraction
- Rebuttal and fallacy cue analysis with human review
- Speaker-level and debate-round summaries
- Dataset annotation and evaluation dashboard
- Exportable analysis reports
