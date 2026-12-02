from collections import Counter

WHEEL = "roygbv"

prog = open("input.txt").read().strip()

# --- part 1 ---
# The track just repeats, so all that matters is which of the 6 colours the
# robot is on. No need to build a track long enough to walk the whole way
# like solver.py did: a position from 0 to 5 is enough.
#
# (to - from) % 6 is how many steps forward it takes to get from one colour
# to another, wrapping around the end. Python's % never goes negative
# ((0 - 5) % 6 == 1), so v -> r comes out as 1 without any special casing.
#
# Same colour gives 0, but the robot has to go a full lap to reach the next
# one. `0 or 6` is 6 because 0 is falsy, so `or 6` only kicks in for that case.
pos, d = 0, 0
for c in prog:
    to = WHEEL.index(c)
    d += (to - pos) % 6 or 6
    pos = to
print(d)

# --- part 2 ---
# The best instruction is always the colour you're standing on (6), so each
# colour gets used up in one go. When it runs out, the next best is worth 5,
# which is the colour just *behind* you. So the groups go backwards round the
# wheel from red: r, v, b, g, y, o.
#
# Writing the wheel in that order means "next colour" is just the next
# character. solver.py got there by scanning a whole lap forwards and keeping
# the last hit. [:0:-1] is "everything after index 0, reversed".
order = WHEEL[0] + WHEEL[:0:-1]  # "rvbgyo"

# Only the counts matter now, the original order of the program is gone.
counts = Counter(prog)

# gap is what it costs to step onto the next colour that has anything left:
# 5 normally, one less for every empty colour skipped on the way. It starts
# at 6 because the robot is already on red, so red never pays a crossing.
#
# A group of n is then one crossing plus (n - 1) full laps. No need to add
# them one instruction at a time. Counter gives 0 for a colour that isn't in
# the program at all, so `if counts[c]` covers that too.
d, gap = 0, 6
for c in order:
    if counts[c]:
        d += gap + 6 * (counts[c] - 1)
        gap = 5
    else:
        gap -= 1
print(d)
