"""Vector store wrapper (Chroma).

Chroma is the gentlest start: persistent, local, no server to run. Once this
works you can talk credibly about why/when you'd move to pgvector, Qdrant, etc.
"""

from __future__ import annotations

import chromadb

from .config import settings
from .ingest import Chunk


def get_collection() -> chromadb.Collection:
    """Return (creating if needed) the persistent Chroma collection."""
    client = chromadb.PersistentClient(path=settings.chroma_dir)
    return client.get_or_create_collection(name=settings.collection_name)


def index_chunks(chunks: list[Chunk]) -> int:
    collection = get_collection()
    ids = [f"{c.source}:{i}" for i, c in enumerate(chunks)]
    collection.add(
        ids=ids,
        documents=[c.text for c in chunks],
        metadatas=[{"source": c.source} for c in chunks],
    )
    return len(chunks)


def query(text: str, top_k: int | None = None) -> list[dict]:
    k = top_k or settings.top_k
    collection = get_collection()
    result = collection.query(query_texts=[text], n_results=k)

    return [
        {"text": doc, "source": meta["source"], "score": dist}
        for doc, meta, dist in zip(
            result["documents"][0], result["metadatas"][0], result["distances"][0], strict=True
        )
    ]
