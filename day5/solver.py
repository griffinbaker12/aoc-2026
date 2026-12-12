from collections import deque
# [9] [*9] [/2] [1->9] [oct] [bksp]
def t(i, v):
    iv = ""
    if "*" in i:
        iv = int(v) * int(i[1:])
    elif "/" in i:
        iv = int(v) // int(i[1:])
    elif "->" in i:
        # cheating a bit, but i know the value to replace by is only one
        # char that comes at the end (after the arrow, technically could
        # be multiple chars long)
        return v.replace(i[0], i[-1])
    elif "oct" in i:
        return oct(int(v))[2:]
    elif "bksp" in i:
        if len(v) == 1:
            return "0"
        return v[0:-1]
    else:
        if v == "0":
            return i
        return v + i
    return str(iv)

def find_val_starts(instrs):
    val = []
    symbs = set(["*", "/", "oct", "bksp"]) 
    for instr in instrs:
        if any(symb in instr for symb in symbs):
            continue
        elif "->" in instr:
            if instr[0] != "0":
                continue
        val.append(instr[-1])
    return val

with open("input.txt") as f:
    instrs = [i.lstrip("[").rstrip("]") for i in f.read().split()]
    # need to find each valid starting point and repeat for each
    vals, m = set(), {}
    # v, vals = instrs[0], set()
    val_starts = find_val_starts(instrs)
    for v in val_starts:
        # init with starting value at d=1
        q = deque([(v, 1, [v])])
        while q:
            v, d, i = q.popleft()
            # some sort of generator that can generate every combo of instr with every other one
            for instr in instrs:
                tv = t(instr, v)
                ii = i+[instr]
                m[tv] = ii
                if tv not in vals:
                    vals.add(tv)
                # maybe you can avoid this if you have come this far, pretty confident actually
                # that you can, but for now...
                if d+1 < 3:
                    q.append((tv, d+1, ii)) 
    for k,v in sorted(m.items(),key=lambda p:int(p[0])):
        print(f"{k} -> {v}")
    print(sum(int(v) for v in vals))
