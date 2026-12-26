# Independent brute-force checker: VC dimension of radius-R balls in unit-cube graphs.
# Convention (as in the source paper): vertices are points of R^D, edge iff the
# l_inf distance is at most 1 (closed unit cubes of side 1), unweighted graph distance.
# The construction (layered mixed-radix sorting) is rebuilt here from its description
# in exact rational coordinates; the graph is then built from geometry alone (all pairs,
# no use of the intended layer structure) and every ball trace on X is computed by BFS.
# Usage: python3 -I -B check_independent_cube_vc.py [--mut K]   (K = 1..6 plants an error)
import sys
import math
import itertools
from fractions import Fraction as Fr

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mut":
    MUT = int(sys.argv[2])

FAILS = []


def report(tag, ok, info):
    print(("PASS " if ok else "FAIL ") + tag + " " + info)
    if not ok:
        FAILS.append(tag)


def radius_formula(rad):
    L = len(rad)
    if L == 1:
        return rad[0] + 4
    return 2 * sum(rad[:-1]) + rad[-1] + L + 3


def build(rad, D):
    """Return (points, X_ids, R, d). points: list of integer tuples (scaled), unit = SC."""
    k = D - 2
    L = len(rad)
    d = 1
    for M in rad:
        d *= M ** k
    subsets = [A for m in range(1, 1 << d) for A in [tuple(i for i in range(d) if (m >> i) & 1)]]
    threads = [(ai, i) for ai, A in enumerate(subsets) for i in A]
    N = len(threads)
    # digits: element i -> per round t a k-tuple of base-M_t digits
    digs = []
    for i in range(d):
        cur, di = i, []
        for M in rad:
            tup = []
            for _ in range(k):
                tup.append(cur % M)
                cur //= M
            di.append(tuple(tup))
        digs.append(di)
    Mmax = max(rad)
    rho = Fr(1, 4 * Mmax + 4)
    delta = [None] * (L + 1)
    delta[L] = rho
    for t in range(L - 1, -1, -1):
        delta[t] = delta[t + 1] / (rad[t] ** k + 2)
    # offsets a[t][tid]
    a = [[Fr(0)] * N for _ in range(L + 1)]
    for tid in range(N):
        a[0][tid] = delta[0] * (tid + 1) / (N + 1)
    for t in range(L):
        M = rad[t]
        for tid in range(N):
            dg = digs[threads[tid][1]][t]
            comb = 0
            for ax in range(k - 1, -1, -1):
                comb = comb * M + dg[ax]
            a[t + 1][tid] = (1 + comb) * delta[t] + a[t][tid]
    gap = Fr(1) if MUT == 2 else (1 + rho)

    def lam(c, M):
        return (2 * c - (M - 1)) * gap

    layers = []                          # list of lists of points (Fractions)
    O = [Fr(0)] * D
    cur = [[a[0][tid], -a[0][tid]] + [Fr(0)] * k for tid in range(N)]
    layers.append([tuple(O[c] + cur[tid][c] for c in range(D)) for tid in range(N)])
    for t in range(L):
        M = rad[t]
        nj = M if t == 0 else rad[t - 1] + M - 1
        if MUT == 1:
            nj -= 1
        tgt = [[lam(digs[threads[tid][1]][t][ax], M) + a[t][tid] for ax in range(k)] for tid in range(N)]
        z0 = [cur[tid][2:] for tid in range(N)]
        for s in range(1, nj + 1):
            O[0] += 1
            O[1] += 1
            cur = [[a[t][tid], -a[t][tid]] + [z0[tid][ax] + (tgt[tid][ax] - z0[tid][ax]) * s / nj for ax in range(k)]
                   for tid in range(N)]
            layers.append([tuple(O[c] + cur[tid][c] for c in range(D)) for tid in range(N)])
        # swap step 1: origin (0,1,+1..)
        O[1] += 1
        for ax in range(k):
            O[2 + ax] += 1
        cur = [[a[t + 1][tid], -a[t][tid]] + tgt[tid] for tid in range(N)]
        layers.append([tuple(O[c] + cur[tid][c] for c in range(D)) for tid in range(N)])
        # swap step 2: origin (1,0,-1..)
        O[0] += 1
        if MUT != 3:
            for ax in range(k):
                O[2 + ax] -= 1
        cur = [[a[t + 1][tid], -a[t + 1][tid]] + tgt[tid] for tid in range(N)]
        layers.append([tuple(O[c] + cur[tid][c] for c in range(D)) for tid in range(N)])
    # selectors z_A (layer 0) and x_i (layer R)
    zs = []
    for ai in range(len(subsets)):
        vals = [a[0][tid] for tid in range(N) if threads[tid][0] == ai]
        zs.append(tuple([-1 + max(vals), -1 - min(vals)] + [Fr(0)] * k))
    Ol = O
    xs = []
    for i in range(d):
        vals = [a[L][tid] for tid in range(N) if threads[tid][1] == i]
        lo_x = max(vals) if MUT == 5 else min(vals)   # MUT 5: selector interval shrunk
        xs.append(tuple([Ol[0] + 1 + lo_x, Ol[1] + 1 - max(vals)]
                        + [Ol[2 + ax] + lam(digs[i][L - 1][ax], rad[L - 1]) for ax in range(k)]))
    zempty = tuple([Fr(-1000)] * D)
    pts = zs + [zempty] + [p for ly in layers for p in ly] + xs
    X_ids = list(range(len(pts) - d, len(pts)))
    R = len(layers) + 1
    # exact integer scaling
    den = 1
    for p in pts:
        for c in p:
            den = den * c.denominator // math.gcd(den, c.denominator)
    ipts = [tuple(int(c * den) for c in p) for p in pts]
    return ipts, X_ids, R, d, den, len(subsets)


