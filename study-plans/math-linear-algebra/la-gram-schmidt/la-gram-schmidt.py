import numpy as np

def gram_schmidt(vectors: list) -> np.ndarray:
    Q = []
    for i in range (len(vectors)):
        r = np.array(vectors[i], dtype=np.float64)
        for j in range(len(Q)):
            alpha = np.dot(r, Q[j])
            r -= alpha * Q[j]
        r /= np.linalg.norm(r)
        Q.append(r);
    return np.array(Q, dtype=np.float64)