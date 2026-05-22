import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

import streamlit as st

from src.matcher import ResumeMatcher
from src.config import JOB_DIR, INDEX_PATH, METADATA_PATH

st.set_page_config(page_title="Resume Screening Dashboard", layout="wide")
st.title("LLM-Powered Resume Screening & Candidate Matching")

if not INDEX_PATH.exists() or not METADATA_PATH.exists():
    st.error("Index not found. Run `python src/sample_data.py` and `python src/ingest.py` first.")
    st.stop()

matcher = ResumeMatcher()

default_jd = ""
sample_jd = JOB_DIR / "ml_engineer_jd.txt"
if sample_jd.exists():
    default_jd = sample_jd.read_text(encoding="utf-8")

job_description = st.text_area("Paste Job Description", value=default_jd, height=220)
top_k = st.slider("Number of candidates", 1, 10, 5)

if st.button("Rank Candidates", type="primary"):
    matches = matcher.match(job_description, top_k=top_k)

    for rank, match in enumerate(matches, start=1):
        with st.container(border=True):
            st.subheader(f"#{rank}: {match['candidate_id']}")
            st.metric("Semantic Match Score", match["score"])
            st.write(match["summary"])
            st.write("Matched skills:", ", ".join(match["matched_skills"]) or "None detected")
            with st.expander("View Resume Text"):
                st.write(match["resume_text"])
