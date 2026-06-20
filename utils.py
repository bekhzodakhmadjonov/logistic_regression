import numpy as np
import pandas as pd

def load_data(filename):
    data = np.loadtxt(filename, skiprows=1)
    X = data[:, :2]
    y = data[:, 2]
    return X, y, data

