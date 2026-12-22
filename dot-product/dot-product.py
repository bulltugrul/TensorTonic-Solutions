import numpy as np

def dot_product(x: list, y: list) -> float:
    total = 0.0
    for i,j in zip(x,y):
        total += i*j
    return total
        