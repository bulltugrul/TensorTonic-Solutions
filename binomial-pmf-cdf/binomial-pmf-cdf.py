import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    all_condition_number = math.comb(n,k)
    single_condition_prob = p**k * (1-p)**(n-k)
    pmf = all_condition_number * single_condition_prob

    cdf = 0.0
    for x in range(k+1):
        cdf += math.comb(n,x) * p**x * (1-p)**(n-x)
        
    return {"pmf": pmf, "cdf":cdf}