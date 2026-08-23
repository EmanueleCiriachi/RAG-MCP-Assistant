"""Turn text into vectors.

v1 uses OpenAI embeddings for simplicity. Swapping to a local/HF model later is a
great 'I understand the tradeoffs' talking point (cost, privacy, latency).
"""

from __future__ import annotations

from .config import settings


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Return one embedding vector per input string.

    TODO(phase1): call the embeddings API with settings.embedding_model and
    return [item.embedding for item in response.data].

    NOTE: Chroma can embed for you automatically. Doing it explicitly at least
    once is worth it so you understand what's happening under the hood.
    """
    raise NotImplementedError("Phase 1: implement embed_texts.")
