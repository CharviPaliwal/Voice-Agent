from pathlib import Path

import chromadb

from backend.services.rag.embeddings import get_embedding

BASE_DIR = Path(__file__).resolve().parents[2]
CHROMA_DB_DIR = BASE_DIR / "chroma_db"

client = chromadb.PersistentClient(path=str(CHROMA_DB_DIR))

collection = client.get_collection("haveli_houses")


def retrieve(query, k=5):
    embedding = get_embedding(query)
    results = collection.query(query_embeddings=[embedding], n_results=k)
    return {
        "documents": (results.get("documents") or [[]])[0],
        "metadata": (results.get("metadatas") or [[]])[0],
    }
