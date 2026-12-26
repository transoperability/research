#!/usr/bin/env python3
"""Independent exact checks for integrated heat generation in a multilayer slab.

Model and notation follow Siasiev, arXiv:2612.34611v1: observation
Y = P f(zL, zR; mu) - B with f = (zL + A)(zR + mu)/(zL + zR + S), mu in [0, S]
(Eq. (41)); symmetric-experiment estimator Eq. (25); matched design Theorem 3
(Eqs. (37)-(39)); interval bounds K-, K+ (Eq. (44)) and Theorem 4 (Eq. (45)).
Benchmark: S = 0.87, A = 0.566, zL, zR in [0.05, 1] (Sections 4.3 and 5.2).

Checks
  A. Three symmetric experiments: worst-case noise gain of Eq. (25),
     L3 = sum_i |(2 z_i + S) / prod_{j != i}(z_i - z_j)|, equals
     2(2 z2 + S)/((z2 - z1)(z3 - z2)) on random rational triples; with the
     outer points fixed, the exact minimiser over a fine rational grid of z2
     sits next to (sqrt(pq) - S)/2 and the optimum equals 8/(sqrt q - sqrt p)^2.
  B. The paper's printed benchmark numbers: tau*, zR1, gamma, K*, and the
     +-2% values K- = 0.4194199431, K+ = 0.4438580193, interval [5.7731, 7.0633].
  C. Over a 6^4 grid of designs in the box, the design (low corner, high corner)
     has the largest K- at eps = 0, 1/50, 1/10; at eps = 0 its K+/K- > 1.
  D. At eps = 1/50, lowering zR1 by 1/200 from the matched optimum raises K-
     and lowers K+/K-.
  E. K- = 0 for the corner design exactly at eps = 19/21; for the matched optimum
     K- changes sign in (0.70, 0.71) (bisection to 1e-6 printed).
  F. With A, S also uncertain by +-2% (shared by both experiments), brute force
     over a 21 x 21 grid of (A, S) agrees with the corner formula for K-, K+.
Usage: python3 check_independent_heat_slab_design.py [--mutate 1|2|3|4]
"""
import sys
import random
from fractions import Fraction as Fr

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3", "4"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    print("usage: [--mutate 1|2|3|4]")
    sys.exit(2)
FAIL = []


def need(c, m):
    if not c:
        FAIL.append(m)


S0, A0 = Fr(87, 100), Fr(566, 1000)
LO, HI = Fr(1, 20), Fr(1)


def f(zL, zR, mu, A=A0, S=S0):
    return (zL + A) * (zR + mu) / (zL + zR + S)


def kbounds(d, eps, A=A0, S=S0):
    zL1, zR1, zL2, zR2 = d
    om, op = 1 - eps, 1 + eps
    lo = min(f(om * zL2, om * zR2, mu, A, S) - f(op * zL1, op * zR1, mu, A, S) for mu in (0, S))
    hi = max(f(op * zL2, op * zR2, mu, A, S) - f(om * zL1, om * zR1, mu, A, S) for mu in (0, S))
    return lo, hi


# ---------------- A ----------------
def gain3(z1, z2, z3, S):
    zs = (z1, z2, z3)
    tot = Fr(0)
    for i in range(3):
        pr = Fr(1)
        for j in range(3):
            if j != i:
                pr *= zs[i] - zs[j]
        tot += abs((2 * zs[i] + S) / pr)
    return tot


rnd = random.Random(20261224)
for _ in range(300):
    z = sorted({Fr(rnd.randint(1, 400), rnd.randint(1, 50)) for _ in range(3)})
    if len(z) < 3:
        continue
    S = Fr(rnd.randint(1, 300), rnd.randint(1, 40))
    closed = 2 * (2 * z[1] + S) / ((z[1] - z[0]) * (z[2] - z[1]))
    if MUT == 1:
        closed += Fr(1, 10 ** 9)
    need(gain3(z[0], z[1], z[2], S) == closed, "A collapse")
# exact optimum with rational witness S=1/2, z-=1/4, z+=7/4
need(gain3(Fr(1, 4), Fr(3, 4), Fr(7, 4), Fr(1, 2)) == 8, "A witness 8")
need(gain3(Fr(1, 4), Fr(1), Fr(7, 4), Fr(1, 2)) == Fr(80, 9), "A midpoint 80/9")
best = min((gain3(LO, Fr(k, 10000), HI, S0), k) for k in range(501, 9999))
p, q = 2 * LO + S0, 2 * HI + S0
zstar = ((float(p * q)) ** 0.5 - float(S0)) / 2
need(abs(best[1] / 10000 - zstar) < 2e-4, "A argmin")
lstar = 8 / ((float(q) ** 0.5 - float(p) ** 0.5) ** 2)
need(abs(float(best[0]) - lstar) < 1e-6, "A optimum value")
gmid = gain3(LO, (LO + HI) / 2, HI, S0)
print("A: benchmark z2* = %.6f, L3* = %.6f, midpoint L3 = %.6f (%.2f%% lower)" % (
    zstar, lstar, float(gmid), 100 * (1 - lstar / float(gmid))))

