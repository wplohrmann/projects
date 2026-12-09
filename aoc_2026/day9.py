from collections import defaultdict
import numpy as np

with open("day9.txt") as f:
    lines = f.readlines()

# up down right left
symbols = {
        "#": np.array([0, 0, 0, 0]), 
        "|": np.array([1, 1, 0, 0]), 
        "-": np.array([0, 0, 1, 1]), 
        "F": np.array([0, 1, 1, 0]), 
        "7": np.array([0, 1, 0, 1]), 
        "L": np.array([1, 0, 1, 0]), 
        "J": np.array([1, 0, 0, 1])
}
grid = np.zeros((len(lines), len(lines[0].strip())), dtype=str)
for i, line in enumerate(lines):
    grid[i] = list(line.strip())

def colour_grid(grid):
    colours = np.zeros((grid.shape[0], grid.shape[1]))
    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            colours[i, j] = i * grid.shape[1] + j
    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            maybe_neighbours = symbols.get(grid[i, j])
            if maybe_neighbours is not None:
                for k in range(4):
                    if not maybe_neighbours[k]:
                        continue
                    if k == 0:
                        key = (i-1, j)
                    if k == 1:
                        key = (i+1, j)
                    if k == 2:
                        key = (i, j+1)
                    if k == 3:
                        key = (i, j-1)
                    my_colour = colours[i, j]
                    try:
                        their_colour = colours[key]
                    except IndexError:
                        continue
                    min_colour = min(my_colour, their_colour)
                    colours[colours == my_colour] = min_colour
                    colours[colours == their_colour] = min_colour
    return colours


print("Initial:")
print(grid)
num_iters = 0
while True:
    old_grid = grid.copy()
    colours = colour_grid(grid)
    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            c = grid[i, j]
            if c != ".":
                assert c in symbols
                continue
            neighbours = {(i-1, j), (i+1, j), (i, j-1), (i, j+1)}
            possible_neighbours = np.zeros(4)
            for n_i, n_j in neighbours:
                if n_i < 0 or n_j < 0 or n_i >= grid.shape[0] or n_j >= grid.shape[1]:
                    continue
                n_symbol = grid[n_i, n_j]
                if n_symbol == ".":
                    if colours[n_i, n_j] == colours[i, j]:
                        # Cannot form a closed loop except whole grid (break earlier above)
                        continue
                    n_connections = 2 * np.ones(4) # 2 == maybe, 1 = definitely
                else:
                    n_connections = symbols[n_symbol]
                if n_i == i - 1 and n_connections[1]: # up
                    possible_neighbours[0] = n_connections[1]
                if n_i == i + 1 and n_connections[0]: # down
                    possible_neighbours[1] = n_connections[0]
                if n_j == j + 1 and n_connections[3]: # right
                    possible_neighbours[2] = n_connections[3]
                if n_j == j - 1 and n_connections[2]: # left
                    possible_neighbours[3] = n_connections[2]
            if i == 2 and j == 0 and num_iters > 0:
                breakpoint()
            if (possible_neighbours == 1).sum() == 2:
                for char, conns in symbols.items():
                    if (conns == (possible_neighbours == 1)).all():
                        grid[i, j] = char
                        break
                else:
                    assert False
            if (possible_neighbours > 0).sum() == 2:
                for char, conns in symbols.items():
                    if (conns == (possible_neighbours > 0)).all():
                        grid[i, j] = char
                        break
                else:
                    assert False
    if (grid == old_grid).all():
        num_iters += 1
        if num_iters > 10:
            break
    else:
        num_iters = 0

print_times = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
}
def cost(grid):
    total = 0
    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            c = grid[i, j]
            if c in [".", "#"]:
                continue
            base = print_times[c]
            total += base * (1 + i + j * 1000)
    return total
print()
print()
print(grid)
print(cost(grid))
