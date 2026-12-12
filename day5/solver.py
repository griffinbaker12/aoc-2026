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

p2 = True
with open("input.txt") as f:
    instrs = [i.lstrip("[").rstrip("]") for i in f.read().split()]
    vals, m = set(), {}
    val_starts = find_val_starts(instrs)
    q = deque()
    for v in val_starts:
        q.append((v, 1, [v]))
        vals.add(v)
        m[v] = [v]
    while q:
        v, d, i = q.popleft()
        for instr in instrs:
            tv = t(instr, v)

            if len(tv) > 4 and p2:
                continue

            ii = i+[instr]
            if tv not in m:
                m[tv] = ii
            if tv not in vals:
                vals.add(tv)
                if p2 or d+1<3:
                    q.append((tv, d+1, ii)) 
                    
    for k,v in sorted(m.items(),key=lambda p:int(p[0])):
        print(f"{k} -> {v}")

    print(sum(int(v) for v in vals))

