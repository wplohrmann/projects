import re
from dataclasses import dataclass
from typing import Optional


with open("day11.txt") as f:
    lines = f.readlines()

@dataclass
class Add:
    val: int
    less_than: Optional[int]
    greater_than: Optional[int]

    def run(self, acc):
        if self.less_than is not None and acc >= self.less_than:
            return acc
        elif self.greater_than is not None and acc <= self.greater_than:
            return acc
        return acc + self.val




@dataclass
class Sub:
    val: int
    less_than: Optional[int]
    greater_than: Optional[int]

    def run(self, acc):
        if self.less_than is not None and acc >= self.less_than:
            return acc
        elif self.greater_than is not None and acc <= self.greater_than:
            return acc
        return self.val - acc

instructions = []
for line in lines:
    if (m := re.match(r"acc = acc \+ (\-?\d+)( if acc [\<\>] (\-?\d+))?", line)) is not None:
        val = int(m.group(1))
        if m.group(2) is not None:
            if "<" in m.group(2):
                instructions.append(Add(val, less_than=int(m.group(3)), greater_than=None))
            elif ">" in m.group(2):
                instructions.append(Add(val, less_than=None, greater_than=int(m.group(3))))
            else:
                breakpoint()
                assert False
        else:
            instructions.append(Add(val, None, None))
    elif (m := re.match(r"acc = (\-?\d+) \- acc( if acc [\<\>] (\-?\d+))?", line)) is not None:
        val = int(m.group(1))
        if m.group(2) is not None:
            if "<" in m.group(2):
                instructions.append(Sub(val, less_than=int(m.group(3)), greater_than=None))
            elif ">" in m.group(2):
                instructions.append(Sub(val, less_than=None, greater_than=int(m.group(3))))
            else:
                breakpoint()
                assert False
        else:
            instructions.append(Sub(val, None, None))
    else:
        breakpoint()

x = 2026
assert len(instructions) == len(lines)
for i in instructions:
    print(i)
    x = i.run(x)
print()
print(x)
