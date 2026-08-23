"""Tests for ingestion/chunking.

These are written to FAIL until you implement chunk_text (Phase 1). That's
intentional: they define the behaviour you're aiming for. Run with `uv run pytest`.
"""

from __future__ import annotations

import pytest

from rag_assistant.ingest import Chunk, chunk_text


def test_chunk_text_returns_chunks():
    text = "word " * 500  # ~2500 chars
    chunks = chunk_text(text, source="dummy.md")
    assert len(chunks) > 1
    assert all(isinstance(c, Chunk) for c in chunks)
    assert all(c.source == "dummy.md" for c in chunks)


def test_chunk_text_short_input_single_chunk():
    chunks = chunk_text("a short line", source="dummy.md")
    assert len(chunks) == 1


@pytest.mark.skip(reason="Enable once you add overlap; asserts consecutive windows overlap.")
def test_chunks_overlap():
    text = "abcdefghij" * 200
    chunks = chunk_text(text, source="dummy.md")
    assert chunks[0].text[-10:] in chunks[1].text
