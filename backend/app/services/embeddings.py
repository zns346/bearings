import numpy as np

def get_embedding(text: str) -> np.ndarray:
    """
    Convert text to a fixed-size embedding vector.
    Dummy embedding: numeric ASCII codes up to 100 characters.
    """
    arr = np.array([ord(c) for c in text[:100]], dtype=np.float32)
    vec = np.zeros(128, dtype=np.float32)
    vec[:len(arr)] = arr
    return vec
