import sys
from pathlib import Path

import faiss
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

# Allows both `python src/ingest.py` and imports from FastAPI.
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))

from config import RESUME_DIR, MODEL_DIR, INDEX_PATH, METADATA_PATH, EMBEDDING_MODEL_NAME

def load_resumes() -> pd.DataFrame:
    rows = []
    for path in sorted(RESUME_DIR.glob("*.txt")):
        text = path.read_text(encoding="utf-8", errors="ignore").strip()
        if text:
            rows.append({
                "candidate_id": path.stem,
                "filename": path.name,
                "text": text,
            })
    if not rows:
        raise FileNotFoundError(f"No .txt resumes found in {RESUME_DIR}")
    return pd.DataFrame(rows)

def build_index():
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    df = load_resumes()
    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    embeddings = model.encode(df["text"].tolist(), normalize_embeddings=True)
    embeddings = np.asarray(embeddings, dtype="float32")

    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)

    faiss.write_index(index, str(INDEX_PATH))
    df.to_csv(METADATA_PATH, index=False)

    print(f"Indexed {len(df)} resumes")
    print(f"Saved FAISS index to {INDEX_PATH}")
    print(f"Saved metadata to {METADATA_PATH}")

if __name__ == "__main__":
    build_index()
