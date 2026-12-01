from collections import defaultdict
from math import prod

with open("input.txt") as f:
    m = defaultdict(int)
    for v in [int(s.rstrip('\n')) for s in f.readlines()]:
        m[v] += 1
    s = dict(sorted(m.items(), key=lambda item: item[1])[:3])
    print(prod(s.keys()))
