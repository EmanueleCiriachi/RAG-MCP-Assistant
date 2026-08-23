"""Load source documents and split them into chunks ready for embedding.

PHASE 1 work lives here. Start simple: get .md and .txt working before .pdf.

Learning goals:
  - file I/O and pathlib
  - a basic, understandable chunking strategy (don't over-engineer v1)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from .config import settings


@dataclass
class Chunk:
    """A single retrievable unit of text plus where it came from."""

    text: str
    source: str
    metadata: dict = field(default_factory=dict)


def load_documents(folder: str | Path) -> list[tuple[str, str]]:
    """Return (source_name, full_text) for every supported file in `folder`.

    TODO(phase1): .md and .txt work below. Add .pdf later using pypdf.
    """
    folder = Path(folder)
    docs: list[tuple[str, str]] = []
    for path in sorted(folder.rglob("*")):
        if path.suffix.lower() in {".md", ".txt"}:
            docs.append((str(path.relative_to(folder)), path.read_text(encoding="utf-8")))
        # elif path.suffix.lower() == ".pdf":
        #     TODO: use pypdf.PdfReader and join page texts
    return docs


def chunk_text(text: str, source: str) -> list[Chunk]:
    """Split one document into overlapping character windows.

    Deliberately naive so you understand the mechanics. Once the eval harness
    exists (Phase 2), try smarter strategies and *measure* whether they help.

    TODO(phase1): implement the sliding window using
        settings.chunk_size and settings.chunk_overlap.
    """
    size = settings.chunk_size
    overlap = settings.chunk_overlap
    chunks: list[Chunk] = []

    # --- IMPLEMENT ME ---
    # start = 0
    # while start < len(text):
    #     window = text[start : start + size].strip()
    #     if window:
    #         chunks.append(Chunk(text=window, source=source))
    #     start += size - overlap
    raise NotImplementedError("Phase 1: implement chunk_text (see the commented sketch).")

    return chunks


def build_chunks(folder: str | Path) -> list[Chunk]:
    """Load every doc in `folder` and return all chunks."""
    all_chunks: list[Chunk] = []
    for source, text in load_documents(folder):
        all_chunks.extend(chunk_text(text, source))
    return all_chunks
