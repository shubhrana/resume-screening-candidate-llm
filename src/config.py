from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
RESUME_DIR = DATA_DIR / "resumes"
JOB_DIR = DATA_DIR / "job_descriptions"
MODEL_DIR = BASE_DIR / "models"

INDEX_PATH = MODEL_DIR / "resume_index.faiss"
METADATA_PATH = MODEL_DIR / "resume_metadata.csv"

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
