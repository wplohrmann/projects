from copy import deepcopy
import numpy as np
from itertools import count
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
directions = {
    (1, 0): "D",
    (-1, 0): "U",
    (0, 1): "R",
    (0, -1): "L",
}
opposites = {
        "D": "U",
        "U": "D",
        "L": "R",
        "R": "L",
}
char_to_direction = {v:k for k,v in directions.items()}

def display(grid, current_rows, current_cols):
    grid[grid=="@"] = "."
    grid[current_rows, current_cols] = "@"
    for row in grid:
        print("".join(row))

def do_move(move: str, current_rows: np.ndarray, current_cols: np.ndarray, grid: np.ndarray, final_path: str, correct_paths: list[str], do_display=False):
    final_path = final_path + move
    current_rows = current_rows.copy()
    current_cols = current_cols.copy()
    new_correct_paths = []
    for i in range(len(current_cols)):
        current_row = current_rows[i]
        current_col = current_cols[i]
        direction = char_to_direction[move]
        optimal_path = correct_paths[i]
        if grid[current_row+direction[0], current_col+direction[1]] != "#":
            if len(optimal_path) > 0 and move == optimal_path[0]:
                new_correct_paths.append(correct_paths[i][1:])
            else:
                new_correct_paths.append(optimal_path)
            current_rows[i] += direction[0]
            current_cols[i] += direction[1]
        else:
            new_correct_paths.append(optimal_path)
    if do_display:
        print()
        print("Move:", move)
        display(grid, current_rows, current_cols)
        print()
    return final_path, current_rows, current_cols, new_correct_paths

def get_key(rows, cols):
    return frozenset([(i, j) for i, j in zip(rows, cols)])

def reverse_path(path):
    return "".join([opposites[c] for c in path[::-1]])

def get_cost(grid, grid_id):
    s_rows, s_cols = np.where(grid == "S")
    r_rows, r_cols = np.where(grid == "@")
    n_robots = len(r_rows)
    assert n_robots == len(s_rows) # Same robots and shelters
    distances = np.zeros((n_robots, n_robots))
    paths = {}
    for i, s_row, s_col in zip(count(), s_rows, s_cols):
        for j, r_row, r_col in zip(count(), r_rows, r_cols):
            distances[i, j], paths[i, j] = get_distance(s_row, s_col, r_row, r_col, grid)

    assignment = linear_sum_assignment(distances)
    cost_1 = 0
    correct_paths = []
    for i, j in zip(*assignment):
        correct_paths.append(paths[i, j])
        cost_1 += int(distances[i, j])

    goal = get_key(s_rows, s_cols)
    start = get_key(r_rows, r_cols)
    to_consider = {
            start: ("", r_rows, r_cols, correct_paths),
    }
    optimum = None
    visited = {}
    def score(k):
        final_path, current_rows, current_cols, correct_paths = to_consider[k]
        return len(final_path) + max([len(p) for p in correct_paths])
    while len(to_consider) > 0:
        min_key = min(list(to_consider.keys()), key=score)
        final_path, current_rows, current_cols, correct_paths = to_consider[min_key]
        del to_consider[min_key]

        for next_move in ["R", "L", "D", "U"]:
            new_final_path, new_rows, new_cols, new_correct_paths = do_move(next_move, current_rows, current_cols, grid, final_path, correct_paths)
            new_key = get_key(new_rows, new_cols)
            if new_key not in visited: # This state visited before with a final path at most as long as the current one since we always search from the shortest path
                visited[new_key] = new_final_path
                to_consider[new_key] = new_final_path, new_rows, new_cols, new_correct_paths
                if new_key == goal:
                    print(new_final_path)
                    optimum = len(new_final_path)
                    break
        if optimum is not None:
            break
    assert optimum is not None
    return cost_1, optimum
    

def get_distance(s_row, s_col, r_row, r_col, grid):
    distances = np.inf * np.ones(grid.shape)
    distances[r_row, r_col] = 0
    paths = {(r_row, r_col): ""}
    visited = {(r_row, r_col)}
    to_consider=  {(r_row, r_col)}
    while len(to_consider):
        i, j = to_consider.pop()
        for (di, dj), c in directions.items():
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
            paths[n_i, n_j] = paths[i, j] + c
            to_consider.add((n_i, n_j))
            
    return distances[s_row, s_col], paths.get((s_row, s_col))

cost_1 = 1
cost_2 = 1
print("Per grid costs:")
for grid_id, grid in enumerate(grids):
    costs = get_cost(grid, grid_id)
    print(costs)
    cost_1 *= costs[0]
    cost_2 *= costs[1]

print("Whole grid costs")
print(int(cost_1))
print(int(cost_2))
