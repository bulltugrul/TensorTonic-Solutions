import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    X = np.array(X,dtype=float)
    N = X.shape[0]
    mean = X.mean(axis=0)
    X_c = X - mean
    cov = (X_c.T @ X_c) / (N-1)
    return cov