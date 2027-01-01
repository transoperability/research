"""Independent check of Witness A: own coverage-profile model (Def. of profiles in the authors'
docs/three_quarter_certificate.tex), own run of the relay rules, exact minima of H_0 on edges.
Also evaluates two perturbations of Witness A (not canonical; 4/40 and 3/40 moved from atom
{0,2} to {2}), on both of which [e_0, e_2] is unsafe."""
import sys
from fractions import Fraction as F
import itertools

class Prof:
    def __init__(s, m, atoms): s.m, s.atoms = m, atoms   # atoms: list of (pool, labelset, weight)
    def lam(s, t): return sum(w for j, L, w in s.atoms if j < t)
    def r(s, i, t): return sum(w for j, L, w in s.atoms if j >= t and i in L)
    def g(s, t): return s.r(t, t)
    def P(s, t): return s.lam(t) + s.g(t)
    def o(s, a, c, t): return sum(w for j, L, w in s.atoms if j >= t and a in L and c in L)
    def H(s, t, p):
        tot = s.lam(t)
        for j, L, w in s.atoms:
            if j >= t:
                miss = F(1)
                for i in L: miss *= (1 - p[i])
                tot += w * (1 - miss)
        return tot
    def canonical(s):
        ok = s.g(0) == 1 and all(s.r(i, t) <= s.g(t) for i in range(s.m + 1) for t in range(s.m + 1))
        ok = ok and all(max(L) <= j for j, L, w in s.atoms) and all(s.m in L for j, L, w in s.atoms if j == s.m and w > 0)
        return ok

def edge_min(pr, t, a, c, N=2000):
    """exact min over a fine rational grid plus exact vertex of the quadratic along [e_a,e_c] at stage t"""
    def pt(z):
        p = [F(0)] * (pr.m + 1); p[a] += 1 - z; p[c] += z; return p
    # H along edge = lam + (1-z)r_a + z r_c - z(1-z) o  (quadratic): exact vertex
    lam, ra, rc, o = pr.lam(t), pr.r(a, t), pr.r(c, t), pr.o(a, c, t)
    cands = [F(0), F(1)]
    if o > 0:
        z = (ra - rc + o) / (2 * o)
        if 0 < z < 1: cands.append(z)
    best = min((pr.H(t, pt(z)), z) for z in cands)
    # brute grid sanity
    gridmin = min(pr.H(t, pt(F(k, N))) for k in range(0, N + 1, 50))
    if gridmin < best[0]:
        sys.stderr.write("FAIL: grid below exact vertex\n"); sys.exit(1)
    return best

def carrier_data(pr, a):
    A = pr.g(a); d = 1 - A; D = 3 * d; V = pr.P(a) - 1
    rows = {}
    for t in range(a + 1, pr.m + 1):
        dl = A - pr.g(t); w = pr.g(t) - pr.r(a, t); v = pr.P(t) - A
        active = pr.lam(t) < 3 * pr.g(t)
        rows[t] = (dl, w, v, active)
    rhos = [(4 * w - v - D) / (dl + w) for t, (dl, w, v, act) in rows.items() if act and dl + w > 0]
    q = max([F(0)] + rhos)
    att = [t for t, (dl, w, v, act) in rows.items() if act and dl + w > 0 and (4 * w - v - D) / (dl + w) == q]
    return dict(A=A, d=d, D=D, V=V, lam=pr.lam(a), q=q, att=att, rows=rows)

W = Prof(2, [(0, {0}, F(3, 40)), (1, {1}, F(23, 40)), (1, {0, 1}, F(10, 40)), (2, {0, 2}, F(27, 40)), (2, {1, 2}, F(6, 40))])
print("canonical", W.canonical(), "g", [W.g(t) for t in range(3)], "lam", [W.lam(t) for t in range(3)], "P", [W.P(t) for t in range(3)])
for a in (0, 1):
    cd = carrier_data(W, a)
    A, q = cd["A"], cd["q"]
    B = 4 * A - 3
    th = 2 * A - 3 * B / q if q > 0 else None
    print("carrier", a, "A", A, "V", cd["V"], "lam", cd["lam"], "q_a", q, "attainers", cd["att"], "theta(q)", th,
          "rows", {t: tuple(str(x) for x in r) for t, r in cd["rows"].items()})
    mu = q - q * q / 4
    for c, (dl, w, v, act) in cd["rows"].items():
        E = B - q * dl - mu * W.r(a, c); S = w - (q - 1) * dl - cd["D"]
        print("   row", c, "E_c", E, "S_c", S, "v_c", v, "v_c>=theta", (v >= th) if th is not None else None)
for (a, c) in ((0, 1), (1, 2), (0, 2)):
    print("edge [e%d,e%d] stage0 min H0 =" % (a, c), edge_min(W, 0, a, c))
Wm = Prof(2, [(0, {0}, F(3, 40)), (1, {1}, F(23, 40)), (1, {0, 1}, F(10, 40)), (2, {0, 2}, F(23, 40)), (2, {2}, F(4, 40)), (2, {1, 2}, F(6, 40))])
print("moved 4/40: canonical", Wm.canonical(), "g", [Wm.g(t) for t in range(3)], "edge[e0,e2] min", edge_min(Wm, 0, 0, 2))
Wn = Prof(2, [(0, {0}, F(3, 40)), (1, {1}, F(23, 40)), (1, {0, 1}, F(10, 40)), (2, {0, 2}, F(24, 40)), (2, {2}, F(3, 40)), (2, {1, 2}, F(6, 40))])
print("moved 3/40: canonical", Wn.canonical(), "edge[e0,e2] min", edge_min(Wn, 0, 0, 2))
