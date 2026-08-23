"""Vector store wrapper (Chroma).

Chroma is the gentlest start: persistent, local, no server to run. Once this
works you can talk credibly about why/when you'd move to pgvector, Qdrant, etc.
"""

from __future__ import annotations

import chromadb

from .config import settings
from .ingest import Chunk


def get_collection() -> "chromadb.Collection":
    """Return (creating if needed) the persistent Chroma collection."""
    client = chromadb.PersistentClient(path=settings.chroma_dir)
    return client.get_or_create_collection(name=settings.collection_name)


def index_chunks(chunks: list[Chunk]) -> int:
    """Add chunks to the collection. Returns the number indexed.

    TODO(phase1): give each chunk a stable id (e.g. f"{source}:{i}"), then call
    collection.add(ids=..., documents=[c.text ...], metadatas=[{"source": c.source} ...]).

    Letting Chroma compute embeddings is fine for v1. To use YOUR embeddings
    (embed.py), pass embeddings=... instead — do that once to prove you can.
    """
    raise NotImplementedError("Phase 1: implement index_chunks.")


def query(text: str, top_k: int | None = None) -> list[dict]:
    """Return the top_k most similar chunks to `text`.

    TODO(phase1): call collection.query(query_texts=[text], n_results=k) and
    reshape into a list of {"text", "source", "score"} dicts.
    """
    raise NotImplementedError("Phase 1: implement query.")
