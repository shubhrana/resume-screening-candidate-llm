import sys
from pathlib import Path
from fastapi import FastAPI, HTTPException, UploadFile, File

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))

from app.schemas import MatchRequest, MatchResponse, QueryRequest
from src.config import RESUME_DIR
from src.ingest import build_index
from src.matcher import ResumeMatcher
from src.rag import ResumeRAG

app = FastAPI(
    title="LLM-Powered Resume Screening & Candidate Matching API",
    description="Semantic candidate ranking and resume querying API.",
    version="1.0.0",
)

matcher = None
rag = None

@app.on_event("startup")
def load_services():
    global matcher, rag
    try:
        matcher = ResumeMatcher()
        rag = ResumeRAG()
    except FileNotFoundError:
        matcher = None
        rag = None

@app.get("/")
def root():
    return {"message": "Resume screening API is running."}

@app.get("/health")
def health():
    return {"status": "ok", "index_loaded": matcher is not None}

@app.post("/reindex")
def reindex():
    global matcher, rag
    build_index()
    matcher = ResumeMatcher()
    rag = ResumeRAG()
    return {"message": "Resume index rebuilt successfully."}

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    if not file.filename.endswith(".txt"):
        raise HTTPException(status_code=400, detail="Only .txt resumes are supported in this demo.")

    RESUME_DIR.mkdir(parents=True, exist_ok=True)
    destination = RESUME_DIR / file.filename
    content = await file.read()
    destination.write_bytes(content)

    return {
        "message": "Resume uploaded. Call /reindex before matching.",
        "filename": file.filename,
    }

@app.post("/match", response_model=MatchResponse)
def match_candidates(request: MatchRequest):
    if matcher is None:
        raise HTTPException(status_code=503, detail="Index not loaded. Run sample_data.py and ingest.py first.")

    matches = matcher.match(request.job_description, top_k=request.top_k)
    return MatchResponse(matches=matches)

@app.post("/query")
def query_resumes(request: QueryRequest):
    if rag is None:
        raise HTTPException(status_code=503, detail="Index not loaded. Run sample_data.py and ingest.py first.")

    return rag.answer(request.question, top_k=request.top_k)
