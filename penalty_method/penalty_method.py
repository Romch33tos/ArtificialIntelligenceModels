import time
from scipy.optimize import minimize


def objective(x):
  return x[0] ** 2 + x[1] ** 2


def equality_constraint(x):
  return x[0] - 1.0


def inequality_constraint(x):
  return x[0] + x[1] - 2.0


def penalty_value(x, equality_functions, inequality_functions):
  equality_sum = sum(fn(x) ** 2 for fn in equality_functions)
  inequality_sum = sum(max(0.0, fn(x)) ** 2 for fn in inequality_functions)
  return equality_sum + inequality_sum


def augmented_function(x, r, objective_fn, equality_functions, inequality_functions):
  return objective_fn(x) + (r / 2.0) * penalty_value(x, equality_functions, inequality_functions)


def solve_penalty_method(
  objective_fn,
  equality_functions,
  inequality_functions,
  initial_point,
  initial_penalty,
  penalty_multiplier,
  tolerance,
  max_external_iterations=100
):
  current_point = list(initial_point)
  current_penalty = initial_penalty
  external_iterations = 0
  final_penalty_value = 0.0
  history = []

  while external_iterations < max_external_iterations:
    def augmented(x):
      return augmented_function(
        x, current_penalty, objective_fn, equality_functions, inequality_functions
      )

    result = minimize(
      augmented,
      current_point,
      method="Nelder-Mead",
      options={"xatol": 1e-8, "fatol": 1e-8, "maxiter": 5000}
    )

    if not result.success and result.x is None:
      break

    current_point = result.x
    final_penalty_value = (current_penalty / 2.0) * penalty_value(
      current_point, equality_functions, inequality_functions
    )

    history.append({
      "iter": external_iterations,
      "r": current_penalty,
      "x1": current_point[0],
      "x2": current_point[1],
      "f": objective_fn(current_point),
      "P": final_penalty_value,
    })

    if final_penalty_value <= tolerance:
      break

    current_penalty *= penalty_multiplier
    external_iterations += 1

  return {
    "point": current_point,
    "objective_value": objective_fn(current_point),
    "penalty_value": final_penalty_value,
    "iterations": external_iterations,
    "history": history,
  }


def print_iteration_table(history):
  print()
  print("  ХОД ИТЕРАЦИЙ")
  print("  " + "-" * 84)
  print(f"  {'k':>3} | {'r':>10} | {'x1':>12} | {'x2':>12} | {'f(x)':>12} | {'P(x,r)':>12}")
  print("  " + "-" * 84)
  for row in history:
    print(
      f"  {row['iter']:>3} | {row['r']:>10.3e} | {row['x1']:>12.6f} | "
      f"{row['x2']:>12.6f} | {row['f']:>12.6f} | {row['P']:>12.3e}"
    )
  print("  " + "-" * 84)


def print_report(result, elapsed_time):
  line = "=" * 60
  print()
  print(line)
  print("  РЕЗУЛЬТАТ МЕТОДА ШТРАФОВ")
  print(line)
  print(f"  Найденная точка минимума : x* = ({result['point'][0]:.6f}, {result['point'][1]:.6f})")
  print(f"  Значение целевой функции : f(x*) = {result['objective_value']:.10f}")
  print(f"  Значение штрафной функции: P(x*) = {result['penalty_value']:.3e}")
  print(f"  Количество итераций      : {result['iterations']}")
  print(f"  Затраченное время        : {elapsed_time:.6f} с")
  print(line)


def main():
  target_function = objective
  equality_constraints = [equality_constraint]
  inequality_constraints = [inequality_constraint]
  initial_point = [0.0, 0.0]
  initial_penalty = 1.0
  penalty_multiplier = 10.0
  tolerance = 1e-6

  start_time = time.perf_counter()
  result = solve_penalty_method(
    target_function,
    equality_constraints,
    inequality_constraints,
    initial_point,
    initial_penalty,
    penalty_multiplier,
    tolerance,
  )
  elapsed_time = time.perf_counter() - start_time

  print_iteration_table(result["history"])
  print_report(result, elapsed_time)


if __name__ == "__main__":
  main()
