from collections import defaultdict
from dataclasses import dataclass
with open("day7.txt") as f:
    lines = f.readlines()

@dataclass
class At:
    x: int
    y: int
    used: bool = False

@dataclass
class Between:
    id_1: str
    id_2: str
    used: bool = False

@dataclass
class From:
    id: str
    dx: int
    dy: int
    used: bool = False


instructions = []
for line in lines:
    words = line.split()
    if "at" in line:
        coords = words[-1].split(",")
        instructions.append((words[0], At(int(coords[0]), int(coords[1]))))
    if "from" in line:
        coords = words[2].split(",")
        instructions.append((words[0], From(words[-1], int(coords[0]), int(coords[1]))))
    if "between" in line:
        instructions.append((words[0], Between(words[-1], words[-3])))

@dataclass(frozen=True)
class Outside:
    id: str
@dataclass(frozen=True)
class Inside:
    id: str


while True:
    betweens = defaultdict(set)
    for id, instr in instructions:
        if isinstance(instr, Between):
            outside = sorted([instr.id_1, instr.id_2])
            betweens[Inside(id), Outside(outside[1])].add(outside[0])
            betweens[Inside(id), Outside(outside[0])].add(outside[1])
            betweens[Outside(outside[0]), Outside(outside[1])].add(id)
            betweens[Outside(outside[1]), Outside(outside[0])].add(id)
    betweens = {k:vs for k,vs in betweens.items() if len(vs) > 1}
    if len(betweens) == 0:
        break
    remap = {}
    for dup in betweens.values():
        first_val = dup.pop()
        for other in dup:
            remap[other] = first_val

    for i, (id, instr) in enumerate(instructions):
        if id in remap:
            new_id = remap[id]
        else:
            new_id = id
        if isinstance(instr, Between):
            if instr.id_1 in remap:
                instr.id_1 = remap[instr.id_1]
            if instr.id_2 in remap:
                instr.id_2 = remap[instr.id_2]
        if isinstance(instr, From):
            if instr.id in remap:
                instr.id = remap[instr.id]
        instructions[i] = (new_id, instr)


locs = {}
num_iters = 0
while ("SHOVEL" not in locs or "X" not in locs) and len(instructions) > 0:
    len_locs = len(locs)
    for id, instr in instructions.copy():
        if isinstance(instr, At):
            locs[id] = instr.x, instr.y
            instr.used = True
        if isinstance(instr, Between):
            if instr.id_1 in locs and instr.id_2 in locs:
                loc_1 = locs[instr.id_1]
                loc_2 = locs[instr.id_2]
                locs[id] = ((loc_1[0] + loc_2[0]) / 2, (loc_1[1] + loc_2[1]) / 2)
                instr.used = True
            elif id in locs:
                loc = locs[id]
                if instr.id_1 in locs:
                    loc_1 = locs[instr.id_1]
                    locs[instr.id_2] = (2 * loc[0] - loc_1[0], 2 * loc[1] - loc_1[1])
                    instr.used = True
                elif instr.id_2 in locs:
                    loc_2 = locs[instr.id_2]
                    locs[instr.id_1] = (loc[0] - (loc_2[0] - loc[0]), loc[1] - (loc_2[1] - loc[1]))
                    instr.used = True
        if isinstance(instr, From):
            if instr.id in locs:
                loc = locs[instr.id]
                locs[id] = (loc[0] + instr.dx, loc[1] + instr.dy)
                instr.used = True
            elif id in locs:
                loc = locs[id]
                locs[instr.id] = (loc[0] - instr.dx, loc[1] - instr.dy)
                instr.used = True
    if len(locs) == len_locs:
        num_iters += 1
        if num_iters > 10:
            break
    else:
        num_iters = 0

print(locs['SHOVEL'])
if "X" in locs:
    print(locs['X'])

for id, instr in sorted(instructions, key=lambda x: x[0]):
    if instr.used:
        continue
    print(id, instr)
