"""Independent exact checks for the note on sparse equilibria in two-player games.

Standard library only (math, fractions, itertools, sys); all comparisons are in exact
integer or rational arithmetic.  Usage:  check_independent_sparseeq.py [--mutate N]
with N in 1..7; every mutation plants one false statement and must end with exit code 1.
"""
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt

MUT = int(sys.argv[2]) if len(sys.argv) == 3 and sys.argv[1] == "--mutate" else 0
results = []


def report(name, ok, note):
    results.append(ok)
    print(("ok   " if ok else "FAIL ") + name + " | " + note)


def region(r, m):
    return [(l, j) for l in range(m) for j in range(m) if l + j <= r]


def area(r, m):
    c = max(0, 2 * m - 2 - r)
    return m * m - c * (c + 1) // 2


def bstar(r):
    return min((F(2 * m, area(r, m)), m) for m in range(1, r + 2))


# ---------------------------------------------------------------- A. the constant
def check_constant():
    ok = all(len(region(r, m)) == area(r, m) for r in range(2, 25) for m in range(1, r + 2))
    for r in range(2, 301):
        b, m = bstar(r)
        n, d = b.numerator, b.denominator
        # b < (2+sqrt2)/(r+1)  <=>  n(r+1) - 2d < d sqrt2
        s = n * (r + 1) - 2 * d
        ok &= s < 0 or s * s < 2 * d * d
        # b >= 1/(R - sqrt(Q/2)), R = r+3/2, Q = (r+1)(r+2) <=> sqrt(Q/2) <= R - 1/b
        t = F(2 * r + 3, 2) - 1 / b
        ok &= t > 0 and t * t >= F((r + 1) * (r + 2), 2)
        ok &= (b < F(4, r + 2)) if r >= 3 else (b == F(4, r + 2))
    if MUT == 1:
        ok &= bstar(3)[0] < F(3, 4)
    report("A constant", ok, "area formula; 1/(r+3/2-sqrt((r+1)(r+2)/2)) <= B*(r) < (2+sqrt2)/(r+1), r<=300")


# ---------------------------------------------------------------- B. LP duality
def flow_certificate(r, need, cap):
    """Split `need` units per cell (l,j), l+j<=r, between row l and column j with every
    row and every column carrying at most `cap`.  Returns the row shares or None."""
    cells = [(l, j) for l in range(r + 1) for j in range(r + 1 - l)]
    share = dict((c, need) for c in cells)           # all demand first on rows
    load = [0] * (2 * r + 2)
    for (l, j) in cells:
        load[l] += need
    while True:
        over = [v for v in range(2 * r + 2) if load[v] > cap]
        if not over:
            return share
        src = over[0]
        parent = {src: None}
        queue = [src]
        end = None
        while queue and end is None:
            v = queue.pop(0)
            for (l, j) in cells:
                if v == l and share[(l, j)] > 0:
                    w = r + 1 + j
                elif v == r + 1 + j and share[(l, j)] < need:
                    w = l
                else:
                    continue
                if w not in parent:
                    parent[w] = (v, (l, j))
                    if load[w] < cap:
                        end = w
                        break
                    queue.append(w)
        if end is None:
            return None
        path = []
        w = end
        while parent[w] is not None:
            v, c = parent[w]
            path.append((v, c))
            w = v
        amt = min([load[src] - cap, cap - load[end]]
                  + [share[c] if v == c[0] else need - share[c] for v, c in path])
        for v, c in path:
            share[c] += -amt if v == c[0] else amt
        load[src] -= amt
        load[end] += amt


def check_duality():
    ok = True
    values = []
    for r in range(2, 13):
        b, m = bstar(r)
        w = F(1, area(r, m))
        cells = region(r, m)
        rows = sum(max([w if (l, j) in cells else F(0) for j in range(r + 1)]) for l in range(r + 1))
        primal = 2 * rows
        need, cap = b.numerator, b.denominator
        if MUT == 2:
            need += 1
        share = flow_certificate(r, need, cap)
        good = share is not None and primal == b
        if good:
            for i in range(r + 1):
                good &= sum(share[(i, j)] for j in range(r + 1 - i)) <= cap
                good &= sum(need - share[(l, i)] for l in range(r + 1 - i)) <= cap
            good &= all(0 <= x <= need for x in share.values())
        ok &= good
        values.append(str(b))
    report("B duality", ok, "primal = dual for r=2..12: " + " ".join(values))


