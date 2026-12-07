from collections import defaultdict
from pulp import LpProblem, value
from dataclasses import dataclass
with open("day7.txt") as f:
    lines = f.readlines()

@dataclass
class At:
    x: int
    y: int
    used: bool = False

@dataclass
class Between:
    id_1: str
    id_2: str
    used: bool = False

@dataclass
class From:
    id: str
    dx: int
    dy: int
    used: bool = False


instructions = []
for line in lines:
    words = line.split()
    if "at" in line:
        coords = words[-1].split(",")
        instructions.append((words[0], At(int(coords[0]), int(coords[1]))))
    if "from" in line:
        coords = words[2].split(",")
        instructions.append((words[0], From(words[-1], int(coords[0]), int(coords[1]))))
    if "between" in line:
        instructions.append((words[0], Between(words[-1], words[-3])))

problem = LpProblem()
variables = {}
def add_var(id):
    if id + "_x" not in variables:
        variables[id + "_x"] = problem.add_variable(id + "_x")
        variables[id + "_y"] = problem.add_variable(id + "_y")
for id, instr in instructions:
    add_var(id)
    if isinstance(instr, At):
        problem += variables[id + "_x"] == instr.x
        problem += variables[id + "_y"] == instr.y
    if isinstance(instr, From):
        add_var(instr.id)
        problem += variables[id + "_x"]  == variables[instr.id + "_x"] + instr.dx
        problem += variables[id + "_y"] == variables[instr.id + "_y"] + instr.dy
    if isinstance(instr, Between):
        add_var(instr.id_1)
        add_var(instr.id_2)
        problem += variables[id + "_x"] == (variables[instr.id_1 + "_x"] + variables[instr.id_2 + "_x"]) / 2
        problem += variables[id + "_y"] == (variables[instr.id_1 + "_y"] + variables[instr.id_2 + "_y"]) / 2

sol = problem.solve()
print()
print()
print()
print(f"{int(value(variables['SHOVEL_x']))},{int(value(variables['SHOVEL_y']))}")
print(f"{int(value(variables['X_x']))},{int(value(variables['X_y']))}")
