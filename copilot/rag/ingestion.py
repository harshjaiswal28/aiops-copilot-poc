import json
from .vector_store import VectorStore
from .embeddings import embed

store = VectorStore()

def ingest_incidents(file_path="memory/incident_store.json"):
    with open(file_path, "r") as f:
        data = json.load(f)

    for item in data:
        text = f"{item['incident']} cause: {item['root_cause']}"
        vec = embed(text)
        store.add(vec, text)

    return "ingested"