import re
from pathlib import Path
import sys

import faiss
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))

from config import INDEX_PATH, METADATA_PATH, EMBEDDING_MODEL_NAME

_SKILL_KEYWORDS = [
    "python", "sql", "xgboost", "scikit-learn", "fastapi", "docker", "snowflake",
    "nlp", "embeddings", "sentence transformers", "faiss", "langchain", "streamlit",
    "aws", "postgresql", "power bi", "tableau", "shap", "machine learning"
]

class ResumeMatcher:
    def __init__(self):
        if not INDEX_PATH.exists() or not METADATA_PATH.exists():
            raise FileNotFoundError("Index not found. Run `python src/ingest.py` first.")

        self.index = faiss.read_index(str(INDEX_PATH))
        self.metadata = pd.read_csv(METADATA_PATH)
        self.model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    def match(self, job_description: str, top_k: int = 5):
        query_vector = self.model.encode([job_description], normalize_embeddings=True)
        query_vector = np.asarray(query_vector, dtype="float32")

        scores, indices = self.index.search(query_vector, top_k)
        results = []

        for score, idx in zip(scores[0], indices[0]):
            if idx < 0:
                continue
            row = self.metadata.iloc[int(idx)].to_dict()
            matched_skills = extract_skills(row["text"], job_description)
            results.append({
                "candidate_id": row["candidate_id"],
                "filename": row["filename"],
                "score": round(float(score), 4),
                "matched_skills": matched_skills,
                "summary": summarize_candidate(row["text"], matched_skills, float(score)),
                "resume_text": row["text"],
            })

        return results

def extract_skills(resume_text: str, job_description: str):
    combined = f"{resume_text}\n{job_description}".lower()
    return sorted({skill for skill in _SKILL_KEYWORDS if re.search(r"\b" + re.escape(skill) + r"\b", combined)})

def summarize_candidate(resume_text: str, matched_skills, score: float) -> str:
    first_line = resume_text.strip().splitlines()[0] if resume_text.strip() else "Candidate"
    skills = ", ".join(matched_skills[:8]) if matched_skills else "relevant experience"
    strength = "strong" if score >= 0.55 else "moderate" if score >= 0.35 else "limited"

    return (
        f"{first_line} appears to be a {strength} match. "
        f"Relevant signals include {skills}. "
        "Review recent project details and confirm availability, compensation expectations, and role fit."
    )
