"""Metrics for the eval harness.

Two families:
  1. Retrieval quality  -> did we fetch the right context? (cheap, deterministic)
  2. Answer quality     -> is the answer grounded/faithful? (LLM-as-judge)

Build #1 first — it's deterministic and teaches you the most. Add #2 after.
"""

from __future__ import annotations

from rag_assistant.config import settings  # noqa: F401  (handy in judge prompts)


def retrieval_hit_rate(retrieved_sources: list[str], expected_sources: list[str]) -> float:
    """Fraction of expected sources that appear in the retrieved set.

    Returns 1.0 when there are no expected sources (nothing to find), so that
    'I don't know' questions don't penalise retrieval.

    TODO(phase2): implement. Hint: set intersection over len(expected).
    """
    if not expected_sources:
        return 1.0
    raise NotImplementedError("Phase 2: implement retrieval_hit_rate.")


def judge_groundedness(question: str, answer: str, contexts: list[dict]) -> float:
    """LLM-as-judge: is `answer` supported by `contexts`? Return 0.0-1.0.

    TODO(phase2): send the model a strict rubric prompt: given the context and
    the answer, score how fully the answer is supported by the context and
    penalise any claim not present. Parse a numeric score from the reply.

    Later, cross-check your judge against a few human ratings — knowing your
    judge's limitations is itself a strong senior talking point.
    """
    raise NotImplementedError("Phase 2: implement judge_groundedness (LLM-as-judge).")
