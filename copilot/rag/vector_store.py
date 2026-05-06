import faiss
import numpy as np

class VectorStore:
    def __init__(self, dim=384):
        self.index = faiss.IndexFlatL2(dim)
        self.data = []

    def add(self, vector, text):
        self.index.add(np.array([vector]).astype("float32"))
        self.data.append(text)

    def search(self, vector, k=3):
        D, I = self.index.search(np.array([vector]).astype("float32"), k)
        return [self.data[i] for i in I[0] if i < len(self.data)]