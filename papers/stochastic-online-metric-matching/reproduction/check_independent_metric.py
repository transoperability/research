"""Independent exact checks for the stochastic online metric matching note.
Standard library only; rational arithmetic throughout.  Optional argument
--mutate N (1..7) corrupts one ingredient; every such run must exit 1."""
import sys
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, factorial

MUT = int(sys.argv[2]) if len(sys.argv) == 3 and sys.argv[1] == "--mutate" else 0
FAILED = []


def check(name, ok):
    print(("ok    " if ok else "FAIL  ") + name)
    if not ok:
        FAILED.append(name)


def pmf(n, p):
    return [comb(n, i) * p**i * (1 - p)**(n - i) for i in range(n + 1)]


def two(k, p):
    w = pmf(k, p)
    return sum(w[i] * w[j] * abs(i - j) for i in range(k + 1) for j in range(k + 1))


def match(D, x, y):
    return min(sum(D[a][b] for a, b in zip(x, q)) for q in set(permutations(y)))


def multisets(mu, k):
    out = {}
    for t in product(range(len(mu)), repeat=k):
        w = F(1)
        for i in t:
            w *= mu[i]
        if w:
            s = tuple(sorted(t))
            out[s] = out.get(s, 0) + w
    return list(out.items())


def a_of(D, mu, k):
    L = multisets(mu, k)
    return sum(u * v * match(D, x, y) for x, u in L for y, v in L)


def tree_metric(n, edges):
    """edges: (child, parent, length), parent < child. Returns D and cut sides."""
    D = [[0] * n for _ in range(n)]
    for c, q, l in edges:
        for v in range(c):
            D[c][v] = D[v][c] = D[q][v] + l
    sides = []
    for c, q, l in edges:
        side = {c}
        for c2, q2, _ in edges:
            if q2 in side:
                side.add(c2)
        sides.append((side, l))
    return D, sides


# ---- A. tree metrics: edge decomposition, stepwise growth, T_n < 2 a_n
trees = [
    (4, [(1, 0, 1), (2, 1, 3), (3, 1, 2)], [F(1, 7), F(2, 7), F(3, 7), F(1, 7)]),
    (5, [(1, 0, 2), (2, 0, 1), (3, 2, 1), (4, 2, 5)], [F(1, 5)] * 5),
    (3, [(1, 0, 1), (2, 1, 4)], [F(1, 2), F(1, 3), F(1, 6)]),
]
for no, (n, edges, mu) in enumerate(trees, 1):
    D, sides = tree_metric(n, edges)
    K = 3
    a = [a_of(D, mu, k) for k in range(1, K + 1)]
    b = [sum(l * two(k, sum(mu[v] for v in s)) for s, l in sides) for k in range(1, K + 1)]
    check(f"A{no} matching cost = sum over tree edges, k<=3", a == b)
    check(f"A{no} 2k a(k+1) >= (2k+1) a(k)", all(2 * k * a[k] >= (2 * k + 1) * a[k - 1] for k in range(1, K)))

