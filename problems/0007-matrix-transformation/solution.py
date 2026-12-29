import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    A = np.asarray(A, dtype=float)
    T = np.asarray(T, dtype=float)
    S = np.asarray(S, dtype=float)
    
    if T.ndim != 2 or S.ndim != 2 or A.ndim != 2:
        return -1
    if T.shape[0] != T.shape[1] or S.shape[0] != S.shape[1]:
        return -1
    if T.shape[1] != A.shape[0] or A.shape[1] != S.shape[0]:
        return -1
        
    if np.isclose(np.linalg.det(T), 0) or np.isclose(np.linalg.det(S), 0):
        return -1
        
    result = np.linalg.inv(T) @ A @ S
    return result.tolist()
    