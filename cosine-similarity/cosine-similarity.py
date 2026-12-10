import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)

    if a.shape != b.shape:
        return 0.0

    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0.0:
        return 0.0

    return float(np.dot(a, b) / denominator)