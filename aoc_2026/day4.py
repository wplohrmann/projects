from itertools import count
with open("day4.txt") as f:
    bs = f.readlines()

def get_barcode_cost(b):
    for i in count(1):
        maybe_b = ["?" for _ in range(i)]
        is_fail = False
        for idx, c in enumerate(b):
            if c in "roygbv":
                candidate_idx = idx % i
                if maybe_b[candidate_idx] == "?":
                    maybe_b[candidate_idx] = c
                elif maybe_b[candidate_idx] == c:
                    pass
                else:
                    is_fail = True
                    break
        if is_fail:
            continue
        else:
            # print(b.strip(), "".join(maybe_b), i)
            return i

    return -1

n = 0
for b in bs:
    n += get_barcode_cost(b)
print(n)

with open("day4.txt") as f:
    b = f.read().replace("\n", "")

print(get_barcode_cost(b))
