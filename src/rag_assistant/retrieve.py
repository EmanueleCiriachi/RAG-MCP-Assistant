"""Retrieval step: given a question, fetch the most relevant chunks.

Thin wrapper over the store for now, but this is the seam where you'll later add
re-ranking, query rewriting, hybrid (keyword + vector) search, etc. — each an
improvement you can *measure* with the eval harness.
"""

from __future__ import annotations

from . import store
from .config import settings


def retrieve(question: str, top_k: int | None = None) -> list[dict]:
    """Return relevant chunks as [{"text", "source", "score"}, ...]."""
    return store.query(question, top_k=top_k or settings.top_k)
