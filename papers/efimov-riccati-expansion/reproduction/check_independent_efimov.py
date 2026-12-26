#!/usr/bin/env python3
"""Independent check of leading-logarithm claims built on arXiv:2612.35019v1
(Z. Wang, "Logarithmic structure of the Efimov function and universal
relations at the three-atom threshold").

Usage: python3 -I -B check_independent_efimov.py [--mutate 1|2|3]

Every check starts from the paper's own equations:
  (S37)/(S38) generating function and recurrence (Supplement p. 6, PDF p. 18),
  (12), (13a), (27), (35)-(38c), (42a)-(42b), (58), (60), (64)-(66), Table I.
Exact parts use fractions.Fraction; quantities involving pi, sqrt(3), s0
use math floats and are compared with the digits the paper prints.
A mutation must make the script fail (rc 1).
"""
import math
import sys
from fractions import Fraction as Fr
from itertools import product

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stderr.write("usage: python3 -I -B check_independent_efimov.py [--mutate 1|2|3]\n")
    sys.exit(2)

FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + info) if info else ""))
    if not ok:
        FAILS.append(name)


# ---------- polynomial helpers: lists of Fractions, index = power of v ----------
def padd(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def pmul(a, b):
    if not a or not b:
        return []
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r)


def pscale(a, c):
    return trim([c * x for x in a])


