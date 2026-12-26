#!/usr/bin/env python3
"""Independent exact checks of the linear theory of the moist shallow-water
model of Da Yang (arXiv:2612.35762), built from the dispersion relation Eq. (14)
of that paper alone.

Notation (rates):  a = 1/tau_u, b = 1/tau_r, d = 1/tau_q,
                   rD = F_K/tau_CD, rH = F_K/tau_CH, w2 = c^2 K^2, M = Mhat.
Clearing Eq. (14) by c^2 K^2 (1/tau~_u)(1/tau~_r) gives the cubic
   P(s) = (s+a)(s+b)(s+d) + rD (s+a)(s+b) + rH (s+a)(s+d) + w2 (s + d + M rD).

Checks
  1. P(s) = c^2K^2 (s - RHS_14(s)) at random rational points (exact).
  2. H2 = a1 a2 - a0 with M = 1 - x expands into positive monomials only
     (no negative coefficient), so for M <= 1 the cubic has no root pair on the
     imaginary axis; Routh count = 1 iff a0 < 0.
  3. Large-w2 Hopf threshold M = 1 + (a + b + rH)/rD and the exact w2 at which
     H2 = 0 for given rates.
  4. Neutral curve: a0 = 0 with F = (1+u)^(-2), u = (l_c K)^2, equals
     Lam^2 (eps (1+u)^2 + B0) - u (mu - eps (1+u)^2) up to a positive factor,
     where Lam = l_c / l_grav, eps = tau_CD/tau_q, B0 = 1 + eps tau_r/tau_CH,
     mu = |Mhat|; Phi(u) = u (mu - eps y^2)/(eps y^2 + B0) is unimodal.
  5. Exact two-sided bracketing of the cutoffs by the asymptotic Eqs. (15),
     (16) on a grid of rational parameters (bisection in exact fractions).

Usage: python3 check_independent_moist_shallow_water.py [--mutate N]
Exit 0 if all checks pass, 1 otherwise. Standard library only.
"""
import sys
from fractions import Fraction as Fr

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
    try:
        MUT = int(sys.argv[2])
    except ValueError:
        sys.stderr.write("usage: check_independent_moist_shallow_water.py [--mutate 1|2|3]\n")
        sys.exit(2)
    if MUT not in (1, 2, 3):
        sys.stderr.write(f"error: invalid --mutate value {MUT}; expected 1, 2, or 3\n")
        sys.exit(2)
elif len(sys.argv) != 1:
    sys.stderr.write("usage: check_independent_moist_shallow_water.py [--mutate 1|2|3]\n")
    sys.exit(2)

FAIL = []


def need(c, msg):
    if not c:
        FAIL.append(msg)
    return c


# deterministic pseudo-random rationals
_state = [12345]


def rnd(lo=1, hi=40, den=8):
    _state[0] = (_state[0] * 1103515245 + 12345) % (1 << 31)
    return Fr(lo + _state[0] % (hi - lo + 1), den)


def coeffs(a, b, d, rD, rH, w2, M):
    a2 = a + b + d + rD + rH
    a1 = a * b + a * d + b * d + rD * (a + b) + rH * (a + d) + w2
    a0 = a * b * d + rD * a * b + rH * a * d + w2 * (d + M * rD)
    if MUT == 1:
        a1 = a1 - rH * d  # drop one term
    return a2, a1, a0


# ---------- 1. cubic equals cleared Eq. (14) ----------
bad1 = 0
for _ in range(200):
    tu, tr, tq, tCD, tCH = (1 / rnd() for _ in range(5))
    F = 1 / (1 + rnd(1, 20, 4)) ** 2
    c2K2 = rnd(1, 60, 4)
    M = rnd(-40, 20, 8)
    s = rnd(1, 30, 16)
    itu, itr, itq = 1 / tu + s, 1 / tr + s, 1 / tq + s
    rhs = -F * M / tCD - 1 / tq - (itu * itr / c2K2) * (itq + F * (1 / tCD + itq / (itr * tCH)))
    a2, a1, a0 = coeffs(1 / tu, 1 / tr, 1 / tq, F / tCD, F / tCH, c2K2, M)
    P = ((s + a2) * s + a1) * s + a0
    if P != c2K2 * (s - rhs):
        bad1 += 1
need(bad1 == 0, "cubic != cleared Eq.14 at %d points" % bad1)
print("CHECK1 cubic vs cleared Eq.(14): 200 points, mismatches", bad1)

# ---------- 2. H2 positivity for M <= 1, symbolic ----------
# polynomials as dict exponent-tuple -> int over variables (a,b,d,rD,rH,w2,x)
NV = 7


def V(i):
    e = [0] * NV
    e[i] = 1
    return {tuple(e): 1}


def C(c):
    return {tuple([0] * NV): c} if c else {}


