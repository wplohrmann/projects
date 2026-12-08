from itertools import count
from math import sqrt, ceil


with open("day8.txt") as f:
    lines = f.readlines()

seed = lines[0].split(": ")[-1].strip()
start = int(lines[1].split(": ")[-1]) 
length = int(lines[2].split(": ")[-1])

# n characters added at step n
def length_after_n(n: int) -> int:
    return len(seed) + n * (n + 1) // 2

# n * (n+1) / 2 = length - len(seed)
# n^2 + n - 2 * (length - len(seed)) = 0
# l = length - len(seed)
# n = (-1 + sqrt(1+8 * index)) / 2
def get_least_n(length: int) -> int:
    l = length - len(seed)
    exact_value = 0.5 * (sqrt(1 + 8 * l) - 1)
    return ceil(exact_value)

def value_at(index: int) -> str:
    if index < len(seed):
        return seed[index]
    required_length = index + 1
    n = get_least_n(required_length)
    # This character was added at step n
    length_at_n_minus_one = length_after_n(n-1)
    # j is the index of the character added, after reversing
    j = index - length_at_n_minus_one
    # n characters added from the front, starting with n - 1
    # So the index from the front is
    i = 2 * (n - 1) - j
    return value_at(i)

password = "".join([value_at(index) for index in range(start-1, start-1+length)])
print(password)
start_2 = start - 1 + 100000000000000
password2 = "".join([value_at(index) for index in range(start_2, start_2+length)])
print(password2)
