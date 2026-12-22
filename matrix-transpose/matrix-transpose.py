import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    row_len = len(A)
    column_len = len(A[0])
    result = []
    for j in range(column_len):
        new_row = []
        for i in range(row_len):
            new_row.append(A[i][j])
        result.append(new_row)
    return np.array(result)
            