def trim(a):
    a = [Fr(x) for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def peval(a, x):
    s = Fr(0) if isinstance(x, Fr) else 0.0
    for c in reversed(a):
        s = s * x + c
    return s


NMAX = 16
QUAD = 4 if MUT == 1 else 6          # mutation 1: wrong quadratic coefficient in (S37)


def g_recurrence(nmax):
    """(S38): g1 = 1, (j+1) g_{j+1} = 2 g_j + 6 v sum_{k=1}^{j-1} g_k g_{j-k}."""
    g = [[], [Fr(1)]]
    for j in range(1, nmax):
        conv = []
        for k in range(1, j):
            conv = padd(conv, pmul(g[k], g[j - k]))
        nxt = padd(pscale(g[j], 2), pmul([Fr(0), Fr(QUAD)], conv))
        g.append(pscale(nxt, Fr(1, j + 1)))
    return g


G = g_recurrence(NMAX)

# ---------- 1. closed form (S37) G = tan(by)/(b - tan(by)), b^2 = 6v - 1 ----------
# tan(by)/b = sum_k t_k (b^2)^k y^(2k+1); tan coefficients from sin/cos by exact division.
N = NMAX + 1
sin_c = [Fr(0)] * N
cos_c = [Fr(0)] * N
for k in range(N):
    if k % 2 == 1:
        sin_c[k] = Fr((-1) ** ((k - 1) // 2), math.factorial(k))
    else:
        cos_c[k] = Fr((-1) ** (k // 2), math.factorial(k))
tan_c = [Fr(0)] * N
for k in range(N):
    s = sin_c[k] - sum(tan_c[i] * cos_c[k - i] for i in range(k))
    tan_c[k] = s  # cos_c[0] = 1
# tau(y) in Q[w][[y]] with w = b^2: coefficient of y^(2k+1) is t_{2k+1} w^k
tau = [[] for _ in range(N)]
for m in range(1, N, 2):
    tau[m] = trim([Fr(0)] * ((m - 1) // 2) + [tan_c[m]])
# G = tau / (1 - tau) = sum_{r>=1} tau^r
Gs = [[] for _ in range(N)]
powr = [[Fr(1)]] + [[] for _ in range(N - 1)]
for r in range(1, N):
    nxt = [[] for _ in range(N)]
    for a in range(N):
        if not powr[a]:
            continue
        for b in range(N - a):
            if tau[b]:
                nxt[a + b] = padd(nxt[a + b], pmul(powr[a], tau[b]))
    powr = nxt
    for k in range(N):
        Gs[k] = padd(Gs[k], powr[k])


def w_to_v(p):
    """substitute w = 6v - 1"""
    out, wp = [], [Fr(1)]
    for c in p:
        out = padd(out, pscale(wp, c))
        wp = pmul(wp, [Fr(-1), Fr(6)])
    return out


ok = all(w_to_v(Gs[n]) == G[n] for n in range(1, NMAX + 1))
check("C1 closed form (S37) == recurrence (S38), n=1..%d" % NMAX, ok)

# ---------- 2. paper-printed g2..g5 ((13b)-(13e), (S39)) ----------
paper = {2: [1], 3: [Fr(2, 3), 2], 4: [Fr(1, 3), 4], 5: [Fr(2, 15), Fr(66, 15), Fr(72, 15)]}
check("C2 g2..g5 match paper (13b)-(13e)/(S39)", all(G[n] == trim(p) for n, p in paper.items()))

# ---------- 3. claimed g6, g7, g8 ----------
claim = {6: [Fr(2, 45), Fr(52, 15), Fr(68, 5)],
         7: [Fr(4, 315), Fr(76, 35), Fr(144, 7), Fr(408, 35)],
         8: [Fr(1, 315), Fr(8, 7), Fr(768, 35), Fr(1488, 35)]}
check("C3 claimed g6, g7, g8 exact", all(G[n] == claim[n] for n in claim),
      " ; ".join("g%d=%s" % (n, G[n]) for n in (6, 7, 8)))

# degree floor((n-1)/2) and strictly positive coefficients
check("C4 deg g_n = floor((n-1)/2), all coeffs > 0, n=1..%d" % NMAX,
      all(len(G[n]) - 1 == (n - 1) // 2 and all(c > 0 for c in G[n]) for n in range(1, NMAX + 1)))

# ---------- 4. tangent-number leading coefficient law ----------
tnum = {k: tan_c[2 * k - 1] * math.factorial(2 * k - 1) for k in range(1, (N + 1) // 2)}
check("C5a tangent numbers 1,2,16,272,7936,353792",
      [tnum[k] for k in range(1, 7)] == [1, 2, 16, 272, 7936, 353792])
lc_exp = (lambda n: (n - 1) // 2 + (1 if MUT == 3 else 0))   # mutation 3: wrong power of 6
ok = True
for n in range(1, NMAX + 1):
    k = n // 2 + 1
    if k not in tnum:
        continue
    if G[n][-1] != Fr(6 ** lc_exp(n)) * tnum[k] / math.factorial(n):
        ok = False
check("C5b LC_v(g_n) = 6^floor((n-1)/2) T_(floor(n/2)+1)/n!, n=1..%d" % NMAX, ok)

# boundary values
check("C6 g_n(0) = 2^(n-1)/n!", all(peval(G[n], Fr(0)) == Fr(2 ** (n - 1), math.factorial(n)) for n in range(1, NMAX + 1)))
check("C7 g_n(1/6) = 1", all(peval(G[n], Fr(1, 6)) == 1 for n in range(1, NMAX + 1)))
check("C8 g3,g4,g5 at v=1/3 = 4/3, 5/3, 32/15",
      [peval(G[n], Fr(1, 3)) for n in (3, 4, 5)] == [Fr(4, 3), Fr(5, 3), Fr(32, 15)])

# ---------- 5. syzygies: v = (3 g3 - 2)/6 ----------
c7 = 41 if MUT == 2 else 40       # mutation 2: wrong constant
g3 = G[3]
sq = pmul(g3, g3)
cu = pmul(sq, g3)
one = [Fr(1)]
syz = [
    (G[4], padd(pscale(g3, 2), pscale(one, -1))),
    (pscale(G[5], 5), padd(padd(pscale(sq, 6), pscale(g3, 3)), pscale(one, -4))),
    (pscale(G[6], 5), padd(padd(pscale(sq, 17), pscale(g3, -14)), pscale(one, 2))),
    (pscale(G[7], 35), padd(padd(padd(pscale(cu, 51), pscale(sq, 78)), pscale(g3, -134)), pscale(one, c7))),
]
check("C9 four syzygies as identities in Q[v]", all(a == b for a, b in syz))

# with Table I numbers: rho_n = C_n C_2^(n-3)/C_3^(n-2) = g_{n-1}
C = {2: -7.249837483, 3: -2.664696594, 4: -3.431350185, 5: -2.162416393, 6: -2.121154306}
rho = {n: C[n] * C[2] ** (n - 3) / C[3] ** (n - 2) for n in (4, 5, 6)}
r4 = rho[4]
check("C10 Table I: rho5 = 2 rho4 - 1 and 5 rho6 = 6 rho4^2 + 3 rho4 - 4",
      abs(rho[5] - (2 * r4 - 1)) < 1e-7 and abs(5 * rho[6] - (6 * r4 * r4 + 3 * r4 - 4)) < 1e-6,
      "rho4=%.9f rho5=%.9f rho6=%.9f" % (rho[4], rho[5], rho[6]))

# ---------- 6. constants (12), (13a), C7 of (S39) ----------
s0 = 1.0062378251                         # p. 2
u = 2 / (math.pi * math.sqrt(3))
v = 4 * math.pi / (3 * math.sqrt(3)) - 1
c4L = -16 * v / math.pi / math.tanh(math.pi * s0)
check("C11 (13a) c4L vs Table I -7.249837483", abs(c4L + 7.249837483) < 2e-9, "%.10f" % c4L)
check("C12 v from Table I: (3 rho4 - 2)/6 = v", abs((3 * r4 - 2) / 6 - v) < 1e-7, "v=%.10f" % v)
C7 = c4L * u ** 5 * peval([float(x) for x in G[6]], v)
check("C13 g6 reproduces paper's printed C7 = -1.57193576204 (S39)", abs(C7 + 1.57193576204) < 1e-9, "%.11f" % C7)

# ---------- 7. pole of G and margin ----------
beta = math.sqrt(6 * v - 1)
R = math.atan(beta) / beta
check("C14 beta^2 in (7.51,7.52), R=atan(b)/b in (0.4455059,0.4455061)",
      7.51 < beta * beta < 7.52 and 0.4455059 < R < 0.4455061, "beta^2=%.8f R=%.9f" % (beta * beta, R))
Rneg = (math.pi - math.atan(beta)) / beta
check("C15 nearest negative pole farther", Rneg > R, "|y-|=%.6f" % Rneg)
ymin = u / (2 * math.e)
check("C16 |u theta^2 ln theta| max on (0,1) = u/(2e), ratio < 0.152", ymin / R < 0.152, "ratio=%.6f" % (ymin / R))
# y reaches the pole on the bound branch theta in (0, 3pi/4] ?
lo, hi = 1.0, 3 * math.pi / 4
for _ in range(200):
    mid = (lo + hi) / 2
    if u * mid * mid * math.log(mid) < R:
        lo = mid
    else:
        hi = mid
check("C17 [scope] leading-log sum hits its pole at theta* < 3pi/4 (bound branch end)", lo < 3 * math.pi / 4,
      "theta*=%.6f rad" % lo)
gn = peval([float(x) for x in G[10]], v)
check("C18 Darboux g10 * 6v R^11 in (0.99,1)", 0.99 < gn * 6 * v * R ** 11 < 1, "%.8f" % (gn * 6 * v * R ** 11))

# ---------- 8. series inversion from (35)-(36) at leading log ----------
# eps = b/S - sum_{n>=2} k_n b^n (ln b)^(n-1), k_n = C_n /(2 s0 2^(n-1)), C_n = c4L u^(n-2) g_{n-1}.
# Put b = S eps tau(X), X = eps ln eps:  1 = tau - sum_n k_n S^n tau^n X^(n-1).
# Exact test with rational stand-ins for S, c4L/s0, u, v.
def inversion(Sq, cq, uq, vq, order):
    gq = [peval(G[m], vq) if m >= 1 else 0 for m in range(order + 2)]
    k = {n: cq * uq ** (n - 2) * gq[n - 1] / (2 * 2 ** (n - 1)) for n in range(2, order + 2)}
    t = [Fr(1)] + [Fr(0)] * order                    # tau coefficients in X
    for d in range(1, order + 1):                    # fixed-point iteration, one order at a time
        new = [Fr(1)] + [Fr(0)] * order
        for n in range(2, order + 2):
            pw = [Fr(1)] + [Fr(0)] * order
            for _ in range(n):
                pw = [sum(pw[i] * t[j - i] for i in range(j + 1)) for j in range(order + 1)]
            for j in range(order + 1 - (n - 1)):
                new[j + n - 1] += k[n] * Sq ** n * pw[j]
        t = new
    return [Sq * x for x in t]                       # b_{d+1} = S a_d


ok = True
for Sq, cq, uq, vq in product([Fr(3, 4), Fr(1)], [Fr(-7, 2), Fr(5, 3)], [Fr(2, 5)], [Fr(7, 5), Fr(1, 2)]):
    b = inversion(Sq, cq, uq, vq, 4)
    A = -Sq ** 3 * cq / 4                            # (38b) with c4L/s0 -> cq
    al, mu = A / Sq, Sq * uq / 2
    g3v, g4v = peval(G[3], vq), peval(G[4], vq)
    P = 2 * A * A / Sq - A * Sq * uq / 2             # (38c) with 1/(pi sqrt3) = u/2
    b4 = Sq * (-5 * al ** 3 + 5 * al ** 2 * mu - g3v * al * mu ** 2)
    b5 = Sq * (14 * al ** 4 - 21 * al ** 3 * mu + (7 + 12 * vq) * al ** 2 * mu ** 2 - g4v * al * mu ** 3)
    if not (b[1] == -A and b[2] == P and b[3] == b4 and b[4] == b5):
        ok = False
check("C19 inversion: b2=-A (37), b3=P (38c), claimed b4, b5", ok)
# mu = 0: Catalan
b = inversion(Fr(1), Fr(-2), Fr(0), Fr(1), 5)
cat = [Fr(math.comb(2 * d, d), d + 1) for d in range(1, 6)]
check("C20 u=0 limit: a_d = (-1)^d Catalan(d) alpha^d", all(b[d] == (-1) ** d * cat[d - 1] * Fr(1, 2) ** d for d in range(1, 6)))

# numerical (38c)
S, Anum = 0.98348745925, 1.71346059248
check("C21 (38a)-(38c): S, A, P from c2, c4L", abs(2 * s0 / (s0 + 1.040026854) - S) < 1e-9
      and abs(-S ** 3 * c4L / (4 * s0) - Anum) < 1e-9
      and abs(2 * Anum ** 2 / S - Anum * S / (math.pi * math.sqrt(3)) - 5.660788481) < 1e-8)

# ---------- 9. contact-width relations ----------
W0, W1, K, K1 = 2 * math.pi * Anum, 4 * math.pi * 5.660788481, 16 * math.pi * Anum, 48 * math.pi * 5.660788481
check("C22 (42a),(42b),(58),(60) printed digits; K=8W0, K1=12W1 (64)",
      abs(W0 - 10.76599042) < 1e-7 and abs(W1 - 71.13556602) < 1e-6 and abs(K - 86.12792335) < 1e-6
      and abs(K1 - 853.62679) < 1e-4 and abs(K / W0 - 8) < 1e-12 and abs(K1 / W1 - 12) < 1e-12)
check("C23 (65)/(66): 8 pi n(n-1) / (2 pi (-1)^(n+1)(n-1)) = 4n(-1)^(n+1), n=2..12",
      all(Fr(8 * n * (n - 1), 2 * (-1) ** (n + 1) * (n - 1)) == 4 * n * (-1) ** (n + 1) for n in range(2, 13)))

print("RESULT: %s (%d failed)" % ("ALL PASS" if not FAILS else "FAIL", len(FAILS)))
sys.exit(1 if FAILS else 0)
