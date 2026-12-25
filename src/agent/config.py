"""Agent settings, read from environment variables.

No machine-specific address is stored in the code: each team member sets
OLLAMA_HOST for their setup (see README, section 6).
"""

import os
from dataclasses import dataclass
from pathlib import Path



@dataclass(frozen=True)
class Settings:
    ollama_host: str = "http://localhost:11434"
    ollama_model: str = "qwen3:8b"
    # Context window. Larger = more RAM for the KV cache; 8192 fits the
    # system prompt, the tool schemas (~3k tokens) and a few turns.
    num_ctx: int = 8192
    # Upper bound on LLM <-> tool round trips for one user message.
    max_tool_rounds: int = 12
    # Where cleaned / converted Parquet files are written.
    processed_dir: str = "datasets/processed"
    # Where chart JSON files are written (read by tools/visualisation_tools.py).
    figures_dir: str = "outputs/figures"

    # RAG settings
    embedding_model: str = "mxbai-embed-large"
    chroma_db_path: str = "./chroma_langchain_db"
    chroma_collection_name: str = "turbofan_knowledge_base_v4"
    rag_documents_path: str = "./src/rag_documents"
    docling_artifacts_path: str = str(
        Path.home() / ".cache/docling/models"
    )

    # Document splitting and retrieval
    rag_chunk_size: int = 800
    rag_chunk_overlap: int = 150
    rag_top_k: int = 20

    rag_enabled: bool = True 
    rag_max_queries: int = 4
    rag_max_documents: int = 10
    rag_max_context_chars: int = 10000


    @classmethod
    def from_env(cls) -> "Settings":
        host = os.getenv("OLLAMA_HOST", cls.ollama_host).strip().rstrip("/")
        if not host.startswith(("http://", "https://")):
            host = "http://" + host  # Ollama itself accepts "0.0.0.0:11434"
        return cls(
            ollama_host=host,
            ollama_model=os.getenv("OLLAMA_MODEL", cls.ollama_model),
            num_ctx=int(os.getenv("OLLAMA_NUM_CTX", cls.num_ctx)),
            max_tool_rounds=int(os.getenv("TS_AGENT_MAX_TOOL_ROUNDS", cls.max_tool_rounds)),
            processed_dir=os.getenv("TS_AGENT_PROCESSED_DIR", cls.processed_dir),
            figures_dir=os.getenv("TS_AGENT_OUTPUT_DIR", cls.figures_dir),
            embedding_model=os.getenv( "OLLAMA_EMBEDDING_MODEL", cls.embedding_model),
            chroma_db_path=os.getenv("CHROMA_DB_PATH", cls.chroma_db_path),
            chroma_collection_name=os.getenv("CHROMA_COLLECTION_NAME", cls.chroma_collection_name),
            rag_documents_path=os.getenv("RAG_DOCUMENTS_PATH", cls.rag_documents_path),
            docling_artifacts_path=os.getenv("DOCLING_ARTIFACTS_PATH", cls.docling_artifacts_path),
            rag_chunk_size=int(os.getenv("RAG_CHUNK_SIZE", cls.rag_chunk_size)),
            rag_chunk_overlap=int(os.getenv("RAG_CHUNK_OVERLAP", cls.rag_chunk_overlap)),
            rag_top_k=int(os.getenv("RAG_TOP_K", cls.rag_top_k)),
        )
