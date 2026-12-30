import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    c=[]
    for i in range(len(T)):
        c.append(np.array(T[i]))
    T_new= np.array(c,dtype=float)
    points_new=np.array(points,dtype=float)
    single_point=(points_new.ndim==1)
    p= np.atleast_2d(points_new)

    One=np.ones((p.shape[0],1))
    
    NEW_Point= np.concatenate((p,One),axis=1)
    updated= T_new@(NEW_Point.T)
    if single_point:
        updated=updated.flatten()
        return updated[0:3]
    else:
        return updated[0:3,:].T
    
    