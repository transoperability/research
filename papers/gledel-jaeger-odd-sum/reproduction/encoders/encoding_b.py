"""CNF generation extracted from the historical Encoding B; no solver is imported."""

def build(a, b, c, k, sym=True):
    dims = (a, b, c); nv = [0]
    def new():
        nv[0] += 1; return nv[0]
    x = [[[new() for _ in range(dims[p])] for p in range(3)] for _ in range(k)]
    full, sub = [], []          # sub = clauses that mention only pegs 1,2 (and their own aux vars)
    def add(cl, s=False):
        full.append(cl)
        if s: sub.append(cl)
    for t in range(k):
        for p in range(3):
            vs = x[t][p]; add(list(vs), p > 0)
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)): add([-vs[i], -vs[j]], p > 0)
    if sym:
        add([x[0][2][0]], True)
        for t in range(1, k):
            for col in range(c):
                cl = [-x[t][2][col], x[t - 1][2][col]]
                if col >= 1: cl.append(x[t - 1][2][col - 1])
                add(cl, True)
        for p in (0, 1):
            add([x[0][p][0]], p > 0)
            for t in range(1, k):
                for col in range(1, dims[p]):
                    add([-x[t][p][col]] + [x[s][p][col - 1] for s in range(t)], p > 0)
    # pairs differing in exactly one peg
    for p in range(3):
        for i in range(dims[p]):
            for j in range(i + 1, dims[p]):
                add([x[t][p][i] for t in range(k)] + [x[t][p][j] for t in range(k)], p > 0)
    # pairs differing in exactly two pegs p<r:  (i,y) vs (j,y'), i<j, y!=y'
    for p, r in ((0, 1), (0, 2), (1, 2)):
        s = (p, r) == (1, 2)
        for i in range(dims[p]):
            for j in range(i + 1, dims[p]):
                for y in range(dims[r]):
                    for y2 in range(dims[r]):
                        if y == y2: continue
                        es = []
                        for t in range(k):
                            e = new(); es.append(e)
                            xi, xj, yy, yz = x[t][p][i], x[t][p][j], x[t][r][y], x[t][r][y2]
                            add([-e, xi, xj, yy, yz], s); add([-e, -xi, -yz], s); add([-e, -xj, -yy], s)
                        add(es, s)
    # pairs differing in all three pegs: (i,y,z) vs (j,y',z'), i<j
    for i in range(a):
        for j in range(i + 1, a):
            for y in range(b):
                for y2 in range(b):
                    if y == y2: continue
                    for z in range(c):
                        for z2 in range(c):
                            if z == z2: continue
                            es = []
                            for t in range(k):
                                e = new(); es.append(e)
                                xi, xj = x[t][0][i], x[t][0][j]; yy, yz = x[t][1][y], x[t][1][y2]; zz, zw = x[t][2][z], x[t][2][z2]
                                add([-e, xi, xj, yy, yz, zz, zw])
                                add([-e, -xi, -yz, zz, zw]); add([-e, -xj, -yy, zz, zw])
                                add([-e, -xi, -zw, yy, yz]); add([-e, -xj, -zz, yy, yz])
                                add([-e, -yy, -zw, xi, xj]); add([-e, -yz, -zz, xi, xj])
                            add(es)
    return x, nv[0], full, sub


def cnf(a, b, c, k):
    _, nvars, clauses, _ = build(a, b, c, k)
    return nvars, clauses