def lower_bound(arr, x):
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def adjacency(pts, S, D):
    """Bitset adjacency for l_inf <= S, all pairs, via sorted coordinate intervals."""
    V = len(pts)
    order = sorted(range(V), key=lambda v: pts[v][0])
    P = [pts[v] for v in order]           # relabel: ids sorted by x
    B = 16
    pref = []
    srt = []
    for c in range(1, D):
        o = sorted(range(V), key=lambda v: P[v][c])
        vals = [P[v][c] for v in o]
        pr = [0]
        acc = 0
        for j in range(V):
            acc |= 1 << o[j]
            if (j + 1) % B == 0:
                pr.append(acc)
        pref.append((o, vals, pr))
    xs = [p[0] for p in P]

    def prefix(c, pos):
        o, vals, pr = pref[c]
        b = pos // B
        m = pr[b]
        for j in range(b * B, pos):
            m |= 1 << o[j]
        return m

    adj = []
    for v in range(V):
        lo = lower_bound(xs, P[v][0] - S)
        hi = lower_bound(xs, P[v][0] + S + 1)
        m = ((1 << hi) - 1) ^ ((1 << lo) - 1)
        for c in range(D - 1):
            vals = pref[c][1]
            l2 = lower_bound(vals, P[v][c + 1] - S)
            h2 = lower_bound(vals, P[v][c + 1] + S + 1)
            m &= prefix(c, h2) ^ prefix(c, l2)
        adj.append(m & ~(1 << v))
    pos = [0] * V
    for j, v in enumerate(order):
        pos[v] = j
    return adj, pos


def ball(adj, src, R):
    seen = 1 << src
    fr = seen
    for _ in range(R):
        nw = 0
        while fr:
            low = fr & -fr
            nw |= adj[low.bit_length() - 1]
            fr ^= low
        nw &= ~seen
        seen |= nw
        fr = nw
    return seen


def check_instance(tag, rad, D):
    pts, X, R, d, den, nsub = build(rad, D)
    if MUT == 4:
        R -= 1
    adj, pos = adjacency(pts, den, D)
    V = len(pts)
    balls = [ball(adj, pos[x], R) for x in X]
    traces = set()
    for v in range(V):
        tr = 0
        for i in range(d):
            if (balls[i] >> pos[v]) & 1:
                tr |= 1 << i
        traces.add(tr)
    # z_A is vertex index ai (subset order m = 1..2^d-1), check the intended witness too
    exact = all(((balls[i] >> pos[ai]) & 1) == ((((ai + 1) >> i) & 1)) for ai in range(nsub) for i in range(d))
    ok = len(traces) == (1 << d) and exact and R == radius_formula(rad)
    report(tag, ok, "rad=%s D=%d V=%d R=%d formula=%d d=%d traces=%d/%d" %
           (rad, D, V, R, radius_formula(rad), d, len(traces), 1 << d))


