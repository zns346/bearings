import faiss
import numpy as np
import os
from .embeddings import get_embedding

INDEX_DIR = "backend/faiss_index"
INDEX_FILE = os.path.join(INDEX_DIR, "bearings.index")

class VectorStore:
    def __init__(self):
        os.makedirs(INDEX_DIR, exist_ok=True)
        self.dim = 128
        if os.path.exists(INDEX_FILE):
            self.index = faiss.read_index(INDEX_FILE)
        else:
            self.index = faiss.IndexFlatIP(self.dim)

    def add_vectors(self, texts):
        vectors = np.array([get_embedding(t) for t in texts], dtype=np.float32)
        self.index.add(vectors)
        faiss.write_index(self.index, INDEX_FILE)

    def search(self, query, k=5):
        vec = get_embedding(query).astype(np.float32).reshape(1, -1)
        distances, indices = self.index.search(vec, k)
        return distances, indices
