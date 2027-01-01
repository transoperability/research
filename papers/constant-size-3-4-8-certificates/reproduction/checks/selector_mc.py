"""End-to-end Monte Carlo on random nested canonical profiles (WLOG by the Prop. reduction of the
authors' doc): run the relay part of the authors' selector (Sec. "Proof of Theorem finite") and
test the Pillar II shortcut claim and the Pillar III depth claim on the real H_0, not on the
scalar model. Fixed seed; floats."""
import random
random.seed(184)
EPS = 1e-12

def make(m):
    # lhat[i][j] for i<=j: per-pool contribution of candidate i; nested atoms per pool.
    L = [[0.0] * (m + 1) for _ in range(m + 1)]
    for j in range(m + 1):
        for i in range(j + 1):
            if random.random() < 0.75: L[i][j] = random.random() ** random.choice((1, 2, 3))
        if j == 0: L[0][0] = L[0][0] + 0.05
        if j == m:
            L[m][m] = max(L[i][m] for i in range(m + 1)) + random.random() * 0.2
    atoms = []
    for j in range(m + 1):
        cuts = sorted(set([0.0] + [L[i][j] for i in range(j + 1) if L[i][j] > 0]))
        for y, y2 in zip(cuts, cuts[1:]):
            labs = frozenset(i for i in range(j + 1) if L[i][j] >= y2 - 1e-15)
            if labs: atoms.append((j, labs, y2 - y))
    return atoms

class Prof:
    def __init__(s, m, atoms):
        s.m = m; s.atoms = atoms
        g0 = sum(w for j, Ls, w in atoms if 0 in Ls)
        s.atoms = [(j, Ls, w / g0) for j, Ls, w in atoms]
    def lam(s, t): return sum(w for j, Ls, w in s.atoms if j < t)
    def r(s, i, t): return sum(w for j, Ls, w in s.atoms if j >= t and i in Ls)
    def g(s, t): return s.r(t, t)
    def P(s, t): return s.lam(t) + s.g(t)
    def o(s, a, c, t): return sum(w for j, Ls, w in s.atoms if j >= t and a in Ls and c in Ls)
    def canonical_strict(s):
        m = s.m
        if any(s.r(i, t) > s.g(t) + EPS for i in range(m + 1) for t in range(m + 1)): return False
        return all(s.g(t) < 1 - 1e-9 for t in range(1, m + 1))

def edge_min0(pr, a, c):
    ra, rc, o = pr.r(a, 0), pr.r(c, 0), pr.o(a, c, 0)
    vals = [ra, rc]
    if o > 0:
        z = (ra - rc + o) / (2 * o)
        if 0 < z < 1: vals.append((1 - z) * ra + z * rc - z * (1 - z) * o)
    return min(vals)  # lam_0 = 0

def cdata(pr, a):
    A = pr.g(a); d = 1 - A; D = 3 * d; B = 4 * A - 3
    rows = {}
    for t in range(a + 1, pr.m + 1):
        rows[t] = (A - pr.g(t), pr.g(t) - pr.r(a, t), pr.P(t) - A, pr.lam(t) < 3 * pr.g(t))
    rh = [((4 * w - v - D) / (dl + w), t) for t, (dl, w, v, act) in rows.items() if act and dl + w > EPS]
    q = max([0.0] + [x for x, t in rh])
    att = [t for x, t in rh if abs(x - q) < 1e-10 and q > 0]
    return A, d, D, B, q, att, rows

def elig(pr, a, A, D, B, q, rows, kind):
    mu = q - q * q / 4; out = []
    for c, (dl, w, v, act) in rows.items():
        if not act: continue
        E = B - q * dl - mu * pr.r(a, c); S = w - (q - 1) * dl - D
        if (E >= -EPS if kind == "A" else S >= -EPS): out.append(c)
    return out

def chain(pr):
    """follow relays of the selector; return list of carriers [0, a1, ...]"""
    ch = [0]
    A, d, D, B, q0, att, rows = cdata(pr, 0)
    if q0 == 0: return ch
    q = max(1.0, q0); th = 2 * A - 3 * B / q
    se = elig(pr, 0, A, D, B, q, rows, "S")
    if not se: return ch
    c = se[-1]
    if q <= 1.5 or rows[c][2] >= th: return ch
    if q <= 2:
        ae = elig(pr, 0, A, D, B, q, rows, "A")
        if ae and rows[ae[-1]][2] >= th: return ch
    h = att[0]; ch.append(h)
    while True:
        A, d, D, B, q, att, rows = cdata(pr, h)
        if q <= 1 + 1e-12: return ch
        th = 2 * A - 3 * B / q
        if q >= 4 / 3: kind = "A" if q <= 2 else "S"
        elif A >= 33 / 40: kind = "A"
        else: return ch
        el = elig(pr, h, A, D, B, q, rows, kind)
        if not el: return ch
        if rows[el[-1]][2] >= th: return ch
        h = att[0]; ch.append(h)

stats = {"profiles": 0, "len>=2": 0, "len>=3": 0, "maxlen": 0, "shortcut_fail": 0, "heavy_after_light_max": 0,
         "relay_edge_not_strict": 0, "light_relays": 0}
for it in range(300000 if __name__ == "__main__" else 0):
    m = random.randint(2, 7)
    pr = Prof(m, make(m))
    if not pr.canonical_strict(): continue
    stats["profiles"] += 1
    ch = chain(pr)
    rlen = len(ch) - 1
    stats["maxlen"] = max(stats["maxlen"], rlen)
    if rlen >= 2: stats["len>=2"] += 1
    if rlen >= 3: stats["len>=3"] += 1
    V = [pr.P(a) - 1 for a in ch]
    for a, s in zip(ch, ch[1:]):
        A = pr.g(a); r = pr.r(a, s); dl = A - pr.g(s)
        jmin = min(A - dl * z - r * z * (1 - z) - 0.75 for z in [k / 200 for k in range(201)])
        if jmin <= 0: stats["relay_edge_not_strict"] += 1
        if pr.P(a) - 1 <= 0.1 and a != 0:
            stats["light_relays"] += 1
            if edge_min0(pr, 0, a) < 0.75 - 1e-12 and edge_min0(pr, 0, s) < 0.75 - 1e-12:
                stats["shortcut_fail"] += 1; print("SHORTCUT FAIL", ch, V, pr.atoms)
    Lst = max(i for i in range(len(ch)) if V[i] <= 0.1)
    stats["heavy_after_light_max"] = max(stats["heavy_after_light_max"], len(ch) - 1 - Lst)
if __name__ == "__main__": print(stats)
