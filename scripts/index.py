"""CLI: ingest a folder of documents and index them into the vector store.

Usage:
    uv run rag-index ./data
    # or
    uv run python scripts/index.py ./data
"""

from __future__ import annotations

import sys

from rag_assistant.ingest import build_chunks
from rag_assistant.store import index_chunks


def main() -> None:
    folder = sys.argv[1] if len(sys.argv) > 1 else "data"
    print(f"Loading and chunking documents from: {folder}")
    chunks = build_chunks(folder)
    print(f"Built {len(chunks)} chunks. Indexing...")
    n = index_chunks(chunks)
    print(f"Indexed {n} chunks into the vector store. Done.")


if __name__ == "__main__":
    main()
