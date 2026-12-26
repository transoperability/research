#!/usr/bin/env python3
"""Independent check of the few-mode near-pure Gaussian tomography claims
(answer to arXiv:2612.18669v1, Sec. 4.2, "Homodyne tomography under an impurity promise").

Usage: python3 -I -B check_independent_fewmode_gaussian.py [--mutate 1|2|3|4]

Written separately from the original verifier. Exact parts use fractions.Fraction;
the tail and second-moment parts use a fixed-seed Monte Carlo (pure Python LCG).
With no flag every check must pass (exit 0). Each --mutate k plants one false
claim and the run must fail (exit 1):
  1  drop the anti-squeezed term (a-1)(Omega F)(Omega F)^T from C_F
  2  envelope constant 12 replaced by 3
  3  tail exponent raised by one half-step (n=2: sqrt(2) tau^2)
  4  homodyne floor 1/(10 g) replaced by 1/g
"""
import math
import sys
from fractions import Fraction as Fr
from itertools import product

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stdout.write("usage: python3 -I -B check_independent_fewmode_gaussian.py [--mutate 1|2|3|4]\n")
    sys.exit(2)

FAILS = []
COUNT = [0]


def ok(cond, label):
    COUNT[0] += 1
    if not cond:
        FAILS.append(label)


# ---------------------------------------------------------------- exact algebra
def solve(A, b):
    m = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(m):
        p = next(r for r in range(c, m) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(m):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[r][m] for r in range(m)]


def s_disk(wx, wy, a):
    w2 = wx * wx + wy * wy
    num = 2 * (2 * (1 + wx) + (a - 1) * (1 - w2))
    den = a * ((1 - wx) ** 2 + wy * wy) + ((1 + wx) ** 2 + wy * wy) / a + 2 * (1 - w2)
    return num / den


def sphere_point(z):
    """Inverse stereographic projection: rational point on S^{len(z)}."""
    q = sum(t * t for t in z)
    return [Fr(2 * t, q + 1) for t in z] + [Fr(q - 1, q + 1)]


def s_matrix(n, F, d, a, anti=True):
    u, v = F[:n], F[n:]
    OF = v + [-t for t in u]
    dim = 2 * n
    C = [[Fr(0)] * dim for _ in range(dim)]
    for i in range(dim):
        for j in range(dim):
            val = (1 / a - 1) * F[i] * F[j]
            if anti:
                val += (a - 1) * OF[i] * OF[j]
            if i == j:
                val += 1 + (1 / d[i] if i < n else d[i - n])
            C[i][j] = val / 2
    x = solve(C, F)
    return sum(f * y for f, y in zip(F, x))


def W_of(n, F, d):
    u, v = F[:n], F[n:]
    r = [(dj - 1) / (dj + 1) for dj in d]
    wx = sum(r[j] * (u[j] * u[j] - v[j] * v[j]) for j in range(n))
    wy = sum(2 * r[j] * u[j] * v[j] for j in range(n))
    return wx, wy, r


# E1: Theorem 1(1) exact Woodbury / complex-disk identity against full 2n x 2n solve
seeds = [(1,), (2,), (1, 2, 3), (3, -1, 2), (2, 1, -1, 3, 1), (1, -2, 1, 1, 3),
         (1, 1, 2, -1, 1, 3, 2), (2, -1, 1, 3, 1, 1, -2)]
d_sets = {1: [[Fr(1)], [Fr(7, 3)], [Fr(10 ** 6)]],
          2: [[Fr(1), Fr(1)], [Fr(2), Fr(9, 4)], [Fr(10 ** 5), Fr(1)]],
          3: [[Fr(1), Fr(3), Fr(10 ** 4)], [Fr(5, 2), Fr(5, 2), Fr(5, 2)]],
          4: [[Fr(1), Fr(2), Fr(3), Fr(4)], [Fr(10 ** 4)] * 4]}
for z in seeds:
    F = sphere_point(list(z))
    n = len(F) // 2
    for d in d_sets[n]:
        for a in (Fr(1), Fr(3, 2), Fr(2), Fr(36), Fr(1000)):
            wx, wy, _ = W_of(n, F, d)
            lhs = s_matrix(n, F, d, a, anti=(MUT != 1))
            ok(wx * wx + wy * wy <= 1, "E1 |W|<=1")
            ok(lhs == s_disk(wx, wy, a), "E1 Woodbury identity n=%d a=%s" % (n, a))