# ---------------- B ----------------
Xm, Xp, Vm, Vp = LO + S0 - A0, HI + S0 - A0, LO + A0, HI + A0
tau = max(Xm / Xp, Vm / Vp)
zL1, zR1 = tau * Vp - A0, tau * Xp - (S0 - A0)
NOM = (zL1, zR1, HI, HI)
Kstar = Xp * Vp / (Xp + Vp) * (1 - tau)
gam = Vp / (Xp + Vp)
need(tau == Fr(308, 783) and zL1 == LO and zR1 == Fr(818, 3915), "B design")
need(abs(float(gam) - 0.545645) < 5e-7 and abs(float(Kstar) - 0.431638) < 5e-7, "B gamma K*")
km, kp = kbounds(NOM, Fr(1, 50))
need(abs(float(km) - 0.4194199431) < 1e-10 and abs(float(kp) - 0.4438580193) < 1e-10, "B K-+")
Pl, Pu = (Fr(2762481, 10 ** 6) - Fr(1, 5)) / kp, (Fr(2762481, 10 ** 6) + Fr(1, 5)) / km
need(Fr(57731, 10 ** 4) <= Pl and Pu <= Fr(70633, 10 ** 4), "B interval")
print("B: K* = %s = %.6f, K-(2%%) = %.10f, K+(2%%) = %.10f, P in [%.9f, %.9f]" % (
    Kstar, float(Kstar), float(km), float(kp), float(Pl), float(Pu)))

# ---------------- C ----------------
CORNER = (LO, LO, HI, HI)
grid = [LO + (HI - LO) * Fr(k, 5) for k in range(6)]
for eps in (Fr(0), Fr(1, 50), Fr(1, 10)):
    kc = kbounds(CORNER, eps)[0]
    if MUT == 2:
        kc = kbounds(NOM, eps)[0] - Fr(1, 10 ** 6)
    best = max(kbounds((a, b, c, d), eps)[0] for a in grid for b in grid for c in grid for d in grid)
    need(kc >= best and kc > kbounds(NOM, eps)[0], "C corner max eps=%s" % eps)
k0 = kbounds(CORNER, Fr(0))
need(k0[1] / k0[0] > 1, "C corner not exact at eps=0")
print("C: corner design at eps=0: K- = %.6f, K+ = %.6f, K+/K- = %.6f (matched optimum: 1)" % (
    float(k0[0]), float(k0[1]), float(k0[1] / k0[0])))

# ---------------- D ----------------
SH = (zL1, zR1 - Fr(1, 200), HI, HI)
a, b = kbounds(NOM, Fr(1, 50)), kbounds(SH, Fr(1, 50))
need(b[0] > a[0] and b[1] / b[0] < a[1] / a[0], "D shift")
print("D: K- %.6f -> %.6f, K+/K- %.6f -> %.6f" % (float(a[0]), float(b[0]), float(a[1] / a[0]), float(b[1] / b[0])))

# ---------------- E ----------------
ec = (HI - LO) / (HI + LO)
if MUT == 3:
    ec = (HI - LO) / HI  # wrong formula: must be rejected
need(kbounds(CORNER, ec)[0] == 0 and kbounds(CORNER, ec - Fr(1, 10 ** 6))[0] > 0, "E corner")
lo_e, hi_e = Fr(70, 100), Fr(71, 100)
need(kbounds(NOM, lo_e)[0] > 0 and kbounds(NOM, hi_e)[0] < 0, "E nominal bracket")
for _ in range(14):
    mid = (lo_e + hi_e) / 2
    if kbounds(NOM, mid)[0] > 0:
        lo_e = mid
    else:
        hi_e = mid
print("E: corner breakdown 19/21 = %.6f; matched-optimum breakdown in [%.6f, %.6f]" % (float(ec), float(lo_e), float(hi_e)))

# ---------------- F ----------------
dA = Fr(1, 50)
e = Fr(1, 50)
om, op = 1 - e, 1 + e


def kfix(A, S):
    lo = min(f(om * HI, om * HI, mu, A, S) - f(op * zL1, op * zR1, mu, A, S) for mu in (0, S))
    hi = max(f(op * HI, op * HI, mu, A, S) - f(om * zL1, om * zR1, mu, A, S) for mu in (0, S))
    return lo, hi


corners = [kfix(A, S) for A in (A0 * (1 - dA), A0 * (1 + dA)) for S in (S0 * (1 - dA), S0 * (1 + dA))]
Kc = (min(c[0] for c in corners), max(c[1] for c in corners))
gridF = [kfix(A0 * (1 + dA * Fr(i - 10, 10)), S0 * (1 + dA * Fr(j - 10, 10))) for i in range(21) for j in range(21)]
Kg = (min(g[0] for g in gridF), max(g[1] for g in gridF))
if MUT == 4:
    Kc = (Kc[0] + Fr(1, 10 ** 9), Kc[1])
need(Kg == Kc, "F grid equals corners")
need(Kc[0] == Fr(434012924323, 1045625665000) and Kc[1] == Fr(1436888748669, 3205536005000), "F stated values")
print("F: coupled K- = %.6f, K+ = %.6f (grid 21x21 agrees: %s)" % (float(Kc[0]), float(Kc[1]), Kg == Kc))

need(ec == Fr(19, 21), "E corner value")
if FAIL:
    print("FAIL (%d): %s" % (len(FAIL), "; ".join(FAIL[:6])))
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
