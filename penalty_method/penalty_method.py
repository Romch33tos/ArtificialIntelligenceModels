def objective(x):
  return x[0] ** 2 + x[1] ** 2

def equality_constraint(x):
  return x[0] - 1.0

def inequality_constraint(x):
  return x[0] + x[1] - 2.0
