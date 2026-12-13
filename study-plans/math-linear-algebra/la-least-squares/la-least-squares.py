import numpy as np

def least_squares(A: list, b: list) -> np.ndarray:
    A = np.asarray(A, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)

    Q, R = np.linalg.qr(A, mode="reduced")
    c = Q.T @ b

    x = np.linalg.solve(R, c)
    return x