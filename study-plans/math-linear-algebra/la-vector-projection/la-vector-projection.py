import numpy as np

def vector_projection(u: list, v: list) -> np.ndarray:
    u = np.asarray(u, dtype=float)
    v = np.asarray(v, dtype=float)

    denominator = np.dot(v, v)

    if (denominator == 0.0):
        return np.zeros_like(v)
    return (np.dot(u,v) / denominator) * v