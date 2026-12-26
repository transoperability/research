# Enumerate all median graphs that contain Q3, up to NMAX vertices, by convex expansion
# from Q3 (Mulder 1978; every median graph with a cube contracts to that cube), dedupe by
# exact canonical form, count CS-empty ones per order. Usage: NMAX CHECK_MEDIAN_UPTO
import sys
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
CHECK_MEDIAN_UPTO = int(sys.argv[2]) if len(sys.argv) > 2 else 10

def apsp(n, adj):
    D = []
    for s in range(n):
        d = [-1]*n; d[s] = 0; q = [s]; h = 0
        while h < len(q):
            u = q[h]; h += 1
            for v in adj[u]:
                if d[v] < 0:
                    d[v] = d[u]+1; q.append(v)
        D.append(d)
    return D

def refine(n, adj, col):
    while True:
        sig = [(col[v], tuple(sorted(col[u] for u in adj[v]))) for v in range(n)]
        keys = sorted(set(sig))
        new = [keys.index(s) for s in sig]
        if len(keys) == len(set(col)):
            return new
        col = new

def canon(n, adj):
    best = [None]
    def rec(col):
        col = refine(n, adj, col)
        k = len(set(col))
        if k == n:
            cert = tuple(sorted((min(col[u], col[v]), max(col[u], col[v])) for u in range(n) for v in adj[u] if u < v))
            if best[0] is None or cert < best[0]:
                best[0] = cert
            return
        cnt = {}
        for c in col:
            cnt[c] = cnt.get(c, 0)+1
        target = min(c for c in cnt if cnt[c] > 1)
        for v in range(n):
            if col[v] == target:
                nc = [2*c for c in col]
                nc[v] = 2*target - 1
                rec(nc)
    rec([0]*n)
    return best[0]

def intervals(n, D):
    I = [[0]*n for _ in range(n)]
    for a in range(n):
        for b in range(n):
            m = 0
            dab = D[a][b]
            for x in range(n):
                if D[a][x] + D[x][b] == dab:
                    m |= 1 << x
            I[a][b] = m
    return I

def hull(S, n, I):
    while True:
        T = S
        bits = [i for i in range(n) if S >> i & 1]
        for i in range(len(bits)):
            for j in range(i+1, len(bits)):
                T |= I[bits[i]][bits[j]]
        if T == S:
            return S
        S = T

def convex_sets(n, I):
    seen = set()
    stack = []
    for v in range(n):
        s = 1 << v
        if s not in seen:
            seen.add(s); stack.append(s)
    while stack:
        S = stack.pop()
        for v in range(n):
            if not S >> v & 1:
                T = hull(S | (1 << v), n, I)
                if T not in seen:
                    seen.add(T); stack.append(T)
    return seen

def is_median(n, D, I):
    for a in range(n):
        for b in range(a+1, n):
            for c in range(b+1, n):
                m = I[a][b] & I[b][c] & I[a][c]
                if m == 0 or (m & (m-1)) != 0:
                    return False
    return True

def cs_count(n, D):
    c = 0
    for i in range(n):
        ok = True
        for j in range(n):
            if j != i:
                votes = sum(1 for k in range(n) if D[k][j] < D[k][i])
                if 2*votes > n:
                    ok = False; break
        if ok:
            c += 1
    return c

def expand(n, adj, V1, V2):
    idx1 = {}; idx2 = {}; m = 0
    for v in range(n):
        if V1 >> v & 1:
            idx1[v] = m; m += 1
        if V2 >> v & 1:
            idx2[v] = m; m += 1
    nadj = [[] for _ in range(m)]
    def add(a, b):
        nadj[a].append(b); nadj[b].append(a)
    for u in range(n):
        for v in adj[u]:
            if u < v:
                if u in idx1 and v in idx1: add(idx1[u], idx1[v])
                if u in idx2 and v in idx2: add(idx2[u], idx2[v])
    for v in range(n):
        if v in idx1 and v in idx2:
            add(idx1[v], idx2[v])
    return m, nadj

def from_cert(n, cert):
    adj = [[] for _ in range(n)]
    for a, b in cert:
        adj[a].append(b); adj[b].append(a)
    return adj

Q3adj=[[u^(1<<b) for b in range(3)] for u in range(8)]
levels = {8: {canon(8, Q3adj)}}
results = {}
for n in range(8, NMAX+1):
    graphs = levels.get(n, set())
    empty = 0; trees = 0; withq3_unstable = []
    for cert in graphs:
        adj = from_cert(n, cert)
        D = apsp(n, adj)
        if len(cert) == n-1: trees += 1
        I = intervals(n, D)
        if n <= CHECK_MEDIAN_UPTO and not is_median(n, D, I):
            print("NOT MEDIAN", n, cert); sys.exit(2)
        if cs_count(n, D) == 0:
            empty += 1
            if len(withq3_unstable) < 3: withq3_unstable.append(cert)
        if n == NMAX:
            continue
        full = (1 << n) - 1
        cvx = list(convex_sets(n, I))
        cvx_set = set(cvx)
        edges = [(u, v) for u in range(n) for v in adj[u] if u < v]
        done = set()
        for V1 in cvx:
            comp = full & ~V1
            for V2 in cvx:
                if (V2 & comp) != comp: continue
                C = V1 & V2
                if C == 0: continue
                key = (min(V1, V2), max(V1, V2))
                if key in done: continue
                m = n + bin(C).count("1")
                if m > NMAX: continue
                A = V1 & ~V2; B = V2 & ~V1
                bad = False
                for u, v in edges:
                    if (A >> u & 1 and B >> v & 1) or (A >> v & 1 and B >> u & 1):
                        bad = True; break
                if bad: continue
                done.add(key)
                m2, nadj = expand(n, adj, V1, V2)
                levels.setdefault(m2, set()).add(canon(m2, nadj))
    print("n=%d median_graphs=%d trees=%d CS_empty=%d" % (n, len(graphs), trees, empty), withq3_unstable[:1], flush=True)
