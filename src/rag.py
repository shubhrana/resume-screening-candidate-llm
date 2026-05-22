from matcher import ResumeMatcher

class ResumeRAG:
    def __init__(self):
        self.matcher = ResumeMatcher()

    def answer(self, question: str, top_k: int = 3):
        results = self.matcher.match(question, top_k=top_k)
        context = "\n\n".join(
            f"Candidate: {r['candidate_id']}\nResume: {r['resume_text']}"
            for r in results
        )

        # Lightweight extractive answer. You can replace this with an LLM call later.
        answer = (
            "Based on the indexed resumes, the most relevant candidates are: "
            + ", ".join(r["candidate_id"] for r in results)
            + ". "
            "Their profiles were selected using semantic similarity between the question and resume content."
        )

        return {
            "question": question,
            "answer": answer,
            "context": context,
            "sources": [
                {
                    "candidate_id": r["candidate_id"],
                    "filename": r["filename"],
                    "score": r["score"],
                    "summary": r["summary"],
                }
                for r in results
            ],
        }
