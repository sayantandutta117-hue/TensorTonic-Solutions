import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    B=[]
    m= len(A)
    n=len(A[0])
    for j in range(n):
       L=[]
       for i in range(m):
           L.append(A[i][j])

       B.append(L)

    return np.array(B)