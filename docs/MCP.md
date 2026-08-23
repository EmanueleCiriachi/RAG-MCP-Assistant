# Exposing the assistant over MCP

`src/rag_assistant/mcp_server.py` uses **FastMCP** (from the official `mcp` SDK)
to publish one tool: `ask_knowledge_base`.

## Run it (stdio transport)
```bash
uv run python -m rag_assistant.mcp_server
```

## Connect an MCP client
Point an MCP-capable client (e.g. Claude Desktop) at the server. The typical
pattern is a JSON entry giving the command to launch it, for example:

```json
{
  "mcpServers": {
    "rag-knowledge-base": {
      "command": "uv",
      "args": ["run", "python", "-m", "rag_assistant.mcp_server"],
      "cwd": "/absolute/path/to/rag-mcp-assistant"
    }
  }
}
```

Client config formats change — check the current MCP docs when you get here, and
treat the above as the shape, not the exact spec.

## Talking point
You've now used MCP from both sides: a **connector into** a pipeline (your day
job) and a **server exposing** a capability (this project). That full-loop
understanding is rare and worth stating explicitly in interviews.
