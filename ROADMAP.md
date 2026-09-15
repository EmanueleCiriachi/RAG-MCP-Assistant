# Roadmap — start here when you come back

You scaffolded this while away. Here's exactly where to pick up, in order. Each
phase ends with something you can commit and, ideally, write a short post about.

## Phase 0 — Environment (½ day)
- [X] Install `uv`, run `uv sync --extra dev`.
- [X] `cp .env.example .env` and add an API key.
- [X] `uv run pytest` — confirm it runs (tests will fail; that's the point).
- [X] `uv run ruff check .` — confirm linting works.
- Goal: get comfortable with uv, ruff, pytest. Coming from C#, the *tooling* is
  the new bit, not the language.

## Phase 1 — RAG v1 that answers one question (1–2 weeks)
Implement, in this order, the functions raising `NotImplementedError`:
- [X] `ingest.chunk_text` — sliding window (sketch is in the comments).
- [X] `embed.embed_texts` — or let Chroma embed and skip this at first.
- [X] `store.index_chunks` and `store.query`.
- [X] `generate.generate_answer` — Anthropic call with the grounded system prompt.
- [X] Make `test_ingest.py` pass. Then index `./data` and ask a real question.
- **Ship it**: push to GitHub with the README. A `uv run` Gradio or curl demo is
  enough. First commit milestone reached.

## Phase 2 — Evaluation harness (THE differentiator) (1 week)
- [ ] Hand-write 15–30 questions in a `.jsonl` (copy the example format).
- [ ] Implement `metrics.retrieval_hit_rate` (deterministic — do this first).
- [ ] Implement `metrics.judge_groundedness` (LLM-as-judge with a strict rubric).
- [ ] Run `eval/run_eval.py`, record a baseline scorecard.
- [ ] Now improve retrieval (chunk size, top_k, re-ranking) and prove the number
      moves. That before/after is your best interview story.

## Phase 3 — MCP server + polished web demo (1–2 weeks)
- [ ] Flesh out `mcp_server.py`, test it from an MCP client (see docs/MCP.md).
- [ ] Build a Next.js + Tailwind front end that calls the FastAPI `/ask`.
- [ ] Add a little framer-motion polish. Deploy the front end to Vercel.
- [ ] Link it from emanueleciriachi.net.

## Parked — Go/Rust
Not needed for this project and hasn't gated any role reviewed so far. If a
specific job asks for Go, spend a weekend on the official Tour of Go then. Leave
Rust entirely until something concrete demands it.

## Write-ups (revive the website)
One short post per phase. Suggested angles in `docs/WRITEUPS.md`. The hook that's
uniquely yours: an experienced .NET architect building and *measuring* an AI
system in Python, in public.
