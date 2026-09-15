# AGENTS.md — RAG MCP Assistant

> **What lives here (for humans):** a Python 3.12 RAG (retrieval-augmented
> generation) assistant with a measurable **evaluation harness** and an
> **MCP server** interface, built from first principles as a portfolio piece —
> not a framework demo. Managed with **uv**, linted/formatted with **ruff**,
> tested with **pytest**. Repo: https://github.com/EmanueleCiriachi/RAG-MCP-Assistant
>
> **This is a scaffold, not a finished app.** Interesting logic is deliberately
> left as `raise NotImplementedError` behind `TODO(phaseN)` comments, to be
> filled in phase by phase per [`ROADMAP.md`](./ROADMAP.md). Failing tests in
> `tests/` are expected until the phase they target is implemented — that is
> the point, not a bug to paper over.
>
> This codebase also doubles as a learning log: I'm an experienced
> C#/.NET engineer picking up Python.

Additive to the root `AGENTS.md` (`../AGENTS.md`). Stricter where it conflicts.

## 0. Phase & Learning Contract

Before implementing anything, check [`ROADMAP.md`](./ROADMAP.md) for which
phase is current.

- **Don't jump ahead.** Phase 2 (eval harness) and Phase 3 (MCP server
  polish, web demo) assume Phase 1 (`ingest`, `embed`, `store`, `retrieve`,
  `generate`) is implemented and its tests pass. Don't build eval metrics or
  MCP tooling around a pipeline that still raises `NotImplementedError`,
  unless the user explicitly asks for scaffolding work out of order.
- **Don't over-engineer v1.** `chunk_text` is deliberately a naive
  sliding-window split — that's a stated design choice ("Deliberately naive
  so you understand the mechanics"), not a gap to silently upgrade with a
  smarter chunking library. Improvements to retrieval quality belong in
  Phase 2+, driven by the eval harness's numbers, not by guessing.
- **When filling in a `NotImplementedError`:** follow the commented sketch in
  the docstring as a starting point; deviating is fine if there's a concrete
  reason, but say so. Remove the `raise` and the now-obsolete `TODO(phaseN)`
  line; keep the surrounding explanatory comments unless they're now
  inaccurate.
- **Parked work stays parked.** `ROADMAP.md` explicitly parks Go/Rust — don't
  introduce either without being asked.

## 1. Build, Lint, and Test Commands

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12 (see
`.python-version`).

### Environment setup
```bash
uv sync --extra dev
cp .env.example .env        # then fill in real keys; .env is gitignored
```

### Running
```bash
uv run rag-index ./data                                       # ingest + index a folder
uv run uvicorn rag_assistant.api:app --reload                 # FastAPI /ask
uv run python eval/run_eval.py eval/questions.example.jsonl   # eval scorecard
uv run python -m rag_assistant.mcp_server                     # MCP server (stdio)
```

### Lint & format
```bash
uv run ruff check .
uv run ruff format .
```

### Tests
```bash
uv run pytest                          # all tests
uv run pytest tests/test_ingest.py     # one file
uv run pytest -k chunk_text            # name pattern
```

### Pre-task checklist
Before considering a change done:
```bash
uv run ruff check . && uv run ruff format . && uv run pytest
```
If a command can't be run, say exactly which one and why.

## 2. Code Style Guidelines

- **Language**: Python 3.12. Every module starts with
  `from __future__ import annotations` — keep this consistent in new files.
- **Type hints**: PEP 604 unions (`str | None`, not `Optional[str]`) and
  builtin generics (`list[str]`, `dict`, not `typing.List`/`typing.Dict`).
- **Data types**: plain `@dataclass` for internal DTOs (`Chunk`, `RagResult`,
  `EvalItem`). Reserve Pydantic `BaseModel` for FastAPI request/response
  schemas (`AskRequest`, `AskResponse`) — don't blur the two conventions.
- **Config**: all environment-derived values flow through
  `rag_assistant.config.settings` (a `pydantic-settings` singleton). Never
  scatter `os.getenv()` calls through other modules; add new keys to
  `Settings` and mirror them in `.env.example`.
- **Docstrings**: a module-level docstring stating purpose and *why* (not
  just what); function docstrings on unimplemented work carry a
  `TODO(phaseN): ...` line describing the expected behavior.
- **Comment style**: keep the C#-to-Python analogy comments where a concept
  has a direct .NET parallel — this is a deliberate teaching aid, not noise.
