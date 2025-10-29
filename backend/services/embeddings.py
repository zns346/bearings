# backend/app/services/embeddings.py

import numpy as np

def get_embedding(text: str) -> np.ndarray:
    """
    Simple embedding function for demonstration.
    Replace with real model embeddings if needed.
    """
    arr = np.array([ord(c) for c in text[:100]])  # limit to first 100 chars
    vec = np.zeros(128, dtype=np.float32)
    vec[:len(arr)] = arr
    return vec
