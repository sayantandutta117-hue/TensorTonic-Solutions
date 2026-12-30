import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    X_new= np.array(x,dtype=float)
    p_new= np.array(p,dtype=float)
    return X_new @ p_new