# ---------- Theorem 1 / 2 geometry (full shattering, all 2^d subsets) ----------
for tag, rad, D in [("G1", (2,), 3), ("G2", (3,), 3), ("G3", (4,), 3), ("G4", (5,), 3),
                    ("G5", (2, 2), 3), ("G6", (2, 3), 3), ("G7", (3, 2), 3), ("G8", (3, 3), 3), ("G8b", (2, 2, 2), 3), ("G8c", (4, 2), 3),
                    ("G9", (2,), 4), ("G10", (3,), 4)]:
    check_instance(tag, rad, D)

# ---------- radius formula = hop count 2 + sum(n_t + 2) ----------
okf = True
for L in range(1, 6):
    for rad in itertools.product(range(2, 7), repeat=L):
        hops = 2 + sum((rad[0] if t == 0 else rad[t - 1] + rad[t] - 1) + 2 for t in range(L))
        okf = okf and hops == radius_formula(rad)
report("F1", okf, "hop count equals closed form for all radices 2..6, L<=5")

# ---------- every-radius bound d >= (10/9) 3^(r/7) for r >= 14, d >= 3^(r/7) for 7..13 ----------
ok2 = True
for r in range(14, 400):
    best = 0
    if r - 4 >= 2:
        best = r - 4                                  # L = 1, M = r - 4
    for L in range(2, r // 7 + 2):
        Ml = r - 7 * L + 3
        if 4 <= Ml <= 10:
            best = max(best, 3 ** (L - 1) * Ml)
    ok2 = ok2 and (9 * best) ** 7 >= 10 ** 7 * 3 ** r
for r in range(7, 14):
    dd = r - 4
    ok2 = ok2 and dd ** 7 >= 3 ** r
report("F2", ok2, "VC_3(r) >= (10/9)3^(r/7) for 14<=r<400 and >= 3^(r/7) (so >= ceil) for 7<=r<=13")

# ---------- Theorem 3 arithmetic: M=3 maximises M^(1/(2M+1)) over 2..300 ----------
ok3 = all(3 ** (2 * M + 1) > M ** 7 for M in range(2, 301) if M != 3)
ok3 = ok3 and all((M + 1) ** (2 * M + 1) < M ** (2 * M + 3) for M in range(3, 301))
report("F3", ok3, "3^(2M+1) > M^7 for M in 2..300, M!=3 ; (M+1)^(2M+1) < M^(2M+3) for 3..300")

# ---------- Theorem 4: r = 1 witnesses (translates of a closed cube, half-side S = 3) ----------


def r1_shatter(X, D, S):
    """Count subsets A of X realised as X cap (c + [-S,S]^D) for some center c (doubled grid)."""
    n = len(X)
    found = 0
    for m in range(1 << n):
        A = [X[i] for i in range(n) if (m >> i) & 1]
        if not A:
            found += 1                    # a far-away center realises the empty set
            continue
        rng = [range(2 * (max(x[c] for x in A) - S), 2 * (min(x[c] for x in A) + S) + 1) for c in range(D)]
        hit = False
        for cen in itertools.product(*rng):
            mm = 0
            for i, x in enumerate(X):
                if all(abs(2 * x[c] - cen[c]) <= 2 * S for c in range(D)):
                    mm |= 1 << i
            if mm == m:
                hit = True
                break
        found += 1 if hit else 0
    return found


X3 = [(2, 0, 2), (-2, 0, 2), (0, 2, -2), (0, -2, -2)]
for D in (3, 4, 5):
    X = [p + (0,) * (D - 3) for p in X3]
    for j in range(3, D):
        X.append(tuple(0 if c < 3 else (4 if c == j else 2) for c in range(D)))
    if MUT == 6 and D == 3:
        X = [(2, 0, 2), (-2, 0, 2), (0, 2, -2), (0, 0, 0)]
    n = r1_shatter(X, D, 3)
    report("T4-D%d" % D, n == 1 << len(X), "points=%d patterns=%d/%d" % (len(X), n, 1 << len(X)))

print("SUMMARY fails=%d" % len(FAILS) + (" " + ",".join(FAILS) if FAILS else ""))
sys.exit(1 if FAILS else 0)
