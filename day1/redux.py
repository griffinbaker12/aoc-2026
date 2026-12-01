from collections import Counter
from math import prod

# Looping over a file gives you one line at a time, so there's no need for
# readlines(). Each line still ends in "\n", but int() ignores whitespace
# around the number (int("100\n") == 100), so no rstrip() either.
#
# map(int, f) is lazy: it converts each line only as something asks for it.
# Counter is that something. It takes any iterable and tallies it, giving a
# dict of {value: how many times it showed up}. That's the defaultdict(int)
# and the `m[v] += 1` loop from solver.py in one call.
#
# No `with` here: the file gets closed when the script ends. Fine for a
# one-off script, but keep `with` in anything long-running.
counts = Counter(map(int, open("input.txt")))

# Sorting a dict sorts its keys, and key=counts.get says "order them by their
# count" (counts.get(527) -> 1). So this is the numbers themselves, rarest
# first. In solver.py I sorted the (number, count) pairs, rebuilt a dict, and
# then asked for .keys() to get back to what this gives directly.
#
# sorted() is stable, so numbers with the same count stay in the order they
# first appeared in the file, same as solver.py.
rarest = sorted(counts, key=counts.get)[:3]

print(prod(rarest))
