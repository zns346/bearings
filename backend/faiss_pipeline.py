import os
import pandas as pd
from services.vector_store import VectorStore

DATA_FILE = "backend/data/bearings.xlsx"

def main():
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(f"{DATA_FILE} not found")
    df = pd.read_excel(DATA_FILE)
    combined_texts = [
        f"{row['Bearing Type']}|{row['Subtype / Series']}|{row['Other Suffixes']}"
        for _, row in df.iterrows()
    ]
    store = VectorStore()
    store.add_vectors(combined_texts)
    print(f"FAISS index built for {len(combined_texts)} bearings.")

if __name__ == "__main__":
    main()
