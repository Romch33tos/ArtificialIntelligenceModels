import time
import numpy as np
from scipy.optimize import approx_fprime, minimize_scalar

def objective_function(point):
    return 4.0 * (point[0] - 5.0) ** 2 + (point[1] - 6.0) ** 2

def compute_gradient(func, point, step=1e-8):
    return approx_fprime(point, func, step)

def compute_hessian(func, point, step=1e-5):
    ...
    return 0.5 * (hessian + hessian.T)

def is_positive_definite(matrix):
    ...

def line_search(func, point, direction):
    ...

def newton_method(func, initial_point, eps1=1e-6, eps2=1e-6, max_iterations=100):
    ...

if __name__ == "__main__":
    ...
