from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parents[2]
KNOWLEDGE_BASE = BASE_DIR / "knowledge_base"


def load_json_documents():
    """
    Load every JSON document inside the knowledge base.
    """

    documents = []

    for file in KNOWLEDGE_BASE.rglob("*.json"):

        with open(file, "r", encoding="utf-8") as f:

            data = json.load(f)

            documents.append({
                "filename": file.name,
                "filepath": str(file),
                "data": data
            })

    return documents