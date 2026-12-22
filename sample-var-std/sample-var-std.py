import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    total = 0.0
    for i in x:
        total += i
    mean = total / len(x)
    total = 0
    for i in x:
        total += (i-mean) ** 2
    variance = total / (len(x) - 1 )
    deviation = np.sqrt(variance)
    return {"variance": variance, "standard_deviation": deviation}