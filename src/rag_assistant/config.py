"""Central configuration, loaded from environment / .env.

Coming from C#: think of this as strongly-typed IOptions bound from config.
pydantic-settings validates types and gives you autocompletion.
"""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # LLM / embeddings
    anthropic_api_key: str = ""
    openai_api_key: str = ""
    chat_model: str = "claude-sonnet-4-6"
    embedding_model: str = "text-embedding-3-small"

    # Storage
    chroma_dir: str = ".chroma"
    collection_name: str = "knowledge_base"

    # Retrieval knobs
    top_k: int = 5
    chunk_size: int = 800
    chunk_overlap: int = 120


# Import this singleton everywhere: `from rag_assistant.config import settings`
settings = Settings()