# ---------------------------------------------------------------- C. index sets and averaging
def check_scheme():
    ok = True
    for r in range(2, 11):
        for m in range(2, r + 2):
            cells = set(region(r, m))
            t = [None] + [k for k in range(1, m)]          # t_1 < ... < t_{m-1}
            mid = m
            s = [None] + [2 * m - k for k in range(1, m)]  # s_{m-1} < ... < s_1
            core = set(range(1, 2 * m))
            coords1, coords2 = set(), set()
            for (l, j) in cells:
                early = tuple(t[1:l + 1])
                late = tuple(sorted(s[1:j + 1]))
                if (l + 1, j) in cells:
                    a = early + (mid,) + late
                    b = tuple(t[1:l + 2]) + late
                    ok &= a == tuple(sorted(a)) and b == tuple(sorted(b))
                    ok &= set(a) <= core and set(b) <= core and len(a) == len(b) <= r
                    # first l+1 maps act on player 1: (t_1..t_l, tested) and (t_1..t_{l+1})
                    ok &= a[:l + 1] == early + (mid,) and a[l + 1:] == b[l + 1:] == late
                    coords1.add((l + 1, j))
                elif l + 1 < m and l + j + 1 <= r:
                    ok = False
                if (l, j + 1) in cells:
                    a = early + (mid,) + late
                    b = early + tuple(sorted(s[1:j + 2]))
                    ok &= a == tuple(sorted(a)) and b == tuple(sorted(b))
                    ok &= set(b) <= core and len(a) == len(b) <= r
                    ok &= a[:l] == b[:l] == early
                    coords2.add((l, j + 1))
            ok &= len(coords1) == len(coords2) == area(r, m) - m
            # sharpness of the averaging step: f(l)=l/(m) type path, last image 1, start 0
            total = F(0)
            for j in range(m):
                last = max(l for l in range(m) if (l, j) in cells)
                f = [F(l, last + 1) for l in range(last + 2)]
                total += sum(f[l + 1] - f[l] for l in range(last + 1))
            want = m if MUT != 3 else m - 1
            ok &= total == want
    report("C scheme", ok, "index sets, order of maps, sizes <= r, coordinate count |P|-m, boundary = m per player")


# ---------------------------------------------------------------- D. tower heights
def clog(n):
    return 0 if n <= 1 else (n - 1).bit_length()


def tower_rank(n):
    k, v = 0, 1
    while v < n:
        k += 1
        if v >= 65536:
            return 5 if (n - 1).bit_length() <= 65536 else 6
        v = 2 ** v
    return k


def height_for(d, r, m):
    b = F(2 * m, area(r, m))
    if b >= d:
        return None
    x = (2 - b) / (d - b)
    bins = x.numerator // x.denominator + 1
    if b + (2 - b) / bins >= d:
        return None
    e = 2 * (area(r, m) - m)
    lq = clog(bins ** e) if e < 5000 else e * clog(bins)
    return r + tower_rank(clog(3 * (2 * m - 2) * lq) + lq)


