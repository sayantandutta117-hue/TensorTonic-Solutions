import numpy as np
def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    # Write code here
    recommended= np.array(recommended)
    relevant= np.array(relevant)
    recommended_k=recommended[0:k]
    common= np.intersect1d(recommended_k,relevant)
    precision= len(common)/k
    recall= len(common)/len(relevant)
    return [precision,recall]

    
    