- **Linting**: ruff, line-length 100, target `py312`, rule set `E, F, I, B,
  UP` (pyflakes, pycodestyle, isort, bugbear, pyupgrade) — see
  `[tool.ruff]` in `pyproject.toml` for the source of truth.
- **Naming**: snake_case for modules/functions, PascalCase for dataclasses.

## 3. Project Structure

```
src/rag_assistant/
  config.py      # typed settings from .env (pydantic-settings)
  ingest.py      # load documents, chunk them              [Phase 1]
  embed.py       # text -> vectors                          [Phase 1]
  store.py       # Chroma vector store wrapper              [Phase 1]
  retrieve.py    # question -> relevant chunks (thin wrapper over store)
  generate.py    # context + question -> grounded answer    [Phase 1]
  pipeline.py    # retrieve -> generate; THE shared entry point (see §5.2)
  api.py         # FastAPI /ask + /health endpoints
  mcp_server.py  # FastMCP server exposing ask_knowledge_base [Phase 3]
eval/
  dataset.py     # loads eval/*.jsonl question sets
  metrics.py     # retrieval_hit_rate (deterministic), judge_groundedness (LLM-as-judge) [Phase 2]
  run_eval.py    # scorecard runner (CLI)
scripts/
  index.py       # CLI entry point behind `uv run rag-index`
tests/           # pytest; mirrors src module names flat (test_ingest.py <-> ingest.py)
docs/
  MCP.md         # how to run/connect the MCP server
  WRITEUPS.md    # blog post angles per phase
data/            # local corpus for indexing — gitignored except .gitkeep
```

## 4. Key Dependencies

| Purpose | Package |
|---|---|
| Chat generation | `anthropic` |
| Embeddings | `openai` (swappable for local/HF — see `embed.py`) |
| Vector store | `chromadb` (persistent, local — see `store.py`) |
| Document loading | `pypdf`, `markdown-it-py` |
| HTTP API | `fastapi`, `uvicorn` |
| MCP server | `mcp` (official SDK, `FastMCP`) |
| Config | `pydantic-settings`, `python-dotenv` |
| Dev/test | `pytest`, `ruff` |

## 5. Agentic Development Rules

### 5.1 Pipeline boundary — one entry point

`pipeline.answer_question()` is the single call that `api.py`,
`mcp_server.py`, and `eval/run_eval.py` all go through, so every interface
exercises the same retrieve → generate path. New interfaces (a CLI, a
different transport, etc.) must call `answer_question()` rather than
composing `retrieve()` + `generate_answer()` directly.

### 5.2 Secrets & environment

- `.env` is gitignored and holds real API keys once filled in. **Never
  view, print, copy, or otherwise expose its contents**, and never commit it.
- `.env.example` is the safe, checked-in template — when a new config key is
  added to `Settings`, add the corresponding line to `.env.example` too so
  the template stays truthful.
- Config values are read only through `rag_assistant.config.settings`, never
  read directly from the environment elsewhere.

### 5.3 Vector store & data artifacts

`.chroma/`, `chroma_db/`, and `data/*` (except `data/.gitkeep`) are
gitignored. Never commit a generated index or a real document corpus.
Eval fixtures belong in `eval/*.jsonl`, not `data/`.

### 5.4 Testing requirements

| What | Requirement |
|---|---|
| Implementing a `NotImplementedError` stub | Its existing test(s) in `tests/` MUST pass; add cases for edge behavior the docstring describes but the existing test doesn't cover |
| New module in `src/rag_assistant/` | MUST have `tests/test_<module>.py` |
| Fakes / no-API-key tests | Use `pytest`'s `monkeypatch` (see `test_pipeline.py`) rather than adding a mocking framework |
| A red test for an unimplemented phase | Expected. Do **not** "fix" it by weakening the assertion — implement the underlying function instead |

### 5.5 MCP server changes

`mcp_server.py`'s tool docstrings (e.g. `ask_knowledge_base`) are read by the
calling LLM as the tool description — write them for the model, not for a
human maintainer. If the tool surface changes (new tool, changed signature),
update `docs/MCP.md` to match. There's no automated MCP client test yet;
verify manually against an MCP client per the instructions there.

### 5.6 Ruff is the source of truth for style

Don't hand-maintain a duplicate style table here beyond what's in §2 — if
`[tool.ruff]` in `pyproject.toml` changes, this file's line-length/target/
rule-set references should be updated to match, not the other way around.
