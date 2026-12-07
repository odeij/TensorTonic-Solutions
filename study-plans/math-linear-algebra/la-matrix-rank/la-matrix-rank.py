import numpy as np

def matrix_rank(A: list) -> int:
    return np.linalg.matrix_rank(A)