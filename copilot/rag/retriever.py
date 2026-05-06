from .vector_store import VectorStore
from .embeddings import embed

store = VectorStore()

def retrieve(query):
    vec = embed(query)
    return store.search(vec)