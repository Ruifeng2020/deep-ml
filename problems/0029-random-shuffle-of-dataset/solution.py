import numpy as np

def shuffle_data(X, y, seed=None):
    if seed is not None:
        np.random.seed(seed)
    # np.arange() is a NumPy function that returns an ndarray of evenly spaced values within a half-open interval [start, stop). It works much like Python's built-in range() function, except it creates a NumPy array instead of a range object and supports floating-point steps.
    # stop is required
    idx = np.arange(X.shape[0])
    # np.random.shuffle(idx) randomly reorders idx in place. It modifies the original array and returns None.
    np.random.shuffle(idx)
    # X[idx] builds a new array by picking elements of X in the order listed in idx. This is called integer array indexing, or "fancy indexing".
    # Python packs comma-separated values into a single tuple, parentheses are optional
    return X[idx], y[idx]



    