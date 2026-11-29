import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here
    mean = np.mean(data, axis = 0)
    std = np.std(data, axis = 0)
    constant = np.max(data, axis=0) == np.min(data, axis=0)
    std = np.where(constant, 1, std)
    standardized_data = np.round((data - mean) / std, 4) 

    min_val = np.min(data, axis = 0)
    max_val = np.max(data, axis = 0)
    value_range = max_val - min_val
    value_range = np.where(value_range == 0, 1, value_range)
    normalized_data = np.round((data - min_val) / value_range, 4)

    return standardized_data, normalized_data