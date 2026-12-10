import numpy as np

def cosine_similarity(a: list, b: list) -> float:

    dot_prod = np.dot(a, b)
    a_norm = np.linalg.norm(a, ord=2)
    b_norm = np.linalg.norm(b, ord=2)
    
    if a_norm == 0.0 or b_norm == 0.0:
        return 0.0
    return float(dot_prod / (a_norm * b_norm))