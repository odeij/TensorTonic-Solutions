import math

def cosine_similarity(a: list, b: list) -> float:
    norm_a = math.sqrt(math.sumprod(a, a))
    norm_b = math.sqrt(math.sumprod(b, b))

    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0

    return float(math.sumprod(a, b) / (norm_a * norm_b))