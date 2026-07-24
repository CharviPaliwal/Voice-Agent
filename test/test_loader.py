from backend.services.rag.loader import load_json_documents

docs = load_json_documents()

print(len(docs))

for d in docs:
    print(d["filename"])