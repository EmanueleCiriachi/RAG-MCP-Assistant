"""MCP server: exposes the RAG knowledge base as a tool any MCP client can call.

This is the phase that connects the project back to your real work — you've built
an MCP *connector* into a pipeline; here you build an MCP *server* in Python.

Run:
    uv run python -m rag_assistant.mcp_server

Then point an MCP-capable client (e.g. Claude Desktop) at it. See docs/MCP.md.
"""

from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from .pipeline import answer_question

mcp = FastMCP("rag-knowledge-base")


@mcp.tool()
def ask_knowledge_base(question: str) -> str:
    """Answer a question using the indexed knowledge base (retrieval-augmented).

    The docstring you're reading becomes the tool description the LLM sees, so
    write it for the model: say what the tool knows about and when to use it.
    """
    result = answer_question(question)
    return result.answer


if __name__ == "__main__":
    # Runs over stdio by default — the transport MCP desktop clients expect.
    mcp.run()
