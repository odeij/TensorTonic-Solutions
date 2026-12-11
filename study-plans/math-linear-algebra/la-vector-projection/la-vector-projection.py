import numpy as np

def vector_projection(u: list, v: list) -> np.ndarray:
    denominator = math.sumprod(v, v)

    if (denominator == 0.0):
        return np.zeros_like(len(v))

    alpha = math.sumprod(u, v) / denominator

    return np.asarray(v, dtype=float) * alpha