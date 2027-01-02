import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    x= np.array(x)
    variance= np.var(x,ddof=1)
    standard_deviation= np.sqrt(variance)
    d={}
    d['variance']=variance
    d['standard_deviation']=standard_deviation
    return d    