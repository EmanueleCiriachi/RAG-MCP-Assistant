"""Run the full evaluation and print a scorecard.

Usage:
    uv run python eval/run_eval.py eval/questions.example.jsonl
"""

from __future__ import annotations

import sys

from rag_assistant.pipeline import answer_question

from .dataset import load_dataset
from .metrics import judge_groundedness, retrieval_hit_rate


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "eval/questions.example.jsonl"
    items = load_dataset(path)

    hit_rates: list[float] = []
    grounded: list[float] = []

    for item in items:
        result = answer_question(item.question)
        retrieved_sources = [c.get("source", "?") for c in result.contexts]

        hit_rates.append(retrieval_hit_rate(retrieved_sources, item.expected_sources))
        grounded.append(judge_groundedness(item.question, result.answer, result.contexts))

        print(f"Q: {item.question}")
        print(f"A: {result.answer}\n")

    n = len(items) or 1
    print("=" * 48)
    print(f"Items evaluated:        {len(items)}")
    print(f"Mean retrieval hit-rate {sum(hit_rates) / n:.2f}")
    print(f"Mean groundedness       {sum(grounded) / n:.2f}")


if __name__ == "__main__":
    main()
