from bisect import bisect_left
from copy import deepcopy
import numpy as np
from itertools import count
from scipy.optimize import linear_sum_assignment
np.set_printoptions(linewidth=200)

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

def do_move(move: str, current_rows: np.ndarray, current_cols: np.ndarray, grid: np.ndarray, final_path: str):
    final_path = final_path + move
    current_rows = current_rows.copy()
    current_cols = current_cols.copy()
    for i in range(len(current_cols)):
        current_row = current_rows[i]
        current_col = current_cols[i]
        direction = char_to_direction[move]
        if grid[current_row+direction[0], current_col+direction[1]] != "#":
            current_rows[i] += direction[0]
            current_cols[i] += direction[1]
    return final_path, current_rows, current_cols

def get_key(rows, cols):
    return frozenset([(i, j) for i, j in zip(rows, cols)])

def reverse_path(path):
    return "".join([opposites[c] for c in path[::-1]])

class PriorityQueue:
    def __init__(self, common_distance_map):
        self.vals = []
        self.scores = []
        self.common_distance_map = common_distance_map
    def insert(self, value):
        score = self.score(value)
        i = bisect_left(self.scores, score)
        self.vals.insert(i, value)
        self.scores.insert(i, score)
    def pop(self):
        value = self.vals.pop(0)
        self.scores.pop(0)
        return value
    def score(self, value):
        final_path, current_rows, current_cols = value
        biggest = self.common_distance_map[current_rows, current_cols].max()
        return len(final_path) + biggest

def get_cost(grid, grid_id):
    s_rows, s_cols = np.where(grid == "S")
    r_rows, r_cols = np.where(grid == "@")
    n_robots = len(r_rows)
    assert n_robots == len(s_rows) # Same robots and shelters
    distances = np.zeros((n_robots, n_robots))
    common_distance_map = np.ones(grid.shape) * np.inf
    for i, s_row, s_col in zip(count(), s_rows, s_cols):
        distance_map = get_distance(s_row, s_col, grid)
        for j, r_row, r_col in zip(count(), r_rows, r_cols):
            distances[i, j] = distance_map[r_row, r_col]
            common_distance_map = np.minimum(common_distance_map, distance_map)

    assignment = linear_sum_assignment(distances)
    cost_1 = 0
    for i, j in zip(*assignment):
        cost_1 += int(distances[i, j])

    goal = get_key(s_rows, s_cols)
    to_consider = PriorityQueue(common_distance_map)
    to_consider.insert(("", r_rows, r_cols))
    optimum = None
    visited = {}
    least = np.inf
    while len(to_consider.vals) > 0:
        final_path, current_rows, current_cols = to_consider.pop()
        maybe_least = common_distance_map[current_rows, current_cols].max()
        if maybe_least < least:
            print(maybe_least)
            least = maybe_least

        for next_move in ["R", "L", "D", "U"]:
            new_final_path, new_rows, new_cols = do_move(next_move, current_rows, current_cols, grid, final_path)
            new_key = get_key(new_rows, new_cols)
            new_score = len(new_final_path)#to_consider.score((final_path, current_rows, current_cols))
            if new_key in visited and visited[new_key] <= new_score:
                continue
            visited[new_key] = new_score
            to_consider.insert((new_final_path, new_rows, new_cols))
            if new_key == goal:
                if optimum is None or len(new_final_path) < optimum:
                    optimum = len(new_final_path)
        if optimum is not None and to_consider.scores[0] >= optimum:
            break
    assert optimum is not None
    return cost_1, optimum
    

def get_distance(r_row, r_col, grid):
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
            
    return distances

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