# E2: Theorem 1(2) envelope s <= 2a (equality at W=1) and s <= 12/|1-W| when a|1-W| >= 1
K = 3 if MUT == 2 else 12
pts = [(Fr(1), Fr(0)), (Fr(-1), Fr(0)), (Fr(0), Fr(0)), (Fr(0), Fr(1))]
for t in (Fr(1, 1000), Fr(1, 50), Fr(1, 7), Fr(1, 2), Fr(1), Fr(3)):  # unit circle
    pts.append(((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)))
for e in (Fr(1, 10 ** 6), Fr(1, 1000), Fr(1, 36), Fr(1, 6), Fr(1, 2)):  # near W = 1
    pts += [(1 - e, Fr(0)), (1 - e, e / 2), (1 - 2 * e, e)]
for wx, wy in pts:
    if wx * wx + wy * wy > 1:
        continue
    d2 = (1 - wx) ** 2 + wy * wy
    for a in (Fr(1), Fr(2), Fr(6), Fr(36), Fr(37), Fr(1000), Fr(10 ** 6)):
        s = s_disk(wx, wy, a)
        ok(0 <= s <= 2 * a, "E2 0<=s<=2a")
        if wx == 1 and wy == 0:
            ok(s == 2 * a, "E2 equality at W=1")
        if a * a * d2 >= 1:
            ok(s * s * d2 <= K * K, "E2 s|1-W|<=%d at W=(%s,%s) a=%s" % (K, wx, wy, a))

# E3: Lemma 2.1 algebra: 1-Re W identity and ||r.u||^2 >= 1-3tau on {1-Re W <= tau}
for n in (2, 3, 4):
    for rv in product((Fr(0), Fr(1, 2), Fr(99, 100), Fr(1)), repeat=n):
        for tau in (Fr(1, 1000), Fr(1, 60), Fr(1, 6)):
            u2 = [Fr(0)] * n
            v2 = [Fr(0)] * n
            v2[0] = tau / 3
            if n > 1:
                u2[1] = tau / 5
            u2[0] = 1 - v2[0] - u2[1]
            reW = sum(rv[j] * (u2[j] - v2[j]) for j in range(n))
            ok(1 - reW == sum((1 - rv[j]) * u2[j] + (1 + rv[j]) * v2[j] for j in range(n)),
               "E3 identity")
            if 1 - reW <= tau:
                ru = sum(rv[j] * rv[j] * u2[j] for j in range(n))
                ok(ru >= 1 - 3 * tau and ru >= Fr(1, 2), "E3 floor")

# E4: Theorem 3 homodyne floor on the region g in [1/a, 1/4], |y| <= g (a >= 2)
cfloor = 1 if MUT == 4 else 10
for a in (Fr(2), Fr(4), Fr(36), Fr(1000), Fr(10 ** 6)):
    for g in sorted({1 / a, 2 / a, Fr(1, 10), Fr(1, 4)}):
        if not (1 / a <= g <= Fr(1, 4)):
            continue
        for y in (Fr(0), g / 2, g, -g):
            s = s_disk(1 - 2 * g, 2 * y, a)
            ok(cfloor * g * s >= 1, "E4 homodyne floor 1/(%d g) a=%s g=%s y=%s" % (cfloor, a, g, y))

# E5: constants of Theorem 2 / Lemma 2.1 (pi > 223/71)
pi_lo = Fr(223, 71)
ok(2304 ** 2 < 6 * 941 ** 2, "E5 2304/sqrt6 < 941")
ok(576 ** 2 < 3 * 333 ** 2, "E5 576/sqrt3 < 333")
ok(32 < 4 * pi_lo ** 2, "E5 4sqrt2/pi < 2")
ok(128 < 16 * pi_lo ** 2, "E5 8sqrt2/pi < 4")
ok(abs(288 * 4 * 2 * math.sqrt(1 / 6) - 2304 / math.sqrt(6)) < 1e-9, "E5 n=4 layer cake")
ok(abs(288 * math.sqrt(2) * 2 * math.sqrt(36 / 6) - 576 / math.sqrt(3) * 6) < 1e-6, "E5 n=2 layer cake")

