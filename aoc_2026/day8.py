from itertools import count

with open("day8.txt") as f:
    lines = f.readlines()

seed = lines[0].split(": ")[-1].strip()
start = int(lines[1].split(": ")[-1])# + 100000000000000
length = int(lines[2].split(": ")[-1])

def extend(s: str, n: int, num_cropped: int):
    start_index = n - 1 - num_cropped
    print(start_index)
    assert start_index >= 0
    return s + s[start_index:start_index + n][::-1]

maybe_password = None

num_cropped = 0
for n in count(1):
    start_index = start - 1 - num_cropped
    assert start_index >= 0
    maybe_password = seed[start_index:start_index+length]
    if len(maybe_password) == length:
        break
    seed = extend(seed, n, num_cropped)
    seed = seed[1:]
    num_cropped += 1

print(maybe_password)

