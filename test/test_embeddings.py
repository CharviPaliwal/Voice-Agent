from backend.services.rag.embeddings import get_embedding

embedding = get_embedding("3 BHK apartment in Jaipur")

print(len(embedding))

print(embedding[:10])