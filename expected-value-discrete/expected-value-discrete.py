import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    expected_value = 0
    for x,p in zip(x,p):
        expected_value += x*p
    return expected_value