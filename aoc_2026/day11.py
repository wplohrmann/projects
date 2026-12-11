import re
from dataclasses import dataclass
from typing import Optional


with open("day11.txt") as f:
    lines = f.readlines()

inf = float("inf")

@dataclass(frozen=True)
class Range:
    low: int
    high: int
    def __post_init__(self):
        if self.high < self.low:
            breakpoint()

    def less_than(self, value: int, or_equal: bool = False) -> Optional[Range]:
        low = self.low
        high = min(self.high, value - (0 if or_equal else 1))
        if low > high:
            return None
        else:
            return Range(low, high)
    def greater_than(self, value: int, or_equal: bool = False) -> Optional[Range]:
        low = max(self.low, value + (0 if or_equal else 1))
        high = self.high
        if low > high:
            return None
        else:
            return Range(low, high)


    def union(self, other: Range) -> Optional[Range]:
        if other.low > self.high + 1 or self.low > other.high + 1:
            return None
        else:
            return Range(min(self.low, other.low), max(self.high, other.high))
    def size(self) -> int:
        return self.high - self.low + 1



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

    def invert(self, goal: Range) -> list[Range]:
        x_low = goal.low - self.val
        x_high = goal.high - self.val
        possible_vals = []
        r = Range(x_low, x_high)
        if self.less_than:
            possible_vals.append(r.less_than(self.less_than))
            possible_vals.append(goal.greater_than(self.less_than, or_equal=True))
        elif self.greater_than:
            possible_vals.append(r.greater_than(self.greater_than))
            possible_vals.append(goal.less_than(self.greater_than, or_equal=True))
        else:
            possible_vals.append(r)

        return [x for x in possible_vals if x is not None]




@dataclass
class Sub:
    val: int
    less_than: Optional[int]
    greater_than: Optional[int]

    def run(self, acc: int) -> int:
        if self.less_than is not None and acc >= self.less_than:
            return acc
        elif self.greater_than is not None and acc <= self.greater_than:
            return acc
        return self.val - acc

    def invert(self, goal: Range) -> list[Range]:
        x_high = self.val - goal.low
        x_low = self.val - goal.high
        possible_vals = []
        r = Range(x_low, x_high)
        if self.less_than:
            possible_vals.append(r.less_than(self.less_than))
            possible_vals.append(goal.greater_than(self.less_than, or_equal=True))
        elif self.greater_than:
            possible_vals.append(r.greater_than(self.greater_than))
            possible_vals.append(goal.less_than(self.greater_than, or_equal=True))
        else:
            possible_vals.append(r)

        return [x for x in possible_vals if x is not None]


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

assert len(instructions) == len(lines)
def run_all(x):
    for i in instructions:
        x = i.run(x)
    return x

print()
print(run_all(2026))

def merge(goals: set[Range]) -> set[Range]:
    to_consider = goals.copy()
    new_goals = set()
    while len(to_consider):
        goal = to_consider.pop()
        to_delete = set()
        for other in to_consider:
            union = goal.union(other)
            if union is not None:
                to_delete.add(other)
                goal = union
        to_consider -= to_delete
        new_goals.add(goal)

    return new_goals


            


goals = {Range(2026, 2026)}
for j, i in enumerate(instructions[::-1]):
    print(j / len(instructions), len(goals))
    new_goals = set()
    for goal in goals:
        new_goals.update(i.invert(goal))
    goals = merge(new_goals)

total_size = sum(goal.size() for goal in goals)
print(total_size)
