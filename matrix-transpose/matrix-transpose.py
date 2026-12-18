import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    A = np.asarray(A, dtype=np.float64)

    N, M = A.shape

    A_T = np.empty((M, N), dtype=A.dtype)

    for i in range(N):
        A_T[:, i] = A[i, :]

    return A_T
    
    