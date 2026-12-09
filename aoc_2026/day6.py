from copy import deepcopy
from math import sqrt
import numpy as np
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
side_length = int(sqrt(len(set(conns.keys()))))
num_neighbours = defaultdict(int)
for from_, tos in conns.items():
    num_neighbours[len(tos)] += 1
assert num_neighbours[2] == 4
assert num_neighbours[3] == 4 * (side_length - 2)
assert num_neighbours[4] == (side_length - 2)**2


grid = {}
corner = [k for k,v in conns.items() if len(v) == 2][0]
grid[corner] = (0, 0)
next_nodes = list(conns[corner])
grid[next_nodes[0]] = (0, 1)
grid[next_nodes[1]] = (1, 0)
inverse_grid=  {v:k for k,v in grid.items()}

frontier = conns[corner].copy()

def display_grid(grid):
    s = ""
    inverse_grid=  {v:k for k,v in grid.items()}
    for i in range(side_length):
        for j in range(side_length):
            maybe_node = inverse_grid.get((i, j), 0)
            s += str(maybe_node)
            if j < side_length - 1:
                s += "--"
        s += "\n"
        if i < side_length - 1:
            for j in range(side_length):
                s += "|"
                if j < side_length - 1:
                    s += "  "
            s += "\n"
    print(s)

while len(frontier) > 0:
    candidate_spaces = defaultdict(lambda: {(i, j) for i in range(side_length) for j in range(side_length)})
    to_remove = set()
    for node in frontier:
        # Try to place a node
        tos = conns[node]
        loc = grid[node]
        any_to_place = False
        for to in tos:
            if to in grid:
                continue # Already placed
            any_to_place = True
            empty_slots = set()
            for i, j in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                i = loc[0] + i
                j = loc[1] + j
                # Inside grid and nothing already there
                if i >= 0 and i < side_length and j >= 0 and j < side_length and (i, j) not in inverse_grid:
                    empty_slots.add((i, j))
            candidate_spaces[to] = candidate_spaces[to].intersection(empty_slots)
        if not any_to_place:
            to_remove.add(node)
    frontier -= to_remove
    for candidate, possible_locs in candidate_spaces.items():
        assert len(possible_locs) > 0
        if len(possible_locs) == 1:
            loc = possible_locs.pop()
            grid[candidate] = loc
            inverse_grid[loc] = candidate
            frontier.add(candidate)

display_grid(grid)
print()
print()
print("Middle:", inverse_grid[side_length // 2, side_length // 2])

known_coords = {1: (47, 30), 2: (29, 59), 3: (56,35)}

for flip_xy in [True, False]:
    for flip_x in [True, False]:
        for flip_y in [True, False]:
            transformed = {}
            for node, (i, j) in grid.items():
                if flip_x:
                    j = side_length - j - 1
                if flip_y:
                    i = side_length - i - 1

                if flip_xy:
                    i, j = j, i
                transformed[node] = (i, j)

            loc_1 = transformed[1]
            di = known_coords[1][0] - loc_1[0]
            dj = known_coords[1][1] - loc_1[1]
            shifted = {k: (v[0]+di, v[1]+dj) for k, v in transformed.items()}
            if shifted[2] == known_coords[2] and shifted[3] == known_coords[3]:
                print(shifted[2026])


