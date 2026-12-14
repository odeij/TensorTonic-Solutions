import numpy as np
import math

def dot_product(x: list, y: list) -> float:
  return float(math.sumprod(x,y))