def add(*ps):
    r = {}
    for p in ps:
        for e, c in p.items():
            r[e] = r.get(e, 0) + c
    return {e: c for e, c in r.items() if c}


def mul(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            r[e] = r.get(e, 0) + c1 * c2
    return {e: c for e, c in r.items() if c}


def neg(p):
    return {e: -c for e, c in p.items()}


a, b, d, rD, rH, w2, x = (V(i) for i in range(NV))
A2 = add(a, b, d, rD, rH)
A1 = add(mul(a, b), mul(a, d), mul(b, d), mul(rD, add(a, b)), mul(rH, add(a, d)), w2)
Mx = add(C(1), neg(x))
if MUT == 2:
    Mx = add(C(2), neg(x))  # M = 2 - x: should produce negative monomials
A0 = add(mul(mul(a, b), d), mul(rD, mul(a, b)), mul(rH, mul(a, d)), mul(w2, add(d, mul(Mx, rD))))
H2 = add(mul(A1, A2), neg(A0))
npos = sum(1 for c in H2.values() if c > 0)
nneg = sum(1 for c in H2.values() if c < 0)
need(nneg == 0, "H2 has %d negative monomials" % nneg)
print("CHECK2 H2 = a1 a2 - a0 with M = 1 - x: positive monomials", npos, "negative", nneg)

# Routh count on random instances with M <= 1
bad2 = 0
for _ in range(300):
    pa, pb, pd, pD, pH, pw = (rnd(1, 40, 8) for _ in range(6))
    M = rnd(-80, 8, 8)
    a2_, a1_, a0_ = coeffs(pa, pb, pd, pD, pH, pw, M)
    h2 = a1_ * a2_ - a0_
    # Routh first column: 1, a2, h2/a2, a0
    col = [Fr(1), a2_, h2 / a2_, a0_]
    changes = sum(1 for u, v in zip(col, col[1:]) if (u > 0) != (v > 0))
    if h2 <= 0 or changes != (1 if a0_ < 0 else 0):
        bad2 += 1
need(bad2 == 0, "Routh count wrong at %d instances" % bad2)
print("CHECK2b Routh: 300 instances with M <= 1, unstable roots = [a0 < 0], failures", bad2)

# ---------- 3. large-w2 Hopf threshold and exact w2 at H2 = 0 ----------
ra, rb, rq_, rDv, rHv = Fr(2, 5), Fr(1, 10), Fr(1, 5), Fr(4, 5), Fr(6, 5)
Mh = 1 + (ra + rb + rHv) / rDv
need(Mh == Fr(25, 8), "Hopf threshold %s" % Mh)
# H2 is affine in w2: H2 = h0 + h1 w2
def H2val(w, M):
    a2_, a1_, a0_ = coeffs(ra, rb, rq_, rDv, rHv, w, M)
    return a1_ * a2_ - a0_
h0 = H2val(Fr(0), Fr(4))
h1 = H2val(Fr(1), Fr(4)) - h0
wcrit = -h0 / h1
need(wcrit == Fr(1633, 350), "w2_crit at M=4 is %s" % wcrit)
need(h1 == (ra + rb + rq_ + rDv + rHv) - (rq_ + 4 * rDv), "slope of H2 in w2")
print("CHECK3 M_Hopf(large w2) =", Mh, " w2 at H2=0 for M=4:", wcrit)

# ---------- 4. neutral curve and unimodality ----------
# a0 = 0 with F = 1/y^2, y = 1+u, w2 = (c^2/l_c^2) u; divide by a*b*rD0 etc.
bad4 = 0
for _ in range(100):
    tu, tr, tq, tCD, tCH = (1 / rnd() for _ in range(5))
    c2, lc2 = rnd(1, 50, 2), rnd(1, 20, 16)
    mu = rnd(1, 60, 8)
    u = rnd(1, 40, 8)
    y = 1 + u
    F = 1 / (y * y)
    a0_ = coeffs(1 / tu, 1 / tr, 1 / tq, F / tCD, F / tCH, c2 * u / lc2, -mu)[2]
    eps = tCD / tq
    B0 = 1 + eps * tr / tCH
    Lam2 = lc2 / (c2 * tu * tr)
    Q = Lam2 * (eps * y * y + B0) - u * (mu - eps * y * y)
    factor = (c2 / lc2) * (1 / tCD) / (y * y)  # positive
    if a0_ != factor * Q:
        bad4 += 1
need(bad4 == 0, "neutral curve mismatch %d" % bad4)
# unimodality: Phi'(u) has the sign of N(y) = -eps^2 y^4 - eps(3B0+mu) y^2 + 2 eps(B0+mu) y + B0 mu
bad4b = 0
for _ in range(100):
    eps, mu, B0 = rnd(1, 30, 8), rnd(1, 80, 8), rnd(8, 60, 8)
    if mu <= eps:
        continue
    N1 = -eps ** 2 - eps * (3 * B0 + mu) + 2 * eps * (B0 + mu) + B0 * mu
    if N1 != (mu - eps) * (B0 + eps):
        bad4b += 1
    # derivative check of Phi numerator at a random y by exact difference quotient identity
    yv = rnd(9, 40, 8)
    num = -eps ** 2 * yv ** 4 - eps * (3 * B0 + mu) * yv ** 2 + 2 * eps * (B0 + mu) * yv + B0 * mu
    uv = yv - 1
    # Phi'(u) * (eps y^2 + B0)^2 computed directly
    g = uv * (mu - eps * yv ** 2)
    gp = (mu - eps * yv ** 2) - 2 * eps * yv * uv
    h = eps * yv ** 2 + B0
    hp = 2 * eps * yv
    if gp * h - g * hp != num:
        bad4b += 1
need(bad4b == 0, "unimodality identities failed %d" % bad4b)
# benchmark eps=1/4, mu=9/4, B0=4: Phi max at u=1, value 1/4; Q at Lam^2=1/4 is (u-1)^2(4u+17)/16
eps, mu, B0 = Fr(1, 4), Fr(9, 4), Fr(4)
Phi = lambda u: u * (mu - eps * (1 + u) ** 2) / (eps * (1 + u) ** 2 + B0)
need(Phi(Fr(1)) == Fr(1, 4), "Phi(1) benchmark")
for uu in (Fr(0), Fr(1, 3), Fr(2), Fr(7, 5)):
    q = Fr(1, 4) * (eps * (1 + uu) ** 2 + B0) - uu * (mu - eps * (1 + uu) ** 2)
    need(q == (uu - 1) ** 2 * (4 * uu + 17) / 16, "benchmark Q factorisation at %s" % uu)
need(Fr(10, 8700) == Fr(1, 870), "Lam_ref")
print("CHECK4 neutral curve identity 100/100 ok" if bad4 == 0 else "CHECK4 neutral curve FAILED",
      "| unimodality identities ok" if bad4b == 0 else "| unimodality FAILED", "| benchmark Lam_crit^2 = 1/4")

# ---------- 5. bracketing of the cutoffs ----------
def Qf(u, Lam2, eps, mu, B0):
    y = 1 + u
    return Lam2 * (eps * y * y + B0) - u * (mu - eps * y * y)


def bisect(lo, hi, f, it=60):
    flo = f(lo)
    for _ in range(it):
        m = (lo + hi) / 2
        fm = f(m)
        if (fm > 0) == (flo > 0):
            lo, flo = m, fm
        else:
            hi = m
    return lo, hi


tested = 0
bad5 = 0
for i in range(120):
    eps, mu, B0 = rnd(1, 20, 16), rnd(10, 80, 8), rnd(8, 60, 8)
    if mu <= eps:
        continue
    # asymptotic short cutoff: (1+u)^2 = mu/eps, exact value bracketed by bisection on (1+u)^2 - mu/eps
    lo, hi = bisect(Fr(0), Fr(10 ** 6), lambda u: (1 + u) ** 2 - mu / eps)
    uS_asym_lo, uS_asym_hi = lo, hi
    # peak of Phi: root of N on y in (1, sqrt(mu/eps)+1)
    Nf = lambda yv: -eps ** 2 * yv ** 4 - eps * (3 * B0 + mu) * yv ** 2 + 2 * eps * (B0 + mu) * yv + B0 * mu
    ylo, yhi = bisect(Fr(1), 1 + uS_asym_hi, Nf)
    upk = ylo - 1
    pmax = upk * (mu - eps * ylo ** 2) / (eps * ylo ** 2 + B0)
    if pmax <= 0:
        continue
    Lam2 = pmax * rnd(1, 7, 8)  # 1/8 .. 7/8 of the critical value: a band exists
    if MUT == 3:
        Lam2 = pmax * 2  # no band: bracketing search must fail
    f = lambda u: Qf(u, Lam2, eps, mu, B0)
    if not (f(upk) < 0):
        bad5 += 1
        continue
    uL_lo, uL_hi = bisect(Fr(0), upk, f)
    uS_lo, uS_hi = bisect(upk, uS_asym_hi, f)
    uL_asym = Lam2 * (B0 + eps) / (mu - eps)
    ok = uL_asym < uL_lo and uL_hi < uS_lo and uS_hi < uS_asym_lo
    tested += 1
    if not ok:
        bad5 += 1
need(tested >= 30 and bad5 == 0, "bracketing failed %d of %d" % (bad5, tested))
print("CHECK5 bracketing K_L(asym) < K_L < K_S < K_S(asym):", tested, "parameter sets, failures", bad5)

if FAIL:
    print("FAIL:", "; ".join(FAIL))
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
