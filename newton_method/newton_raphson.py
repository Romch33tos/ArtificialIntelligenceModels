import time
import numpy as np
from scipy.optimize import approx_fprime, minimize_scalar


def objective_function(point):
    return 4.0 * (point[0] - 5.0) ** 2 + (point[1] - 6.0) ** 2


# Расчет градиента по готовой функции библиотеки scipy
def compute_gradient(func, point, step=1e-8):
    return approx_fprime(point, func, step)


def compute_hessian(func, point, step=1e-5):
    dimension = len(point)
    hessian = np.zeros((dimension, dimension))
    for i in range(dimension):
        point_forward = point.copy()
        point_backward = point.copy()
        point_forward[i] += step
        point_backward[i] -= step
        grad_forward = compute_gradient(func, point_forward)
        grad_backward = compute_gradient(func, point_backward)
        hessian[i, :] = (grad_forward - grad_backward) / (2.0 * step)
    # симметризация матрицы для избежания ошибки вывода
    return 0.5 * (hessian + hessian.T)


# проверка на положительную определенность
def is_positive_definite(matrix):
    if not np.allclose(matrix, matrix.T, atol=1e-8):
        return False
    try:
        np.linalg.cholesky(matrix)
        return True
    except np.linalg.LinAlgError:
        return False


# Одномерную минимизацию проводим с помощью готовой функции
def line_search(func, point, direction):
    phi = lambda t: func(point + t * direction)
    result = minimize_scalar(
        phi,
        bounds=(0.0, 1.0),
        method='bounded',
        options={'xatol': 1e-10}
    )
    return result.x


def newton_method(func, initial_point, eps1=1e-6, eps2=1e-6, max_iterations=100):
    current_point = np.array(initial_point, dtype=float)

    k = 0
    prev_condition_met = False

    while True:
        gradient = compute_gradient(func, current_point)

        if np.linalg.norm(gradient) <= eps1:
            return current_point, func(current_point), k

        if k >= max_iterations:
            return current_point, func(current_point), k
        hessian = compute_hessian(func, current_point)

        if is_positive_definite(hessian):
            direction = -np.linalg.solve(hessian, gradient)
        else:
            direction = -gradient

        step_size = line_search(func, current_point, direction)
        next_point = current_point + step_size * direction

        step_diff = np.linalg.norm(next_point - current_point)
        func_diff = abs(func(next_point) - func(current_point))
        current_condition_met = (step_diff < eps2) and (func_diff < eps2)

        if current_condition_met and prev_condition_met:
            return next_point, func(next_point), k

        prev_condition_met = current_condition_met
        current_point = next_point

        k += 1

if __name__ == "__main__":
    start_point = [0.0, 0.0]
    precision_eps1 = 1e-6
    precision_eps2 = 1e-6
    max_iter = 100

    start_time = time.perf_counter()
    optimal_point, optimal_value, total_iterations = newton_method(
        objective_function,
        start_point,
        eps1=precision_eps1,
        eps2=precision_eps2,
        max_iterations=max_iter
    )
    elapsed_time = time.perf_counter() - start_time

    print("x* =", optimal_point)
    print("f(x*) =", optimal_value)
    print("Количество итераций:", total_iterations)
    print(f"Время выполнения: {elapsed_time:.6f} сек.")
