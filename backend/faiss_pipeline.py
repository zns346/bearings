import os
import pandas as pd
import faiss
import numpy as np
from services.embeddings import get_embedding  # Make sure services/embeddings.py exists

# Path to Excel file
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
EXCEL_FILE = os.path.join(DATA_DIR, "bearings.xlsx")

# Columns from your Excel to use for embeddings
TEXT_COLUMNS = [
    "Type",
    "Sub-type",
    "Part Number",
    "REF NO.",
    "SKF NO.",
    "FAG NO.",
    "OEM NO.",
    "Interchangeable"
]

# FAISS index save path
INDEX_DIR = os.path.join(os.path.dirname(__file__), "faiss_index")
os.makedirs(INDEX_DIR, exist_ok=True)
INDEX_PATH = os.path.join(INDEX_DIR, "bearings.index")


def load_data():
    df = pd.read_excel(EXCEL_FILE)
    # Check all columns exist
    for col in TEXT_COLUMNS:
        if col not in df.columns:
            raise ValueError(f"Column '{col}' not found in Excel. Available columns: {df.columns.tolist()}")
    # Combine the selected columns into a single text per row
    texts = df[TEXT_COLUMNS].astype(str).agg(" | ".join, axis=1).tolist()
    return texts


def create_faiss_index(embeddings):
    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)  # L2 distance
    index.add(np.array(embeddings).astype("float32"))
    return index


def main():
    print("Loading Excel data...")
    texts = load_data()
    print(f"Loaded {len(texts)} rows.")

    print("Generating embeddings...")
    embeddings = [get_embedding(t) for t in texts]
    embeddings = np.array(embeddings).astype("float32")
    print(f"Generated embeddings shape: {embeddings.shape}")

    print("Creating FAISS index...")
    index = create_faiss_index(embeddings)

    print(f"Saving FAISS index to {INDEX_PATH} ...")
    faiss.write_index(index, INDEX_PATH)
    print("Done.")


if __name__ == "__main__":
    main()
