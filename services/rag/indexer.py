import chromadb

from services.rag.loader import load_json_documents
from services.rag.chunker import create_chunks
from services.rag.embeddings import get_embedding

client = chromadb.PersistentClient(path="chroma_db")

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