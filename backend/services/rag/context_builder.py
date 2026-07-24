from backend.services.rag.retriever import retrieve

def build_context(query, k=5):
    results = retrieve(query, k)

    sections = []

    for doc, meta in zip(results["documents"], results["metadata"]):
        sections.append(
            f"Source: {meta['source']}\n{doc}"
        )

    return "\n\n".join(sections)