step = 2 if MUT == 1 else 1
ok = True
for d in (2, 3, 5, 7, 12):
    for c in range(1, d // 2 + 1):
        v = [two(k, F(c, d)) for k in range(1, 15)]
        T = F(0)
        for k in range(1, 15):
            T += v[k - 1] / k
            ok &= T < 2 * v[k - 1]
            if k < 14:
                ok &= 2 * k * v[k] >= (2 * k + step) * v[k - 1]
                if 2 * c == d:
                    ok &= 2 * k * v[k] == (2 * k + step) * v[k - 1]
check("A4 two-point step inequality (equality at p=1/2) and T_n < 2 a_n, n<=14", ok)

# ---- B. polynomial identity, both sides at k+1 distinct points of beta (degree <= k)
ok = True
for k in range(1, 13):
    for t in range(k + 1):
        be = F(t, k + 1)
        c = [F(comb(2 * m, m), 4**m) for m in range(k + 1)]
        u = [sum(comb(r, m) * (1 - be)**(r - m) * be**m * c[m] for m in range(r + 1)) for r in range(k + 1)]
        top = k if MUT == 2 else k + 1
        rhs = sum(comb(k, s + 1) * c[s] * (1 - be)**(k - s) * be**s for s in range(top - 1))
        ok &= 2 * k * u[k] - sum(u[:k]) == rhs
check("B  polynomial identity for k<=12 (k+1 nodes each)", ok)

# ---- C. the edge formula is false off trees (4-cycle)
C4 = [[0, 1, 2, 1], [1, 0, 1, 2], [2, 1, 0, 1], [1, 2, 1, 0]]
q = [F(1, 4)] * 4
want = F(3, 2) if MUT == 3 else F(25, 16)
check("C1 4-cycle: cost({0,2},{1,3}) = 2 while both cut differences are 0", match(C4, (0, 2), (1, 3)) == 2)
check("C2 4-cycle, uniform: a_2 = 25/16, cut formula gives 3/2", a_of(C4, q, 2) == want and 2 * two(2, F(1, 2)) == F(3, 2))

# ---- D. Soar with fixed servers, two points: formula versus direct simulation


def b_fixed(n, s, j, p):
    w = pmf(j, p)
    return sum(F(comb(s, r) * comb(n - s, j - r), comb(n, j)) * w[i] * abs(r - i)
               for r in range(max(0, j - n + s), min(j, s) + 1) for i in range(j + 1))


def soar(n, s, p):
    return sum(b_fixed(n, s, j, p) / j for j in range(1, n + 1))


def direct(s0, s1, p, memo):
    """Expected cost of the policy: real request + j-1 samples, optimal match."""
    if s0 + s1 == 0:
        return F(0)
    if (s0, s1) not in memo:
        j = s0 + s1
        w = pmf(j - 1, p)
        tot = F(0)
        for real, pr in ((0, p), (1, 1 - p)):
            for i, wi in enumerate(w):
                r0 = i + (real == 0)
                have, need = (s0, r0) if real == 0 else (s1, j - r0)
                stay = F(min(have, need), need)   # uniform among tied identical requests
                go = 1 - stay
                if stay:
                    n0, n1 = (s0 - 1, s1) if real == 0 else (s0, s1 - 1)
                    tot += pr * wi * stay * direct(n0, n1, p, memo)
                if go:
                    n0, n1 = (s0, s1 - 1) if real == 0 else (s0 - 1, s1)
                    tot += pr * wi * go * (1 + direct(n0, n1, p, memo))
        memo[(s0, s1)] = tot
    return memo[(s0, s1)]


check("D1 step-cost formula = direct policy recursion, n<=8",
      all(soar(n, s, p) == direct(s, n - s, p, {}) for n in range(1, 9) for s in range(n + 1)
          for p in (F(1, 2), F(1, 3), F(1, 5))))
R = [soar(2 * m, m, F(1, 2)) / b_fixed(2 * m, m, 2 * m, F(1, 2)) for m in range(1, 13)]
first = [F(3, 2), F(61, 36), F(271, 150)]
if MUT == 4:
    first[1] = F(60, 36)
check("D2 balanced ratios 3/2, 61/36, 271/150", R[:3] == first)
check("D3 balanced ratios increase and stay below 2.5707 for m<=12", all(x < y for x, y in zip(R, R[1:])) and R[-1] < F(25707, 10000))
ok = True
for n in range(1, 11):
    for s in range(n + 1):
        for c in range(1, 12):
            p = F(c, 12)
            o = b_fixed(n, s, n, p)
            ok &= soar(n, s, p) <= 5 * o
            if n % 2 == 0:
                ok &= soar(n, s, p) <= R[n // 2 - 1] * o
check("D4 grid n<=10, p=c/12: ratio <= 5; for even n never above the balanced case", ok)

# ---- E. general metrics: T_n <= C a_n with C = 93/20, all cases with rational bounds
C = F(456, 100) if MUT == 5 else F(93, 20)


def ln_hi(z):
    y = F(z - 1) / (z + 1)
    N = 12
    return 2 * sum(y**(2 * r + 1) / (2 * r + 1) for r in range(N)) + 2 * y**(2 * N + 1) / ((2 * N + 1) * (1 - y * y))


H = [F(0)]
for i in range(1, 121):
    H.append(H[-1] + F(1, i))
l3, l53, h15 = ln_hi(3), ln_hi(F(5, 3)), H[15]
check("E1 n<=58: H_n < C", H[58] < C)
g = lambda x: h15 * 2 / (1 + x) + 1 + 2 * ln_hi((1 + x) / 2) + F(1, 16)
x0 = H[59] - h15
check("E2 case 2a: both endpoints (decreasing then increasing)", max(g(x0), g(F(5))) < C)
d = F(1, 111)
f = lambda x: h15 / (x - 2 - d) + 1 + 2 * l3 + F(1, 16) + ln_hi((x - 2 - d) / (3 - d)) + F(1, 16) / (3 - d)
check("E3 case 2b: index facts and both endpoints", H[110] <= h15 + 2 and max(f(F(5)), f(F(23, 2) - h15)) < C)


def Hf(n):  # outward rounded harmonic sum, 30 digits
    S = 10**30
    return F(sum(S // i for i in range(1, n + 1)), S), F(sum(-(-S // i) for i in range(1, n + 1)), S)


e = F(1, 2601)
check("E4 case 3: thresholds r>=2600, s>=350, q>=47",
      Hf(2600)[1] <= F(17, 2) and Hf(350)[1] <= F(13, 2) and H[47] <= F(9, 2) - e)
tot = C / 5 + 1 + 2 * l3 + F(1, 351) + l53 + ln_hi(3 / (3 - e)) + 1 / ((3 - e) * 48)
check("E5 case 3: induction closes", tot <= C)

# ---- F. what the two inequalities alone allow: E(x) = inf_m (2/(1+x/m))^m


def env(x):
    best, m = F(1), 1
    while True:
        v = (2 / (1 + x / m))**m
        if v >= best and m > x:
            return best
        best = min(best, v)
        m += 1


N = 45
A = [None] + [env(H[N] - H[j]) for j in range(1, N + 1)]
half = F(2, 3) if MUT == 6 else F(1, 2)
check("F1 the envelope sequence satisfies monotonicity and the growth bound, n=45",
      all(A[j] <= A[k] and A[k] >= half * (H[k] - H[j] + 1) * A[j] for k in range(1, N + 1) for j in range(1, k + 1)))
h, X = F(1, 40), 40
vals = [env(i * h) for i in range(X * 40 + 1)]
lo = h * sum(F(int(v * 10**15), 10**15) for v in vals[1:])
hi = h * sum(F(int(v * 10**15) + 1, 10**15) for v in vals[:-1]) + 6 * vals[-1]
check("F2 4.549 < integral of E < 4.575", F(4549, 1000) < lo and hi < F(4575, 1000))

# ---- G. one-sided growth bound (H_k - H_j + 1) c_j <= a_k on small metrics
K23 = [[0, 2, 1, 1, 1], [2, 0, 1, 1, 1], [1, 1, 0, 2, 2], [1, 1, 2, 0, 2], [1, 1, 2, 2, 0]]


def big_match(D, x, y):
    k, dp = len(x), {0: 0}
    for i in range(k):
        nx = {}
        for mask, v in dp.items():
            seen = set()
            for t in range(k):
                if not mask >> t & 1 and y[t] not in seen:
                    seen.add(y[t])
                    key = mask | 1 << t
                    val = v + D[x[i]][y[t]]
                    if val < nx.get(key, 10**9):
                        nx[key] = val
        dp = nx
    return dp[2**k - 1]


def one_sided(D, m, j):
    mu = [F(1, m)] * m
    y = [v for v in range(m) for _ in range(j)]
    return sum(w * F(big_match(D, [v for v in x for _ in range(m)], y), m) for x, w in multisets(mu, j))


fac = 2 if MUT == 7 else 1
ok = True
for D, m in ((C4, 4), (K23, 5)):
    aa = [a_of(D, [F(1, m)] * m, k) for k in (1, 2, 3)]
    for j in (1, 2):
        c = one_sided(D, m, j)
        ok &= all(fac * (H[k] - H[j] + 1) * c <= aa[k - 1] for k in range(j, 4))
check("G  one-sided growth bound on the 4-cycle and K_{2,3}, j<=2, k<=3", ok)

print("ALL CHECKS PASS" if not FAILED else f"{len(FAILED)} CHECK(S) FAILED")
sys.exit(1 if FAILED else 0)
