import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = 0 for an empty batch. Otherwise use max_len or, if omitted, the longest sequence length.
    """
    # Your code here
    if (len(seqs)==0):
        return np.empty((0,0),dtype=int)
    A=[]
    for i in range(len(seqs)):
        A.append(np.array(seqs[i]))
    if (max_len==None):
        m=0
        for i in range(len(A)):
            if (len(A[i])>m):
                m= len(A[i])

        for i in range(len(A)):
            if (len(A[i])<m):
                for j in range(len(A[i]),m):
                    A[i]= np.insert(A[i],j,pad_value)

    if (max_len!=None and max_len>=0):
        for i in range(len(A)):
            if (len(A[i])>max_len):
                for k in range(len(A[i])-1,max_len-1,-1):
                    A[i]=np.delete(A[i],k)
            elif (len(A[i])<max_len):
                for o in range(len(A[i]),max_len):
                    A[i]= np.insert(A[i],o,pad_value)
    

    return np.array(A,dtype=int)