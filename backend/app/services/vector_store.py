import faiss
import numpy as np
import os
import pickle

class FaissVectorStore:
    def __init__(self, dim=384, index_path="faiss_index/bearings.index", metadata_path="faiss_index/meta.pkl"):
        self.dim = dim
        self.index_path = index_path
        self.metadata_path = metadata_path
        self.metadata = []

        if os.path.exists(index_path):
            self.index = faiss.read_index(index_path)
            self.metadata = pickle.load(open(metadata_path, "rb"))
        else:
            self.index = faiss.IndexFlatL2(dim)

    def add(self, vectors, metadatas):
        self.index.add(np.array(vectors).astype('float32'))
        self.metadata.extend(metadatas)
        self.save()

    def search(self, query_vector, top_k=5):
        distances, indices = self.index.search(np.array([query_vector]).astype('float32'), top_k)
        results = [self.metadata[i] for i in indices[0]]
        return results

    def save(self):
        faiss.write_index(self.index, self.index_path)
        with open(self.metadata_path, "wb") as f:
            pickle.dump(self.metadata, f)
