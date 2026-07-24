from pathlib import Path

import chromadb

from backend.services.rag.loader import load_json_documents
from backend.services.rag.chunker import create_chunks
from backend.services.rag.embeddings import get_embedding

BASE_DIR = Path(__file__).resolve().parents[2]
CHROMA_DB_DIR = BASE_DIR / "chroma_db"

client = chromadb.PersistentClient(path=str(CHROMA_DB_DIR))

collection = client.get_or_create_collection(
    name="haveli_houses"
)


def build_index():

    docs = load_json_documents()

    chunks = create_chunks(docs)

    print(f"Found {len(chunks)} chunks")

    for i, chunk in enumerate(chunks):

        embedding = get_embedding(chunk["text"])

        collection.add(

            ids=[f"doc_{i}"],

            documents=[chunk["text"]],

            embeddings=[embedding],

            metadatas=[
                {
                    "source": chunk["source"]
                }
            ]
        )

        if i % 50 == 0:
            print(f"Indexed {i}")

    print("Finished indexing.")