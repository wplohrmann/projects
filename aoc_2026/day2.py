from collections import defaultdict

with open("day2.txt") as f:
    lines = f.read()

chars = "roygbv"
l = 0
curr = "r"
chars_count = defaultdict(int)
for c in lines:
    if c not in chars:
        continue
    chars_count[c] += 1
    curr_index = chars.index(curr)
    next_index = chars.index(c)
    if next_index > curr_index:
        l += next_index - curr_index
    else:
        l += 6 - (curr_index - next_index)
    curr = c

print(l)

l = 0
curr = "r"
while True:
    if sum(chars_count.values()) <= 0:
        break
    for target in "r" + chars[::-1][:-1]:
        if chars_count[target] > 0:
            chars_count[target] -= 1
            curr_index = chars.index(curr)
            next_index = chars.index(target)
            if next_index > curr_index:
                l += next_index - curr_index
            else:
                l += 6 - (curr_index - next_index)
            curr = target
            break
print(l)
