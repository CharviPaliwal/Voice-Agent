from backend.services.rag.retriever import retrieve

results = retrieve("3 BHK apartment in Jaipur under 80 lakh")

for r in results:
    print("=" * 50)
    print(r)