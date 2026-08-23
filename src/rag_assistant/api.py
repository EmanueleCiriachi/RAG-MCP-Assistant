"""FastAPI backend: exposes the RAG pipeline as an HTTP endpoint.

Your Next.js front end (Phase 3) will POST to /ask. Run locally with:
    uv run uvicorn rag_assistant.api:app --reload
"""

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

from .pipeline import answer_question

app = FastAPI(title="RAG MCP Assistant", version="0.1.0")


class AskRequest(BaseModel):
    question: str
    top_k: int | None = None


class AskResponse(BaseModel):
    answer: str
    sources: list[str]


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest) -> AskResponse:
    result = answer_question(req.question, top_k=req.top_k)
    sources = sorted({c.get("source", "?") for c in result.contexts})
    return AskResponse(answer=result.answer, sources=sources)
