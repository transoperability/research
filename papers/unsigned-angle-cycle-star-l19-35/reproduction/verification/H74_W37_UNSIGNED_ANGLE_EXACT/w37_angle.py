"""W37 — exact global fixability of a planar framework by a set of UNSIGNED angles.

Input: graph (n, edges), rational points p, angle set T of triples (i, j, k) = angle at j between edges ij, jk.
Claim scope: the angle-index graph (nodes = edges of G, links = angles of T) must be connected.
Verdict for that one rational p:
  GAR       every framework q with the same unsigned angles on T (all T-edges non-degenerate) is similar to p
  NOT_GAR   exact rational witness q (same angles, not similar), or flexing (identity pattern has >1-dim solutions)
  UNDECIDED some pattern has a >1-dim solution cone that the exact path could not settle
Method: along a spanning tree of the angle-index graph, d_f = O_f u_f with O_f in {O_e, O_e Ref(u_e)};
2^(|E|-1) patterns; per pattern the cycle equations sum(+-lambda_e d_e) = 0 are solved exactly (Fraction).
"""
from fractions import Fraction as F
from collections import deque


def ref(u):
    x, y = u
    s = x * x + y * y
    return ((x * x - y * y) / s, 2 * x * y / s, 2 * x * y / s, (y * y - x * x) / s)


def mul(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)


def app(A, u):
    return (A[0] * u[0] + A[1] * u[1], A[2] * u[0] + A[3] * u[1])


I2 = (F(1), F(0), F(0), F(1))


def nullspace(rows, ncols):
    rows = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        k = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        pv = rows[r][c]
        rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        v = [F(0)] * ncols
        v[fc] = F(1)
        for i, pc in enumerate(piv):
            v[pc] = -rows[i][fc]
        basis.append(v)
    return basis


def cos2sign(a, b):
    d = a[0] * b[0] + a[1] * b[1]
    return (d > 0) - (d < 0), d * d / ((a[0] ** 2 + a[1] ** 2) * (b[0] ** 2 + b[1] ** 2))


def angle_key(P, t):
    i, j, k = t
    a = (P[i][0] - P[j][0], P[i][1] - P[j][1])
    b = (P[k][0] - P[j][0], P[k][1] - P[j][1])
    return cos2sign(a, b)


def similar(P, Q):
    n = len(P)
    d2 = lambda X, i, j: (X[i][0] - X[j][0]) ** 2 + (X[i][1] - X[j][1]) ** 2
    pr = [(i, j) for i in range(n) for j in range(i + 1, n)]
    i0, j0 = max(pr, key=lambda e: d2(P, *e))
    c = d2(Q, i0, j0) / d2(P, i0, j0)
    return c != 0 and all(d2(Q, i, j) == c * d2(P, i, j) for i, j in pr)


