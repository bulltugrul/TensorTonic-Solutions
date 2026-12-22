from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x.sort()
    
    total = 0.0 
    for i in x:
        total += i
    mean = total / len(x)
    #median
    if len(x) % 2 == 0:
        median = (x[len(x)//2] + x[len(x)//2-1]) / 2
    else:
        median = x[len(x)//2]
    counter = Counter(x)    
    mode = counter.most_common(1)[0][0]
    return {"mean": mean, "median": median, "mode": mode}