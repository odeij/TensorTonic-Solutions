import numpy as np
import math

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    return (math.sumprod(x, y))