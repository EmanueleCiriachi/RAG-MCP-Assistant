"""Load the evaluation dataset: questions with expected answers / key facts.

Keep it small and hand-written at first (15-30 questions). A tiny, high-quality
eval set you understand beats a big auto-generated one you don't.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class EvalItem:
    question: str
    # A reference answer OR a list of key facts the answer must contain.
    expected: str
    # Optional: the source file(s) the right context should come from — lets you
    # measure retrieval hit-rate independently of answer quality.
    expected_sources: list[str]


def load_dataset(path: str | Path) -> list[EvalItem]:
    """Load a .jsonl file where each line is one eval item."""
    items: list[EvalItem] = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        row = json.loads(line)
        items.append(
            EvalItem(
                question=row["question"],
                expected=row.get("expected", ""),
                expected_sources=row.get("expected_sources", []),
            )
        )
    return items
