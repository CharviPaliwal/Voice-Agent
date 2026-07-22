import chromadb

from services.rag.embeddings import get_embedding

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection("haveli_houses")


def retrieve(query, k=5):

    embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[embedding],
        n_results=k
    )

    return {

    "documents": results["documents"][0],

    "metadata": results["metadatas"][0]

}