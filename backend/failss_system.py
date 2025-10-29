import os
import pandas as pd
import numpy as np
from services.embeddings import get_embedding
from services.vector_store import VectorStore

DATA_FILE = "backend/data/bearings.xlsx"
INDEX_FILE = "backend/faiss_index/bearings.index"

REQUIRED_COLUMNS = [
    "Bearing Type", "Subtype / Series", "Bearing Number / Code",
    "Seals / Shields", "Other Suffixes", "Make / Application",
    "d (mm)", "D (mm)", "B (mm)", "Weight (g)", "Material",
    "Dynamic Load Rating (Cr)", "Static Load Rating (Cor)",
    "Origin / Manufacturer Code", "ISO Reference / Standard", "Remarks / Notes"
]

def load_data():
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(f"{DATA_FILE} not found")
    df = pd.read_excel(DATA_FILE)
    for col in REQUIRED_COLUMNS:
        if col not in df.columns:
            raise ValueError(f"Column '{col}' missing in Excel")
    return df

def build_index():
    df = load_data()
    texts = [" | ".join([str(row[col]) for col in REQUIRED_COLUMNS]) for _, row in df.iterrows()]
    vectors = np.vstack([get_embedding(t) for t in texts]).astype(np.float32)
    store = VectorStore(INDEX_FILE, dim=vectors.shape[1])
    store.add_vectors(vectors)
    print(f"FAISS index saved at {INDEX_FILE}, {vectors.shape[0]} vectors indexed")
    return store

def search(query: str, k: int = 5):
    store = VectorStore(INDEX_FILE)
    vec = get_embedding(query)
    distances, indices = store.search(vec, k)
    df = load_data()
    results = []
    for idx, dist in zip(indices, distances):
        item = df.iloc[idx].to_dict()
        item["similarity"] = float(dist)
        results.append(item)
    return results

if __name__ == "__main__":
    build_index()
    while True:
        query = input("Enter search query (or 'exit'): ").strip()
        if query.lower() == "exit":
            break
        k = input("Number of results: ").strip()
        k = int(k) if k.isdigit() else 5
        results = search(query, k)
        for i, r in enumerate(results, 1):
            print(f"\nResult {i}:")
            for col in REQUIRED_COLUMNS + ["similarity"]:
                print(f"{col}: {r[col]}")
