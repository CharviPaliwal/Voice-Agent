from backend.services.rag.loader import load_json_documents
from backend.services.rag.chunker import create_chunks

docs = load_json_documents()

chunks = create_chunks(docs)

print(len(chunks))

print()

print(chunks[0]["text"])