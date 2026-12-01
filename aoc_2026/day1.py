from collections import defaultdict

with open("day1.txt") as f:
    lines = f.read().splitlines()

occurences = defaultdict(int)
for key in lines:
    occurences[int(key)] += 1

s = sorted(occurences.items(), reverse=True, key=lambda x: x[1])
for v in ([x[0] for x in s[:3]], [x[0] for x in s[-3:]]):
    i = 1
    for x in v:
        i *= x
    print(i)
