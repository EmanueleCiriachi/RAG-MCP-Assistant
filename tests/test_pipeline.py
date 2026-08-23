"""Smoke test for the pipeline wiring, using fakes so no API keys are needed.

Shows a Python testing idiom (monkeypatch) that mirrors mocking in C#. Expand
this as you implement each phase.
"""

from __future__ import annotations

from rag_assistant import pipeline


def test_answer_question_wires_retrieve_and_generate(monkeypatch):
    monkeypatch.setattr(
        pipeline, "retrieve", lambda q, top_k=None: [{"text": "ctx", "source": "a.md"}]
    )
    monkeypatch.setattr(pipeline, "generate_answer", lambda q, ctx: "an answer")

    result = pipeline.answer_question("anything")

    assert result.answer == "an answer"
    assert result.contexts[0]["source"] == "a.md"
