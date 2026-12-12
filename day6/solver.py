from collections import defaultdict, deque
with open("input.txt") as f:
    m = defaultdict(list)
    for line in f.read().splitlines():
        n, conns = line.split("-")
        for c in conns.split(","):
            m[n].append(c) 
            m[c].append(n)
    cs = { k:v for k,v in m.items() if len(v) == 2 }
    print(cs)
    m2 = defaultdict(set)
    for c in cs:
        # bfs
        s = (c, 0)
        q, seen, vis = deque([s]), set([c]), set()
        while q:
            n, d =  q.popleft()
            nns = m[n]
            for nn in nns:
                if nn not in seen:
                    seen.add(nn)
                    wd = (nn,d+1)
                    q.append(wd)
                    vis.add(wd)
        m2[c] = vis
    cks = list(cs.keys())
    len(m2[cks[0]])
    for v in m2[cks[0]]:
        if v in m2[cks[1]] and v in m2[cks[2]] and v in m2[cks[3]]:
            print(v)
