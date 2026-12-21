import re

from app.prompts.answer import SYSTEM


class Assistant:
    def __init__(self, llm):
        self.llm = llm
        self.chunks: list[dict] = []

    def add(self, chunks: list[dict]) -> None:
        self.chunks.extend(chunks)

    def ask(self, question: str) -> dict:
        words = set(re.findall(r"\w{3,}", question.lower()))
        scored = [(sum(w in c["text"].lower() for w in words), c) for c in self.chunks]
        top = [c for n, c in sorted(scored, key=lambda x: -x[0]) if n][:4]
        if not top:
            return {"answer": "غير موجود في المستندات.", "sources": []}
        context = "\n\n".join(f"[{c['source']} | {c['section']}]\n{c['text']}" for c in top)
        answer = self.llm.complete(SYSTEM, f"{context}\n\nالسؤال: {question}")
        return {"answer": answer, "sources": [{"source": c["source"], "section": c["section"]} for c in top]}
