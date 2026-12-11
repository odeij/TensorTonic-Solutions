import numpy as np

def vector_projection(u: list, v: list) -> np.ndarray:
    u = np.asarray(u, dtype=float)
    v = np.asarray(v, dtype=float)
    dot_prod_u_v = np.dot(u, v)
    dot_prod_v = np.dot(v, v)
    if dot_prod_v == 0.0:
        np.zeros_like(v)
    coe = float(dot_prod_u_v / dot_prod_v)
    p = coe * v
    return p