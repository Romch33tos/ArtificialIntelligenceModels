import time
import numpy as np
from scipy.optimize import approx_fprime, minimize_scalar

def objective_function(point):
    return 4.0 * (point[0] - 5.0) ** 2 + (point[1] - 6.0) ** 2
