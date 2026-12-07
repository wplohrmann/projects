from pulp import LpProblem, value, LpInteger
from collections import defaultdict

with open("day6.txt") as f:
    lines = f.readlines()

conns = defaultdict(set)
for line in lines:
    from_, tos = line.split("-")
    for to in tos.split(","):
        conns[int(from_)].add(int(to))
        conns[int(to)].add(int(from_))

conns = dict(conns)

problem = LpProblem()

variables = {}
def add_var(id):
    x = f"var_{id}_x"
    y = f"var_{id}_y"
    if x not in variables:
        variables[x] = problem.add_variable(x)
        variables[y] = problem.add_variable(y)
    return variables[x], variables[y]

constr = set()
for from_, tos in conns.items():
    x, y = add_var(from_)
    for to in tos:
        key = (from_, to)
        if key in constr:
            breakpoint()
        constr.add(key)
        x_to, y_to = add_var(to)
        dx_pos = problem.add_variable(f"var_{from_}_{to}_dx_pos", lowBound=0, upBound=1, cat=LpInteger)
        dx_neg = problem.add_variable(f"var_{from_}_{to}_dx_neg", lowBound=0, upBound=1, cat=LpInteger)
        dy_pos = problem.add_variable(f"var_{from_}_{to}_dy_pos", lowBound=0, upBound=1, cat=LpInteger)
        dy_neg = problem.add_variable(f"var_{from_}_{to}_dy_neg", lowBound=0, upBound=1, cat=LpInteger)
        problem += x - x_to == dx_pos - dx_neg
        problem += y - y_to == dy_pos - dy_neg
        problem += dx_pos + dx_neg + dy_pos + dy_neg == 1

x_1, y_1 = add_var(1)
problem += x_1 == 47
problem += y_1 == 30

x_2, y_2 = add_var(2)
problem += x_2 == 29
problem += y_2 == 59

x_3, y_3 = add_var(3)
problem += x_3 == 56
problem += y_3 == 35

sol = problem.solve()

x_2026, y_2026 = add_var(2026)
print(value(x_2026), value(y_2026))





