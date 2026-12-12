import numpy as np
import re

with open ("day12.txt") as f:
    lines = f.readlines()

rooms = {}
name = None
room_id = 0
while True:
    m = re.match("Room \"(.*)\"", lines[room_id])
    if m is None:
        break
    name = m.group(1)
    grids = [[], []]
    i = 0
    for line in lines[room_id + 2:]:
        if i == 2:
            break
        if line.strip() == "":
            i += 1
        else:
            grids[i].append(list(line.strip()))
    rooms[name] = np.array(grids[0]), np.array(grids[1])
    room_id += 5 + len(grids[0]) + len(grids[1])

# Confirm that we can enter and leave any room
left_escape_row = [np.argmax(grid[1][:, 0] == ".") for grid in rooms.values()]
right_escape_row = [np.argmax(grid[1][:, 0] == ".") for grid in rooms.values()]
top_escape_col = [np.argmax(grid[1][0] == ".") for grid in rooms.values()]
bottom_escape_col = [np.argmax(grid[1][-1] == ".") for grid in rooms.values()]
assert len(set(left_escape_row)) == 1
assert len(set(top_escape_col)) == 1
assert set(left_escape_row) == set(right_escape_row)
assert set(top_escape_col) == set(bottom_escape_col)


# Strategy: path find from each edge to any other per room
# Use this to find distance between nodes at one level
# Then path find again
# Rinse and repeat

inf = float('inf')
# from, to, horizontal
# 4 (first edge) * 3 (second edge) / 2 (double counting) == 6
sides = {"R", "L", "U", "D"}
edges = {}
for side in sides:
    for other_side in sides:
        if side == other_side:
            continue
        edges[".", side, other_side] = 1
        edges["#", side, other_side] = inf

nodes = rooms.keys()

directions = {
    "L": (0, -1),
    "U": (-1, 0),
    "D": (1, 0),
    "R": (0, 1),
}
opposites = {
    "L": "R",
    "U": "D",
    "D": "U",
    "R": "L",
}
for recursion_level in range(10):
    distances = {}
    for room, layouts in rooms.items():
        if recursion_level == 0:
            layout = layouts[1]
        else:
            layout = layouts[0]
        side_positions = {
            "L": (layout.shape[0] // 2, 0),
            "U": (0, layout.shape[1] // 2),
            "D": (layout.shape[0] - 1, layout.shape[1] // 2),
            "R": (layout.shape[0] // 2, layout.shape[1] - 1),
        }
        for side in sides:
            first_loc = side_positions[side]
            to_consider = {(first_loc, side): 0}
            distance_map = {}
            while len(to_consider) > 0:
                min_key = min(to_consider.keys(), key=lambda k: to_consider[k])
                current_path_length = to_consider.pop(min_key)
                if min_key in distance_map and distance_map[min_key] <= current_path_length:
                    continue
                distance_map[min_key] = current_path_length
                current_loc, current_side = min_key
                this_node = layout[current_loc]
                for other_side in sides:
                    if other_side == current_side:
                        continue
                    new_path_length = current_path_length + edges[this_node, current_side, other_side]
                    if new_path_length < inf:
                        di, dj = directions[other_side]
                        new_loc = current_loc[0] + di, current_loc[1] + dj
                        if new_loc[0] < 0 or new_loc[1] < 0 or new_loc[0] >= layout.shape[0] or new_loc[1] >= layout.shape[1]:
                            # Just cross the node - don't go to the next one
                            to_consider[current_loc, other_side] = new_path_length
                        else:
                            new_side = opposites[other_side]
                            to_consider[new_loc, new_side] = new_path_length
            for other_side in sides:
                if side == other_side:
                    continue
                distances[room, side, other_side] = distance_map.get((side_positions[other_side], other_side), inf)
    edges = distances.copy()
    print(recursion_level, distances["T", "L", "R"] - 1)