def height(d):
    best, r = None, 2
    while best is None or r + 4 < best:
        for m in range(max(2, (r + 1) // 2), r + 2):
            h = height_for(d, r, m)
            if h is not None and (best is None or h < best):
                best = h
        r += 1
    return best


def check_heights():
    ok = True
    rows = []
    for e in (2, 4, 5, 10, 20):
        old = 96 * e + 1
        same, nine, full = height(F(1, 4 * e)), height(F(9, 10 * e)), height(F(1, e))
        rows.append("1/%d:%d->%d/%d/%d" % (e, old, same, nine, full))
        for d in (F(1, 4 * e), F(1, e)):
            p, q = d.denominator, d.numerator
            r = (2 * p + isqrt(2 * p * p)) // q + 1
            b = bstar(r)[0]
            ok &= d - b > d * d / 5
            ok &= height(d) <= height_for(d, r, bstar(r)[1])
    want = [(2, 32, 11), (4, 59, 18), (5, 73, 22), (10, 142, 39), (20, 279, 73)]
    for e, h1, h2 in want:
        for d, h in ((F(1, 4 * e), h1), (F(1, e), h2)):
            p, q = d.denominator, d.numerator
            r = (2 * p + isqrt(2 * p * p)) // q + 1
            ok &= height_for(d, r, bstar(r)[1]) == h
    if MUT == 4:
        ok &= height(F(1, 8)) < 26
    # size of log2 x at delta = 10^-10000 exceeds twr(5) = 2^65536
    ok &= 2 * 4 * 10 ** 20000 * 2 * 33219 > 2 ** 65536
    report("D heights", ok, "eps:old->delta=eps/4 / 0.9eps / eps  " + "  ".join(rows))


# ---------------------------------------------------------------- E. order-type example
def check_threshold():
    ok = True
    for big in (5, 40):
        support = {0}
        for k in range(1, big):
            u = lambda i, j: 1 if i >= j else 0
            ok &= all(u(k, k) - u(x, k) == 1 for x in support)
            ok &= all(u(k, 0) - u(x, 0) == 0 for x in support)
            support |= {k}
        ok &= len(support) == big
    report("E threshold", ok, "one fixed opponent strategy per round allows any number of rounds")


# ---------------------------------------------------------------- F. exact algorithm runs
def solve_linear(a, b):
    n = len(a)
    m = [list(a[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        p = next((i for i in range(c, n) if m[i][c] != 0), None)
        if p is None:
            return None
        m[c], m[p] = m[p], m[c]
        m[c] = [x / m[c][c] for x in m[c]]
        for i in range(n):
            if i != c and m[i][c] != 0:
                m[i] = [x - m[i][c] * y for x, y in zip(m[i], m[c])]
    return [row[n] for row in m]


def saddle(a):
    """Exact optimal strategies of the matrix game max_z min_y z'Ay (square kernels)."""
    nr, nc = len(a), len(a[0])
    for k in range(1, min(nr, nc) + 1):
        for rs in combinations(range(nr), k):
            for cs in combinations(range(nc), k):
                zs = solve_linear([[a[i][j] for i in rs] + [F(-1)] for j in cs] + [[F(1)] * k + [F(0)]],
                                  [F(0)] * k + [F(1)])
                ys = solve_linear([[a[i][j] for j in cs] + [F(-1)] for i in rs] + [[F(1)] * k + [F(0)]],
                                  [F(0)] * k + [F(1)])
                if zs is None or ys is None or min(zs[:k]) < 0 or min(ys[:k]) < 0:
                    continue
                z, y = [F(0)] * nr, [F(0)] * nc
                for i, v in zip(rs, zs):
                    z[i] = v
                for j, v in zip(cs, ys):
                    y[j] = v
                v = zs[k]
                if v == ys[k] and all(sum(z[i] * a[i][j] for i in range(nr)) >= v for j in range(nc)) \
                        and all(sum(a[i][j] * y[j] for j in range(nc)) <= v for i in range(nr)):
                    return z, y
    return None


def val(u, p, q):
    return sum(p[i] * u[i][j] * q[j] for i in range(len(p)) for j in range(len(q)))


def gaps(u1, u2, nu):
    """(CCE gap 1, ex-post gap 1, CCE gap 2, ex-post gap 2) of a list of (weight, p, q)."""
    n1, n2 = len(u1), len(u1[0])
    dev1 = [[sum(u1[i][j] * q[j] for j in range(n2)) for i in range(n1)] for _, p, q in nu]
    dev2 = [[sum(u2[i][j] * p[i] for i in range(n1)) for j in range(n2)] for _, p, q in nu]
    c1 = sum(w * val(u1, p, q) for w, p, q in nu)
    c2 = sum(w * val(u2, p, q) for w, p, q in nu)
    w = [x[0] for x in nu]
    return (max(sum(w[t] * dev1[t][i] for t in range(len(nu))) for i in range(n1)) - c1,
            sum(w[t] * max(dev1[t]) for t in range(len(nu))) - c1,
            max(sum(w[t] * dev2[t][j] for t in range(len(nu))) for j in range(n2)) - c2,
            sum(w[t] * max(dev2[t]) for t in range(len(nu))) - c2)


def weighted(u1, u2, c, rounds):
    n1, n2 = len(u1), len(u1[0])
    p = [F(1)] + [F(0)] * (n1 - 1)
    out = []
    for _ in range(rounds):
        base = [sum(p[i] * ((1 - c) * u1[i][j] + c * u2[i][j]) for i in range(n1)) for j in range(n2)]
        z, y = saddle([[(1 - c) * u1[i][j] - base[j] for j in range(n2)] for i in range(n1)])
        out.append((F(1, rounds), p, y))
        p = z
    return out


def mix(xi, a, b):
    return [(xi * w, p, q) for w, p, q in a if xi] + [((1 - xi) * w, p, q) for w, p, q in b if xi != 1]


def transpose(u):
    return [list(c) for c in zip(*u)]


def games(count, n1, n2, seed):
    x = seed
    for _ in range(count):
        g = []
        for _k in range(2):
            rows = []
            for _i in range(n1):
                row = []
                for _j in range(n2):
                    x = (x * 1103515245 + 12345) % 2147483648
                    row.append(F((x // 65536) % 9, 8))
                rows.append(row)
            g.append(rows)
        yield g[0], g[1]


def check_algorithms():
    ok = True
    mixed_two = mixed_search = runs = 0
    special = [([[F(0), F(1, 2)], [F(1, 2), F(1)]], [[F(1), F(0)], [F(0), F(1)]]),
               ([[F(1, 2), F(0)], [F(1), F(0)]], [[F(1), F(0)], [F(0), F(0)]]),
               ([[F(0), F(0)], [F(1), F(1)]], [[F(1), F(1, 2)], [F(0), F(0)]])]
    # player 2 matches player 1, whose best reply always moves on: gap 2 is very negative
    special.append(([[F(15, 32) * int(z == (y + 1) % 3) for y in range(3)] for z in range(3)],
                    [[F(int(x == y)) for y in range(3)] for x in range(3)]))
    pool = special + list(games(14, 2, 2, 5)) + list(games(10, 3, 3, 77)) + list(games(8, 2, 3, 901))
    for u1, u2 in pool:
        for eps in (F(1, 2), F(1, 4), F(2, 7), F(1, 8)):
            runs += 1
            # two orders of the players, T = ceil(1/eps), exact saddle points
            rounds = -((-eps.denominator) // eps.numerator)
            nu = weighted(u1, u2, F(1, 2), rounds)
            sw = [(w, p, q) for w, q, p in weighted(transpose(u2), transpose(u1), F(1, 2), rounds)]
            a, ea, b, _ = gaps(u1, u2, nu)
            a2, _, b2, eb2 = gaps(u1, u2, sw)
            ok &= ea + b <= F(1, rounds) and a2 + eb2 <= F(1, rounds) and a <= ea and b2 <= eb2
            if a <= eps:
                res = nu
            else:
                mixed_two += 1
                res = mix((eps - a2) / (a - a2), nu, sw)
            g = gaps(u1, u2, res)
            ok &= g[0] <= eps and g[2] <= eps and len(res) <= 2 * rounds
            # reciprocal weights c = 1/i, T = floor(1/eps) + 1, one-sided ex-post output
            rounds = eps.denominator // eps.numerator + 1
            slack = eps - F(1, rounds)
            top = 1 - ((-slack.denominator) // slack.numerator)
            seen = {}

            def run(i):
                if i not in seen:
                    c = F(1, i)
                    dist = weighted(u1, u2, c, rounds)
                    g0 = gaps(u1, u2, dist)
                    seen[i] = (dist, g0[1], g0[2], (1 - c) * g0[1] + c * g0[2] <= (1 - c) / rounds)
                return seen[i]
            if run(1)[1] <= eps:
                res = run(1)[0]
            else:
                lo, hi = 1, top
                ok &= run(top)[1] <= eps
                while hi - lo > 1:
                    midpoint = (lo + hi) // 2
                    if run(midpoint)[1] > eps:
                        lo = midpoint
                    else:
                        hi = midpoint
                a, a2 = run(lo)[1], run(hi)[1]
                res = mix((eps - a2) / (a - a2), run(lo)[0], run(hi)[0])
                mixed_search += 1
            ok &= all(x[3] for x in seen.values())
            g = gaps(u1, u2, res)
            bound = eps if MUT != 5 else eps / 4
            ok &= g[1] <= bound and g[2] <= eps and len(res) <= 2 * rounds
    ok &= mixed_two > 0 and mixed_search > 0
    report("F algorithms", ok, "%d exact runs; mixing used %d (two orders) and %d (weight search) times"
           % (runs, mixed_two, mixed_search))


# ---------------------------------------------------------------- G. mixing inequality
def check_mixing():
    ok = True
    count = 0
    grid = [F(k, 6) for k in range(1, 7)]
    for eps in (F(1, 10), F(1, 3)):
        for c, d in product(grid, grid):
            if d > c:
                continue
            tol = eps * d / c if MUT != 6 else eps * d / c + F(1, 50)
            for a in (eps + F(1, 30), 2 * eps, F(1)):
                for a2 in (F(-1, 5), F(0), eps / 2, eps):
                    b = (eps - (1 - c) * a) / c
                    b2 = (tol - (1 - d) * max(a2, 0)) / d
                    xi = (eps - a2) / (a - a2)
                    ok &= xi * a + (1 - xi) * a2 == eps and xi * b + (1 - xi) * b2 <= eps
                    count += 1
    # a 3x3 game showing that the threshold tol = eps c'/c cannot be raised (c=1/2, c'=1/4)
    eps = F(1, 10)
    u1 = [[F(3, 10), F(0), F(0)], [F(1, 2), F(1, 2), F(0)], [F(0), F(0), F(0)]]
    u2 = [[F(1, 2), F(0), F(1, 2)], [F(0), F(13, 50), F(1, 2)], [F(0), F(0), F(0)]]
    e = [[F(int(i == j)) for j in range(3)] for i in range(3)]
    n1, n2 = [(F(1), e[0], e[0])], [(F(1), e[1], e[1])]
    g1, g2 = gaps(u1, u2, n1), gaps(u1, u2, n2)
    ok &= F(1, 2) * g1[0] + F(1, 2) * g1[2] == eps and g1[0] == 2 * eps
    ok &= F(3, 4) * g2[0] + F(1, 4) * g2[2] == F(6, 100) and g2[0] == 0
    for k in range(101):
        g = gaps(u1, u2, mix(F(k, 100), n1, n2))
        ok &= max(g[0], g[2]) > eps
    report("G mixing", ok, "%d boundary cases; 3x3 game with tolerance 6/100 > 5/100 and no good mixture" % count)


# ---------------------------------------------------------------- H. gap separations
def ce_gap1(u1, mu):
    n1, n2 = len(u1), len(u1[0])
    return sum(max(sum(mu.get((x, y), F(0)) * (u1[z][y] - u1[x][y]) for y in range(n2))
                   for z in range(n1)) for x in range(n1))


def pure_gaps(u1, u2, mu):
    n1, n2 = len(u1), len(u1[0])
    c1 = max(sum(w * (u1[z][y] - u1[x][y]) for (x, y), w in mu.items()) for z in range(n1))
    e1 = sum(w * (max(u1[z][y] for z in range(n1)) - u1[x][y]) for (x, y), w in mu.items())
    c2 = max(sum(w * (u2[x][z] - u2[x][y]) for (x, y), w in mu.items()) for z in range(n2))
    return c1, ce_gap1(u1, mu), e1, c2


def check_separations():
    q = F(1, 4)
    u = [[2 * q, q], [q, 2 * q], [F(1), F(0)], [F(0), F(1)]]
    zero = [[F(0)] * 2 for _ in range(4)]
    h = F(1, 2)
    first = pure_gaps(u, zero, {(0, 0): h, (1, 1): h})
    second = pure_gaps(u, zero, {(2, 0): q, (2, 1): q, (0, 0): q, (1, 1): q})
    ok = first[:3] == (0, h, h) and second[:3] == (0, q, h)
    for eps in (F(1, 8), F(1, 10), F(1, 100)):
        v = F(1, 2)
        u1 = [row + [v, v] for row in u] + [[F(0), F(0), v - 2 * eps, F(0)], [F(0), F(0), F(0), v - 2 * eps]]
        u2 = [[F(0)] * 4 for _ in range(4)] + [[F(0), F(0), 2 * eps, F(0)], [F(0), F(0), F(0), 2 * eps]]
        n1 = {(4, 2): h, (5, 3): h}
        n2 = {(0, 0): h, (1, 1): h}
        g1, g2 = pure_gaps(u1, u2, n1), pure_gaps(u1, u2, n2)
        both = dict((k, w / 2) for k, w in list(n1.items()) + list(n2.items()))
        g = pure_gaps(u1, u2, both)
        ok &= g1 == (2 * eps, 2 * eps, 2 * eps, -eps) and g2 == (0, h, h, 0)
        ok &= g[0] <= eps and g[3] <= 0 and g[1] == eps + q
        if MUT == 7:
            ok &= g[1] <= eps
    report("H separations", ok, "4x2 gaps (0,1/2,1/2) and (0,1/4,1/2); 6x4 game: mixture is eps-CCE with CE gap eps+1/4")


check_constant()
check_duality()
check_scheme()
check_heights()
check_threshold()
check_algorithms()
check_mixing()
check_separations()
print("checks %d passed %d" % (len(results), sum(results)))
sys.exit(0 if all(results) else 1)
