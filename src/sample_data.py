from config import RESUME_DIR, JOB_DIR

SAMPLE_RESUMES = {
    "alex_data_scientist.txt": """
Alex Morgan
Data Scientist
Skills: Python, SQL, scikit-learn, XGBoost, feature engineering, model evaluation, FastAPI.
Experience: Built credit risk models, developed REST APIs for batch scoring, and created SHAP dashboards for model interpretability.
Projects: Loan default prediction, customer churn modeling, fraud detection.
""",
    "priya_nlp_engineer.txt": """
Priya Shah
NLP Engineer
Skills: Python, NLP, embeddings, Sentence Transformers, FAISS, LangChain, FastAPI, Streamlit.
Experience: Built semantic search systems, resume screening tools, and question-answering applications with retrieval augmented generation.
Projects: Candidate matching system, support ticket classifier, document search assistant.
""",
    "marcus_backend_engineer.txt": """
Marcus Lee
Backend Engineer
Skills: Python, FastAPI, Docker, PostgreSQL, AWS, CI/CD, API design.
Experience: Designed scalable microservices, automated deployments, and optimized database queries.
Projects: Payment API, internal developer platform, event processing service.
""",
    "sara_bi_analyst.txt": """
Sara Kim
BI Analyst
Skills: SQL, Tableau, Power BI, Snowflake, Excel, statistics.
Experience: Built executive dashboards, automated reporting pipelines, and analyzed sales performance.
Projects: Revenue dashboard, marketing attribution report, customer segmentation.
""",
}

SAMPLE_JD = """
Machine Learning Engineer
We are looking for a Python ML engineer with experience in NLP, embeddings, semantic search,
FastAPI, SQL, Docker, and cloud deployment. The candidate should be able to build model APIs,
evaluate models, and communicate insights to recruiters and business users.
"""

if __name__ == "__main__":
    RESUME_DIR.mkdir(parents=True, exist_ok=True)
    JOB_DIR.mkdir(parents=True, exist_ok=True)

    for filename, content in SAMPLE_RESUMES.items():
        (RESUME_DIR / filename).write_text(content.strip(), encoding="utf-8")

    (JOB_DIR / "ml_engineer_jd.txt").write_text(SAMPLE_JD.strip(), encoding="utf-8")

    print(f"Created sample resumes in {RESUME_DIR}")
    print(f"Created sample job description in {JOB_DIR}")
