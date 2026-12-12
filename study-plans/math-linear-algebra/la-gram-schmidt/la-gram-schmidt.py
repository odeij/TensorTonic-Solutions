import numpy as np
import math

def gram_schmidt(vectors: list) -> np.ndarray:
    Q = []

    for v in vectors:
        r = np.array(v, dtype=np.float64)

        for q in Q:
            alpha = math.sumprod(r, q)
            r -= alpha * q

        r /= np.linalg.norm(r)
        Q.append(r)
    return np.array(Q, dtype=np.float64)