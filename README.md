# RAG MCP Assistant

A retrieval-augmented question-answering assistant over a document corpus, with a
**measurable evaluation harness** and an **MCP server** interface.

Built deliberately in Python, from first principles, as a portfolio project that
demonstrates architecting AI systems — not just using AI tools.

> Status: **scaffold**. The plumbing and structure are in place; the interesting
> parts are marked `TODO(phaseN)` and `raise NotImplementedError`, to be filled in
> phase by phase. See [`ROADMAP.md`](./ROADMAP.md).

---

## Why this project exists

Most RAG demos stop at "it answered a question." This one goes further on purpose:

- **RAG pipeline** — ingest → chunk → embed → retrieve → generate.
- **Evaluation harness** — measures retrieval hit-rate and answer groundedness
  (LLM-as-judge). This is the part that turns a demo into engineering.
- **MCP server** — exposes the knowledge base as a tool any MCP client can call,
  extending real-world MCP connector work into Python.
- **Polished web demo** — a Next.js + Tailwind front end (Phase 3) for the site.

## Architecture

```mermaid
flowchart LR
    subgraph Ingest
        D[Documents] --> C[Chunk]
        C --> E[Embed]
        E --> V[(Vector store<br/>Chroma)]
    end
    subgraph Query
        Q[Question] --> R[Retrieve top-k]
        V --> R
        R --> G[Generate<br/>grounded answer]
        G --> A[Answer + sources]
    end
    subgraph Interfaces
        API[FastAPI /ask]
        MCP[MCP server tool]
        WEB[Next.js demo]
    end
    A --> API
    A --> MCP
    API --> WEB
    subgraph Quality
        EVAL[Eval harness<br/>hit-rate + groundedness]
    end
    Q -. test set .-> EVAL
    A -. scored by .-> EVAL
```

## Quickstart

Requires [uv](https://docs.astral.sh/uv/) (fast Python package manager) and Python 3.12.

```bash
# 1. install uv (once): https://docs.astral.sh/uv/getting-started/installation/
# 2. install deps into a local venv
uv sync --extra dev

# 3. configure secrets
cp .env.example .env        # then edit .env and add your API key(s)

# 4. run the tests (they FAIL until you implement Phase 1 — that's expected)
uv run pytest

# 5. lint / format
uv run ruff check .
uv run ruff format .
```

Once Phase 1 is implemented:

```bash
# add some .md/.txt docs under ./data first, then:
uv run rag-index ./data                       # ingest + index
uv run uvicorn rag_assistant.api:app --reload # serve the API
uv run python eval/run_eval.py eval/questions.example.jsonl  # score it
uv run python -m rag_assistant.mcp_server     # run the MCP server
```

## Project layout

```
src/rag_assistant/
  config.py      # typed settings from .env
  ingest.py      # load documents, chunk them            [Phase 1]
  embed.py       # text -> vectors                        [Phase 1]
  store.py       # Chroma vector store wrapper            [Phase 1]
  retrieve.py    # question -> relevant chunks            [Phase 1]
  generate.py    # context + question -> grounded answer  [Phase 1]
  pipeline.py    # retrieve -> generate (shared entry pt)
  api.py         # FastAPI /ask endpoint
  mcp_server.py  # FastMCP server exposing the KB as a tool [Phase 3]
eval/
  dataset.py     # load question set
  metrics.py     # retrieval hit-rate, LLM-as-judge        [Phase 2]
  run_eval.py    # scorecard runner
scripts/index.py # CLI to ingest + index a folder
tests/           # pytest; some tests fail until implemented
docs/            # notes: MCP setup, write-up prompts
```

## How to ask questions

(Invoke-RestMethod -Uri "http://127.0.0.1:8000/ask" -Method Post -ContentType "application/json" -Body '{"question": "What is this guide about?"}').answer

## License

MIT — see [LICENSE](./LICENSE).
