# backend/app/services/vector_store.py

import faiss
import numpy as np
from .embeddings import get_embedding
import os

INDEX_DIR = "backend/faiss_index"
INDEX_FILE = os.path.join(INDEX_DIR, "bearings.index")

class VectorStore:
    def __init__(self):
        os.makedirs(INDEX_DIR, exist_ok=True)
        self.index = None
        if os.path.exists(INDEX_FILE):
            self.index = faiss.read_index(INDEX_FILE)
        else:
            # Initialize empty index with 128-dim
            self.index = faiss.IndexFlatIP(128)

    def add_vectors(self, texts):
        vectors = [get_embedding(t) for t in texts]
        vectors = np.array(vectors).astype("float32")
        self.index.add(vectors)
        faiss.write_index(self.index, INDEX_FILE)

    def search(self, query, k=5):
        vec = get_embedding(query).astype("float32").reshape(1, -1)
        distances, indices = self.index.search(vec, k)
        return distances, indices
