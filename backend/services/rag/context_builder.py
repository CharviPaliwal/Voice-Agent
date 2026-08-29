import logging
from functools import lru_cache

from backend.services.rag.retriever import retrieve

logger = logging.getLogger(__name__)


@lru_cache(maxsize=128)
def _build_context(query, retrieval_limit=3):
    results = retrieve(query, retrieval_limit)

    sections = []

    for doc, meta in zip(results.get("documents", []), results.get("metadata", [])):
        source = meta.get("source", "knowledge base") if isinstance(meta, dict) else "knowledge base"
        sections.append(
            f"Source: {source}\n{doc[:1000]}"
        )

    return "\n\n".join(sections)[:3000]


def build_context(query, retrieval_limit=3):
    try:
        # Keep the cache key specific to the selected depth.
        return _build_context((query or "").strip(), retrieval_limit)
    except Exception:
        logger.exception("rag_context_failed")
        return ""
