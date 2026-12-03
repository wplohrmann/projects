import numpy as np
with open("day3.txt") as f:
    tmap_s = f.readlines()

tmap =  np.zeros((len(tmap_s), len(tmap_s[0])))
for i, line in enumerate(tmap_s):
    for j, c in enumerate(line):
        if c == "#":
            tmap[i, j] = True

# Part 1
num_squares = 0
for i_0 in range(tmap.shape[0]):
    for i_1 in range(i_0+1, tmap.shape[0]):
        for j_0 in range(tmap.shape[1]):
            for j_1 in range(j_0 + 1, tmap.shape[1]):
                if i_1 - i_0 != j_1 - j_0:
                    continue
                if tmap[i_0, j_0] and tmap[i_0, j_1] and tmap[i_1, j_0] and tmap[i_1, j_1]:
                    num_squares += 1
print(num_squares)

# Part 2
num_squares = 0
for i_0 in range(tmap.shape[0]):
    for j_0 in range(tmap.shape[1]):
        if not tmap[i_0, j_0]:
            continue
        for i_1 in range(i_0, tmap.shape[0]):
            for j_1 in range(j_0+1, tmap.shape[1]):
                dx = j_1 - j_0
                dy = i_1 - i_0
                if not tmap[i_1, j_1]: #
                    continue
                if i_0+dx >= tmap.shape[0] or j_0-dy < 0 or not tmap[i_0+dx, j_0-dy]:
                    continue
                if i_0+dx+dy >= tmap.shape[0] or j_0+dx-dy < 0 or not tmap[i_0+dx+dy, j_0+dx-dy]:
                    continue
                num_squares += 1
print(num_squares)
