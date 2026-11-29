import numpy as np

def to_categorical(x:np.ndarray, n_col=None):
    if not n_col:
        # np.max and np.amax are the same. 
        # The a in amax stands for "array", and the name avoids a clash with Python's built-in max if you write from numpy import *. With np.max there's no clash.
        n_col = np.amax(x)+1
    one_hot = np.zeros((x.shape[0], n_col))
    # When you index with two integer arrays, NumPy pairs them element by element
    one_hot[np.arange(x.shape[0]), x] = 1
    return one_hot