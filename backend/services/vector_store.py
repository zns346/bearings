import os
import faiss
import numpy as np

INDEX_DIR = os.path.join(os.path.dirname(__file__), "..", "faiss_index")
INDEX_FILE = os.path.join(INDEX_DIR, "bearings.index")
META_FILE = os.path.join(INDEX_DIR, "meta.npy")

def save_index(index, metadata):
    os.makedirs(INDEX_DIR, exist_ok=True)
    faiss.write_index(index, INDEX_FILE)
    np.save(META_FILE, metadata)
    print(f"FAISS index saved to {INDEX_FILE} with metadata")

def load_index():
    if not os.path.exists(INDEX_FILE):
        raise FileNotFoundError(f"No FAISS index found at {INDEX_FILE}")
    index = faiss.read_index(INDEX_FILE)
    metadata = np.load(META_FILE, allow_pickle=True)
    return index, metadata

def search_index(index, metadata, query_embedding, top_k=5):
    D, I = index.search(np.array([query_embedding], dtype='float32'), top_k)
    results = [(metadata[i], float(D[0][k])) for k, i in enumerate(I[0])]
    return results
