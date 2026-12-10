import numpy as np
from itertools import count, permutations
from scipy.optimize import linear_sum_assignment

with open ("day10.txt") as f:
    lines = f.readlines()

grids = []
grid = []
for line in lines:
    if line == "\n":
        grids.append(grid)
        grid = []
        continue
    grid.append(list(line.strip()))

grids = [np.array(grid) for grid in grids]


def get_cost(grid):
    s_rows, s_cols = np.where(grid == "S")
    r_rows, r_cols = np.where(grid == "@")
    n_robots = len(r_rows)
    assert n_robots == len(s_rows) # Same robots and shelters
    distances = np.zeros((n_robots, n_robots))
    for i, s_row, s_col in zip(count(), s_rows, s_cols):
        for j, r_row, r_col in zip(count(), r_rows, r_cols):
            distances[i, j] = get_distance(s_row, s_col, r_row, r_col, grid)

    assignment = linear_sum_assignment(distances)
    cost = 0
    for i, j in zip(*assignment):
        cost += distances[i, j]
    return cost
    

def get_distance(s_row, s_col, r_row, r_col, grid):
    distances = np.inf * np.ones(grid.shape)
    distances[r_row, r_col] = 0
    paths = {(r_row, r_col): ""}
    visited = {(r_row, r_col)}
    to_consider=  {(r_row, r_col)}
    while len(to_consider):
        i, j = to_consider.pop()
        for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            n_i = i + di
            n_j = j + dj
            if (n_i, n_j) in visited:
                continue
            visited.add((n_i, n_j))
            if grid[n_i, n_j] == '#':
                continue # Cannot move through crystal
            if n_i < 0 or n_j < 0:
                continue
            if n_i >= grid.shape[0] or n_j >= grid.shape[1]:
                continue
            distances[n_i, n_j] = distances[i, j] + 1
            paths[n_i, n_j] = paths[i, j]
            to_consider.add((n_i, n_j))
            
    return distances[s_row, s_col]

cost = 1
for grid in grids:
    cost *= get_cost(grid)

print(int(cost))
