# LLM-Powered Resume Screening & Candidate Matching System

AI-driven resume screening project using NLP embeddings, semantic search, RAG-style candidate querying, FastAPI, FAISS, and Streamlit.

## Features

- Upload and parse resume text files
- Build candidate embeddings with Sentence Transformers
- Store vectors in FAISS
- Match candidates against job descriptions
- Generate recruiter-friendly candidate summaries
- Ask questions over indexed resumes using a lightweight RAG flow
- FastAPI backend
- Streamlit recruiter dashboard

## Project Structure

```text
llm-resume-screening-candidate-matching/
├── app/
│   ├── main.py
│   └── schemas.py
├── dashboard/
│   └── streamlit_app.py
├── data/
│   ├── resumes/
│   └── job_descriptions/
├── models/
│   └── .gitkeep
├── src/
│   ├── config.py
│   ├── ingest.py
│   ├── matcher.py
│   ├── rag.py
│   └── sample_data.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python src/sample_data.py
python src/ingest.py

uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

Run dashboard:

```bash
streamlit run dashboard/streamlit_app.py
```

Run with Docker:

```bash
docker compose up --build
```

## Example API Request

```bash
curl -X POST "http://127.0.0.1:8000/match" \
  -H "Content-Type: application/json" \
  -d '{
    "job_description": "Looking for a Python ML engineer with FastAPI, NLP, embeddings, SQL, and cloud deployment experience.",
    "top_k": 3
  }'
```

## Notes

This repo includes generated sample resumes. Replace them with your own anonymized resumes before using with real data.
