"""Generation step: given a question + retrieved context, produce a grounded answer.

The system prompt here is your main defence against hallucination: instruct the
model to answer ONLY from the provided context and to say when it can't. This is
the exact 'hallucination mitigation' point from your interview prep, made concrete.
"""

from __future__ import annotations

from .config import settings

SYSTEM_PROMPT = (
    "You are a precise assistant. Answer the user's question using ONLY the "
    "provided context. If the context does not contain the answer, say you don't "
    "know rather than guessing. Cite the source of each claim where possible."
)


def build_prompt(question: str, contexts: list[dict]) -> str:
    """Assemble the retrieved context and question into a single user message."""
    context_block = "\n\n".join(
        f"[source: {c.get('source', '?')}]\n{c['text']}" for c in contexts
    )
    return f"Context:\n{context_block}\n\nQuestion: {question}"


def generate_answer(question: str, contexts: list[dict]) -> str:
    """Call the chat model with the grounded prompt and return its answer.

    TODO(phase1): create an Anthropic client and call messages.create(
        model=settings.chat_model, system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": build_prompt(question, contexts)}],
        max_tokens=1024,
    ), then return the text of the first content block.
    """
    raise NotImplementedError("Phase 1: implement generate_answer.")
