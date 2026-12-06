import re

with open('day5.txt') as f:
    line = f.read()

s_ops = line.split(" ")

class Append:
    def __init__(self, num):
        self.num = num
    def apply(self, num):
        if num == 0:
            return self.num
        return int(str(num) + str(self.num))

class Mul:
    def __init__(self, num):
        self.num = num
    def apply(self, num):
        return self.num * num

class Div:
    def __init__(self, num):
        self.num = num
    def apply(self, num):
        return num // self.num

class Rep:
    def __init__(self, num, num_2):
        self.num = num
        self.num_2 = num_2
    def apply(self, num):
        return int(str(num).replace(str(self.num), str(self.num_2)))

class Oct:
    def apply(self, num):
        return int(oct(num)[2:])

class Backspace:
    def apply(self, num):
        if num == 0:
            return 0
        if len(str(num)) == 1:
            return 0
        return int(str(num)[:-1])

ops = []
for op in s_ops:
    if (m := re.match(r"\[(\d+)\]", op)) is not None:
        ops.append(Append(int(m.group(1))))
    elif (m := re.match(r"\[\*(\d+)\]", op)) is not None:
        ops.append(Mul(int(m.group(1))))
    elif (m := re.match(r"\[/(\d+)\]", op)) is not None:
        ops.append(Div(int(m.group(1))))
    elif (m := re.match(r"\[(\d+)\->(\d+)\]", op)) is not None:
        ops.append(Rep(int(m.group(1)), int(m.group(2))))
    elif (m := re.match(r"\[oct\]", op)) is not None:
        ops.append(Oct())
    elif (m := re.match(r"\[bksp\]", op)) is not None:
        ops.append(Backspace())

print(ops)

# value: num_button_presses
nums = {0}
for i in range(3):
    curr = nums.copy()
    for op in ops:
        for val in curr:
            nums.add(op.apply(val))
print(sum(nums))

nums = {0}
while True:
    curr = nums.copy()
    for op in ops:
        for val in curr:
            new_val = op.apply(val)
            if len(str(new_val)) < 5:
                nums.add(new_val)
    if nums == curr:
        break
print(sum(nums))
