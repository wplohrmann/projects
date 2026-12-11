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


def get_cost(grid):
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
        cost_1 += distances[i, j]
    final_path = []
    current_rows = r_rows.copy()
    current_cols = r_cols.copy()
    def get_score(move):
        new_lens = []
        for i, x in enumerate(correct_paths):
            if len(x) > 0 and move == x[0]:
                new_lens.append(len(x) - 1)
            else:
                current_row = current_rows[i]
                current_col = current_cols[i]
                direction = char_to_direction[move]
                if grid[current_row+direction[0], current_col+direction[1]] == "#":
                    new_lens.append(len(x))
                else:
                    new_lens.append(len(x) + 1)
        return max(new_lens)

    def do_move(move):
        final_path.append(move)
        new_remaining_paths = []
        for i, x in enumerate(correct_paths):
            current_row = current_rows[i]
            current_col = current_cols[i]
            direction = char_to_direction[move]
            can_move = True
            if len(x) > 0 and x[0] == move:
                new_remaining_paths.append(x[1:])
            else:
                if grid[current_row+direction[0], current_col+direction[1]] != "#":
                    new_remaining_paths.append(opposites[move] + x)
                    can_move = False
                else:
                    new_remaining_paths.append(x)
            if can_move:
                current_rows[i] += direction[0]
                current_cols[i] += direction[0]
        return new_remaining_paths


    while not all(len(x) == 0 for x in correct_paths):
        next_chars = [x[0] for x in correct_paths if len(x) > 0]
        possibilities = set(next_chars)
        best_move = None
        min_cost = np.inf
        for next_move in possibilities:
            move_cost = get_score(next_move)
            if move_cost < min_cost:
                min_cost = move_cost
                best_move = next_move
        correct_paths = do_move(best_move)
    return cost_1, cost_2
    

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
for grid in grids:
    costs = get_cost(grid)
    cost_1 *= costs[0]
    cost_2 *= costs[1]

print(int(cost_1))
print(int(cost_2))