class Frame:
    def __init__(self, n, edges, p):
        self.n, self.edges = n, [tuple(e) for e in edges]
        self.p = [(F(x), F(y)) for x, y in p]
        self.eid = {}
        for k, (a, b) in enumerate(self.edges):
            self.eid[(a, b)] = (k, 1)
            self.eid[(b, a)] = (k, -1)
        self.u = [(self.p[b][0] - self.p[a][0], self.p[b][1] - self.p[a][1]) for a, b in self.edges]
        # vertex spanning tree -> q_v as signed sum of lambda_k d_k over tree path
        adj = {v: [] for v in range(n)}
        for a, b in self.edges:
            adj[a].append(b)
            adj[b].append(a)
        self.coef = {0: {}}
        dq = deque([0])
        tree = set()
        while dq:
            v = dq.popleft()
            for w in adj[v]:
                if w not in self.coef:
                    k, s = self.eid[(v, w)]
                    c = dict(self.coef[v])
                    c[k] = c.get(k, 0) + s
                    self.coef[w] = c
                    tree.add(k)
                    dq.append(w)
        assert len(self.coef) == n, "graph not connected"
        self.cycles = []
        for k, (a, b) in enumerate(self.edges):
            if k in tree:
                continue
            c = {}
            for kk, s in self.coef[b].items():
                c[kk] = c.get(kk, 0) + s
            for kk, s in self.coef[a].items():
                c[kk] = c.get(kk, 0) - s
            c[k] = c.get(k, 0) - 1
            self.cycles.append({kk: s for kk, s in c.items() if s})

    def angle_tree(self, T):
        m = len(self.edges)
        links = {}
        for t in T:
            i, j, k = t
            e, f = self.eid[(i, j)][0], self.eid[(j, k)][0]
            links.setdefault(e, []).append((f, t))
            links.setdefault(f, []).append((e, t))
        parent = {0: None}
        order = [0]
        used = set()
        dq = deque([0])
        while dq:
            e = dq.popleft()
            for f, t in links.get(e, []):
                if f not in parent:
                    parent[f] = e
                    used.add(t)
                    order.append(f)
                    dq.append(f)
        if len(parent) != m:
            return None
        extra = [t for t in T if t not in used]
        return order, parent, extra

    def realize(self, lam):
        q = []
        for v in range(self.n):
            x = y = F(0)
            for k, s in self.coef[v].items():
                x += s * lam[k] * self.D[k][0]
                y += s * lam[k] * self.D[k][1]
            q.append((x, y))
        return q

    def solve_pattern(self, D):
        m = len(self.edges)
        rows = []
        for c in self.cycles:
            rows.append([c.get(k, 0) * D[k][0] for k in range(m)])
            rows.append([c.get(k, 0) * D[k][1] for k in range(m)])
        return nullspace(rows, m)

    def gar(self, T, want_all=False):
        at = self.angle_tree(T)
        if at is None:
            return {"verdict": "OUT_OF_SCOPE", "why": "angle-index graph not connected"}
        order, parent, extra = at
        pkeys = {t: angle_key(self.p, t) for t in T}
        m = len(self.edges)
        nonroot = order[1:]
        witnesses, undecided, degenerate = [], [], 0
        sols = 0
        for mask in range(1 << len(nonroot)):
            O = {order[0]: I2}
            for bit, f in enumerate(nonroot):
                e = parent[f]
                O[f] = mul(O[e], ref(self.u[e])) if mask >> bit & 1 else O[e]
            D = [app(O[k], self.u[k]) for k in range(m)]
            self.D = D
            N = self.solve_pattern(D)
            if len(N) == 1:
                v = N[0]
                if any(x == 0 for x in v):
                    degenerate += 1
                    continue
                if not (all(x > 0 for x in v) or all(x < 0 for x in v)):
                    continue
                if mask == 0:
                    assert all(x == v[0] for x in v), "identity pattern must give p"
                q = self.realize(v)
                if any(angle_key(q, t) != pkeys[t] for t in extra):
                    continue
                sols += 1
                if not similar(self.p, q):
                    witnesses.append({"mask": mask, "q": q})
                    if not want_all:
                        break
            elif len(N) > 1:
                if mask == 0:
                    return {"verdict": "NOT_GAR", "why": "flex: identity pattern solution space dim %d" % len(N)}
                undecided.append({"mask": mask, "dim": len(N), "basis": N})
        if witnesses:
            return {"verdict": "NOT_GAR", "witness": witnesses[0], "n_witness": len(witnesses), "patterns": 1 << len(nonroot)}
        if undecided:
            return {"verdict": "UNDECIDED", "undecided": undecided, "patterns": 1 << len(nonroot)}
        return {"verdict": "GAR", "patterns": 1 << len(nonroot), "similar_solutions": sols, "degenerate": degenerate}


def check_witness(n, edges, T, p, q):
    """independent of the pattern machinery: same unsigned angles on T, T-edges non-degenerate, not similar"""
    P = [(F(x), F(y)) for x, y in p]
    Q = [(F(x), F(y)) for x, y in q]
    for i, j, k in T:
        for X in (Q,):
            if X[i] == X[j] or X[k] == X[j]:
                return False
        if angle_key(P, (i, j, k)) != angle_key(Q, (i, j, k)):
            return False
    return not similar(P, Q)


if __name__ == "__main__":
    # self-test 1: triangle with two angles is GAR (angle sum fixes the third; similarity class fixed)
    fr = Frame(3, [(0, 1), (1, 2), (0, 2)], [(0, 0), (1, 0), (F(1, 3), F(2, 1))])
    r = fr.gar([(1, 0, 2), (0, 1, 2)])
    print("triangle 2 angles:", r["verdict"], r.get("similar_solutions"))
    assert r["verdict"] == "GAR"
    # self-test 2 (negative control): K4-e with a non-connected angle graph is refused
    E = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3)]
    P = [(0, 0), (1, 0), (F(2, 5), F(3, 2)), (F(7, 10), F(-6, 5))]
    fr = Frame(4, E, P)
    assert fr.gar([(1, 0, 2), (0, 1, 2), (1, 2, 0), (0, 3, 1)])["verdict"] == "OUT_OF_SCOPE"
    # self-test 3: forged witness must be rejected by the independent checker
    assert not check_witness(4, E, [(1, 0, 2)], P, P)
    print("self-tests OK")
