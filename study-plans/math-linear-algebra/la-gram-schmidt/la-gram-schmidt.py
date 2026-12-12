import numpy as np

def gram_schmidt(vectors) -> np.ndarray:
    A = np.asarray(vectors, dtype=np.float64)
    Q, R = np.linalg.qr(A.T)
    s = np.sign(np.diag(R)); s[s == 0] = 1
    return (Q * s).T    