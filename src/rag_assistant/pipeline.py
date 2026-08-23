"""End-to-end RAG pipeline: retrieve -> generate.

This is the single entry point the API, the MCP server, and the eval harness all
call, so they always exercise the same code path.
"""

from __future__ import annotations

from dataclasses import dataclass

from .generate import generate_answer
from .retrieve import retrieve


@dataclass
class RagResult:
    answer: str
    contexts: list[dict]


def answer_question(question: str, top_k: int | None = None) -> RagResult:
    """Retrieve context for `question`, generate a grounded answer, return both."""
    contexts = retrieve(question, top_k=top_k)
    answer = generate_answer(question, contexts)
    return RagResult(answer=answer, contexts=contexts)