# E6: Theorem 4 two-point parameters (PDF Eqs. (169), (171), (173))
for t in (Fr(0), Fr(1, 100), Fr(1), Fr(2), Fr(5, 2), Fr(3)):
    ok((1 + t) * (1 - t / 2) ** 2 <= 1, "E6 impurity <= t/2")
    ok((1 + t) * (1 - t / 6) ** 2 >= 1, "E6 trace distance >= t/6 (x=t)")
for eps in (Fr(1, 1000), Fr(1, 25), Fr(3, 25)):
    t = 25 * eps  # mixed-state choice, k = 1
    ok(t <= 3 and t / 12 > 2 * eps, "E6 separation > 2 eps at eps=%s" % eps)
    for E in (Fr(1), Fr(10), Fr(10 ** 4)):
        a = 2 * E
        ok(max(a, (1 + t) / a, Fr(1)) / 2 <= E, "E6 energy bound")

# ---------------------------------------------------------------- Monte Carlo
state = [0x9E3779B97F4A7C15]


def rnd():
    state[0] = (state[0] * 6364136223846793005 + 1442695040888963407) % (1 << 64)
    return ((state[0] >> 11) + 0.5) / (1 << 53)


def gauss():
    return math.sqrt(-2.0 * math.log(rnd())) * math.cos(2.0 * math.pi * rnd())


N = 60000
TAUS = (1 / 6, 1 / 20, 1 / 60)
shift = 0.5 if MUT == 3 else 0.0
tail_bound = {2: lambda t: math.sqrt(2) * t ** (1.5 + shift),
              3: lambda t: 2 * t ** (2 + shift),
              4: lambda t: 4 * t ** (2.5 + shift)}
moment_bound = {2: lambda a: 5184 + 333 * math.sqrt(a),
                3: lambda a: 5184 + 576 * math.log(a / 36),
                4: lambda a: 6125.0}
for n in (2, 3, 4):
    profiles = [[1.0] * n, [0.0] * n, [0.95] * n, [1.0] + [0.0] * (n - 1), [1.0] + [0.5] * (n - 1)]
    for r in profiles:
        hits = [0, 0, 0]
        mom = {100.0: 0.0, 10000.0: 0.0}
        for _ in range(N):
            x = [gauss() for _ in range(2 * n)]
            nr = math.sqrt(sum(t * t for t in x))
            u = [t / nr for t in x[:n]]
            v = [t / nr for t in x[n:]]
            wx = sum(r[j] * (u[j] * u[j] - v[j] * v[j]) for j in range(n))
            wy = sum(2 * r[j] * u[j] * v[j] for j in range(n))
            dist = math.hypot(1 - wx, wy)
            for i, tau in enumerate(TAUS):
                if dist <= tau:
                    hits[i] += 1
            for a in mom:
                w2 = wx * wx + wy * wy
                s = 2 * (2 * (1 + wx) + (a - 1) * (1 - w2)) / (
                    a * dist * dist + ((1 + wx) ** 2 + wy * wy) / a + 2 * (1 - w2))
                mom[a] += s * s
        for i, tau in enumerate(TAUS):
            p = hits[i] / N
            se = math.sqrt(max(p, 1.0 / N) / N)
            ok(p <= tail_bound[n](tau) + 3 * se,
               "MC tail n=%d r=%s tau=%.4f p=%.5f bound=%.5f" % (n, r[:2], tau, p, tail_bound[n](tau)))
        for a in mom:
            ok(mom[a] / N <= moment_bound[n](a), "MC second moment n=%d a=%g" % (n, a))
        if r == [1.0] * n:
            sys.stdout.write("homodyne n=%d  Pr[|1-W|<=tau] at tau=1/6,1/20,1/60: %s   E[s^2] a=1e2,1e4: %.2f %.2f\n"
                             % (n, " ".join("%.5f" % (h / N) for h in hits), mom[100.0] / N, mom[10000.0] / N))

sys.stdout.write("CHECKS=%d FAILS=%d MUTATION=%d\n" % (COUNT[0], len(FAILS), MUT))
for f in FAILS[:5]:
    sys.stdout.write("FAIL " + f + "\n")
sys.exit(1 if FAILS else 0)
