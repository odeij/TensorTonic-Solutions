import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    A_T = np.linalg.matrix_transpose(A)
    return A_T