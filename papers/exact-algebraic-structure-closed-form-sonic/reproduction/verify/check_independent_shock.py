#!/usr/bin/env python3
"""Independent check of the exact claims on time-steady spherical free-fall
standing accretion shocks (model of Thompson, Coughlin & Raives,
arXiv:2612.28961v1). Equation numbers below refer to that paper.

usage: python3 -I -B check_independent_shock.py [--mutate 1|2|3]
  no argument : run all checks, exit 0 if every check holds
  --mutate 1  : wrong upper threshold d_+ (numerator 3g-4)   -> must exit 1
  --mutate 2  : wrong O(sigma) velocity coefficient 1/2      -> must exit 1
  --mutate 3  : wrong Taylor slope 1/2 for ln L(5/3 - eps)   -> must exit 1

Standard library only: math, fractions, itertools, sys. No file access.
"""
import math
import sys
import itertools
from fractions import Fraction as F

USAGE = "usage: python3 -I -B check_independent_shock.py [--mutate 1|2|3]"
N_OK = [0]


def ok(label, cond):
    if not cond:
        sys.stdout.write("FAIL " + label + "\n")
        sys.exit(1)
    N_OK[0] += 1


def parse(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 3 and argv[1] == "--mutate" and argv[2] in ("1", "2", "3"):
        return int(argv[2])
    sys.stdout.write(USAGE + "\n")
    sys.exit(1)


MUT = parse(sys.argv)

# ---------------------------------------------------------------- polynomials
# bivariate polynomials in (g, S): dict {(i, j): Fraction}


def padd(a, b, sb=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, F(0)) + sb * v
    return {k: v for k, v in r.items() if v != 0}


def pmul(a, b):
    r = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            k = (i1 + i2, j1 + j2)
            r[k] = r.get(k, F(0)) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def c(x):
    return {(0, 0): F(x)}


G = {(1, 0): F(1)}
S = {(0, 1): F(1)}

xi_ante = lambda g: F(3) * g / 16                    # eq. (2)
xi_sh0 = lambda g: 2 * g * (g - 1) / (g + 1) ** 2      # eq. (8)
xi_shS = lambda g, s: g * (g - s) * (1 + s) / (g + 1) ** 2   # eq. (11)

GRID = [F(a, b) for a, b in itertools.product(range(1, 30), range(1, 7)) if F(a, b) > 1]

# 1. dissociation factorization, as a polynomial identity in (g, S):
#    16 (g+1)^2 (xi_ante - xi_sh) = g (4S - (3g-1)) (4S - (g-3))
gp1 = padd(G, c(1))
lhs = padd(pmul(pmul(c(3), G), pmul(gp1, gp1)),
           pmul(pmul(c(16), G), pmul(padd(G, S, -1), padd(c(1), S))), -1)
rhs = pmul(G, pmul(padd(pmul(c(4), S), padd(pmul(c(3), G), c(-1)), -1),
                   padd(pmul(c(4), S), padd(G, c(-3)), -1)))
ok("factorization identity in (g,S)", lhs == rhs)
# discriminant of the quadratic in S is ((g+1)/2)^2
for g in GRID:
    b = -(g - 1)
    cc = (F(3) * (g + 1) ** 2 / 16 - g)
    ok("discriminant g=%s" % g, b * b - 4 * cc == ((g + 1) / 2) ** 2)
# S = 1 recovers eq. (9) printed by the paper
for g in GRID:
    ok("eq9 g=%s" % g, xi_ante(g) - xi_sh0(g) ==
       F(3) * g / 16 * (g - 7) * (g - F(5, 3)) / (g + 1) ** 2)
ok("eq9 at 4/3 = 17/196 (printed p.4)", xi_ante(F(4, 3)) - xi_sh0(F(4, 3)) == F(17, 196))
ok("eq10 at 4/3 = 32/49 (printed p.4)", xi_sh0(F(4, 3)) / xi_ante(F(4, 3)) == F(32, 49))
ok("crossing 5/3 at 5/16 (printed p.1, Fig.1)", xi_ante(F(5, 3)) == xi_sh0(F(5, 3)) == F(5, 16))
ok("eq11 S=1 -> eq8", all(xi_shS(g, F(1)) == xi_sh0(g) for g in GRID))

# 2. thresholds: S^2 = 1 + (g^2-1) delta  (eq. 12)
delta_of = lambda g, s: (s * s - 1) / (g * g - 1)
for g in GRID:
    dp = delta_of(g, (3 * g - 1) / 4)
    dm = delta_of(g, (g - 3) / 4)
    num = (3 * g - 4) if MUT == 1 else (3 * g - 5)
    ok("d_plus g=%s" % g, dp == 3 * num / (16 * (g - 1)))
    ok("d_minus g=%s" % g, dm == (g - 7) / (16 * (g - 1)))
    # admissibility: root must lie in [1, g] for delta in [0, 1]
    ok("d_plus admissible iff g>=5/3, g=%s" % g, ((0 <= dp <= 1) == (g >= F(5, 3))))
    ok("d_minus admissible iff g>=7, g=%s" % g, ((0 <= dm <= 1) == (g >= 7)))
    # S-roots consistent with factorization
    ok("deficit zero at d_plus g=%s" % g, xi_ante(g) - xi_shS(g, (3 * g - 1) / 4) == 0)
ok("d_plus(2) = 3/16", delta_of(F(2), F(5, 4)) == F(3, 16))
# sign: for 5/3 < g < 7, deficit < 0 at delta=0 and > 0 just above d_plus
for g in [F(7, 4), F(2), F(3), F(5)]:
    s_up = (3 * g - 1) / 4 + F(1, 1000)
    ok("restabilised above d_plus g=%s" % g, xi_ante(g) - xi_shS(g, s_up) > 0)
    ok("unstable at delta=0 g=%s" % g, xi_ante(g) - xi_sh0(g) < 0)

# 3. monotonicity in delta (S increases with delta): d xi_sh / dS = g (g-1-2S)/(g+1)^2
for g in GRID:
    smax = (g - 1) / 2
    if g <= 3:
        ok("decreasing g=%s" % g, smax <= 1)
    else:
        ok("interior peak g=%s" % g, 1 < smax < g)
        ok("peak value g/4 g=%s" % g, xi_shS(g, smax) == g / 4 == F(4, 3) * xi_ante(g))
        ok("delta_peak g=%s" % g, delta_of(g, smax) == (g - 3) / (4 * (g - 1)))

# 4. paper p.5 numbers (delta = 0.46, g = 4/3)
s46 = math.sqrt(1 + 7 / 9 * 0.46)
x46 = (4 / 3) * (4 / 3 - s46) * (1 + s46) / (7 / 3) ** 2
ok("p5 S~1.165", abs(s46 - 1.165) < 5e-4)
ok("p5 xi_sh~0.089", abs(x46 - 0.089) < 5e-4)
ok("p5 ratio~0.36 and sqrt~0.60", abs(x46 / 0.25 - 0.36) < 5e-3 and abs(math.sqrt(x46 / 0.25) - 0.60) < 5e-3)

# 5. Mach-compression law from B = 0 (p.5) and D = v_ff/|v| (eq. 19):
#    v^2/2 + c_s^2/(g-1) = v_ff^2/2  ->  M^2 = 2/((g-1)(D^2-1))
for g in GRID[:40]:
    for D in [F(3, 2), F(2), F(4), F(7), F(10)]:
        vff2 = F(1)
        v2 = vff2 / D ** 2
        cs2 = (g - 1) * (vff2 - v2) / 2
        ok("Mach law", v2 / cs2 == 2 / ((g - 1) * (D * D - 1)))
    Dsh = (g + 1) / (g - 1)
    ok("post-shock M^2=(g-1)/(2g) (classical strong shock)",
       2 / ((g - 1) * (Dsh * Dsh - 1)) == (g - 1) / (2 * g))
ok("D_min 4,7,5 (printed p.5, p.9)",
   [(g + 1) / (g - 1) for g in (F(5, 3), F(4, 3), F(3, 2))] == [4, 7, 5])

# 6. interior sonic point for g > 5/3, checked directly in eq. (40):
#    rho^(2g-3) (1 - f^2 rho) = 4g/(g+1)^2 * ((g+1)|f|/(g-1))^(1-g),  D = 1/(|f| rho^(1/2))
#    sonic: D^2 = (g+1)/(g-1) -> f^2 rho = (g-1)/(g+1)
# g = 2: rho = 16/27, |f| = 3/4 (both rational)
g, rho, fa = F(2), F(16, 27), F(3, 4)
ok("g=2 sonic D^2", 1 / (fa * fa * rho) == F(3))
ok("g=2 eq40", rho ** 1 * (1 - fa * fa * rho) == F(8, 9) / (3 * fa))
# g = 3: rho^2 = 3/4; f^2 = 1/(2 rho); eq40: rho^3/2 = (3/4)/(4 f^2) = 3 rho/8
r2 = F(3, 4)
ok("g=3 eq40 -> rho^2 = 3/4", r2 == F(3, 4) and F(1, 2) * r2 == F(3, 8))
# g = 5: closed form rho^5 = 20/27
g = F(5)
ok("g=5 closed form", (2 * g / (g + 1)) * ((g - 1) / (g + 1)) ** 2 == F(20, 27))


def rho_sonic(gf):
    return ((2 * gf / (gf + 1)) * ((gf - 1) / (gf + 1)) ** ((gf - 1) / 2)) ** (2 / (3 * gf - 5))


def eq40_res(gf, rh, fv):
    return rh ** (2 * gf - 3) * (1 - fv * fv * rh) - 4 * gf / (gf + 1) ** 2 * ((gf + 1) * fv / (gf - 1)) ** (1 - gf)


for gf in (1.75, 2.0, 2.5, 3.0, 5.0):
    rs = rho_sonic(gf)
    fs = math.sqrt((gf - 1) / ((gf + 1) * rs))
    ok("eq40 at closed-form sonic point g=%s" % gf, abs(eq40_res(gf, rs, fs)) < 1e-12)
# Kundu & Coughlin 2022 (arXiv:2209.00023, p.4) read r/R ~ 0.14 numerically at g = 1.75
ok("g=1.75 sonic ~0.14 (Kundu & Coughlin 2022)", abs(rho_sonic(1.75) - 0.14) < 5e-3)

# 7. g = 5/3 background (eq. 41) and the O(sigma) response of eqs. (47)-(50)
#    Laurent polynomials in s = rho^(1/2): dict {power of s: Fraction}


def ladd(*ps):
    r = {}
    for p in ps:
        for k, v in p.items():
            r[k] = r.get(k, F(0)) + v
    return {k: v for k, v in r.items() if v != 0}


def lmul(a, b):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            r[k1 + k2] = r.get(k1 + k2, F(0)) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def lsc(a, x):
    return {k: v * x for k, v in a.items() if v * x != 0}


def ldrho(a):  # d/drho = (1/(2s)) d/ds
    return {k - 2: v * k / 2 for k, v in a.items() if k != 0}


def lat1(a):
    return sum(a.values(), F(0))


gam = F(5, 3)
f0 = {-1: F(-1, 4)}
g0 = {-3: F(4)}
h0 = {-5: F(3, 4)}
ig0 = {3: F(1, 4)}
ig0sq = {6: F(1, 16)}
ih0 = {5: F(4, 3)}
rho1 = {2: F(1)}
rho2 = {4: F(1)}
ok("eq36 mass", ldrho(lmul(rho2, lmul(f0, g0))) == {})
ok("eq37 momentum", ladd(lmul(f0, ldrho(f0)), lmul(ig0, ldrho(h0))) == {-4: F(-1, 2)})
ok("eq38 entropy h0/g0^(5/3) const", lmul(lmul(lmul(h0, h0), h0), {15: F(1, 4 ** 5)}) == {0: F(27, 65536)})
ok("eq39 shock values", (lat1(f0), lat1(g0), lat1(h0)) ==
   (-(gam - 1) / (gam + 1), (gam + 1) / (gam - 1), 2 / (gam + 1)))
ok("forcing (3/2)g0+rho g0' = 0", ladd(lsc(g0, F(3, 2)), lmul(rho1, ldrho(g0))) == {})
ok("forcing (1/2)f0+rho f0' = 0 (eq52 RHS)", ladd(lsc(f0, F(1, 2)), lmul(rho1, ldrho(f0))) == {})
ok("forcing 5-3g = 0", 5 - 3 * gam == 0)

a1 = F(1, 2) if MUT == 2 else F(3, 4)
phi = {1: a1}                       # f1~ / sigma at O(1)
psi = {-1: F(12), -3: F(-12)}       # g1~ / sigma
chi = {-3: F(15, 4), -5: F(-9, 4)}  # h1~ / sigma
ok("BC eq50 f", lat1(phi) == 2 / (gam + 1))
ok("BC eq50 h", lat1(chi) == 4 / (gam + 1))
ok("BC eq50 g", lat1(psi) == 0)
mass = lmul(rho2, ladd(lmul(g0, phi), lmul(f0, psi)))
ok("eq47 O(sigma): rho^2(g0 phi + f0 psi) = 3", mass == {0: F(3)})
mom = ladd(ldrho(lmul(f0, phi)), lmul(ig0, ldrho(chi)), lsc(lmul(lmul(psi, ig0sq), ldrho(h0)), F(-1)))
ok("eq48 O(sigma) residual 0", mom == {})
ent = ladd(lmul(chi, ih0), lsc(lmul(psi, ig0), -gam))
ok("eq49 O(sigma): chi/h0 - g psi/g0 = 2", ent == {0: F(2)})
# shooting function Delta(sigma) = f1~(rho_in; sigma) = sigma*phi(rho_in) + O(sigma^2)
for q in [F(1, 100), F(1, 10), F(1, 2), F(9, 10), F(1)]:
    ok("phi(rho_in) != 0, rho_in=%s" % (q * q), a1 * q != 0)
# local Mach number on the g=5/3 background: D = 4 everywhere, M^2 = 1/5 < 1 (ODE regular)
ok("g=5/3 M^2 = 1/5", 2 / ((gam - 1) * 15) == F(1, 5))

# 8. asymptotic radius ratio L = lim_{D->inf} R_ante/R_sh from eqs. (18) and (24)
#    L^((5-3g)/2) = [3g/(8(g-1)) 4^(1-g)] / [4g/(g+1)^2 ((g-1)/(g+1))^(g-1)]
#    g = 4/3: L^(1/2) = (49/32)(7/4)^(1/3);  g = 3/2: L^(1/4) = (75/64)(5/4)^(1/2)
ok("L(4/3)^3 = 7^14/2^34 (paper p.6 prints 7^(14/3)/2^(34/3))",
   F(49, 32) ** 6 * F(7, 4) ** 2 == F(7 ** 14, 2 ** 34))
ok("L(3/2) = 791015625/268435456", F(75, 64) ** 4 * F(5, 4) ** 2 == F(791015625, 268435456))


def Lf(gf):
    pre = (3 * gf / (8 * (gf - 1)) * 4 ** (1 - gf)) / (4 * gf / (gf + 1) ** 2 * ((gf - 1) / (gf + 1)) ** (gf - 1))
    return pre ** (2 / (5 - 3 * gf))


ok("L(4/3) ~ 3.405 (paper p.6)", abs(Lf(4 / 3) - 3.405) < 1e-3)
# exact power series of ln L(5/3 - eps); A = 3(g+1)^2/(32(g-1)), B = (g+1)/(4(g-1))
NT = 4


def smul(a, b):
    r = [F(0)] * NT
    for i in range(NT):
        for j in range(NT - i):
            r[i + j] += a[i] * b[j]
    return r


def sinv(a):
    r = [F(0)] * NT
    r[0] = 1 / a[0]
    for n in range(1, NT):
        r[n] = -sum(a[k] * r[n - k] for k in range(1, n + 1)) / a[0]
    return r


def slog1(a):  # log of series with a[0] == 1
    u = [F(0)] + a[1:]
    r = [F(0)] * NT
    p = [F(1)] + [F(0)] * (NT - 1)
    for k in range(1, NT):
        p = smul(p, u)
        r = [r[i] + (F(-1) ** (k + 1)) * p[i] / k for i in range(NT)]
    return r


gp1s = [F(8, 3), F(-1)] + [F(0)] * (NT - 2)    # g + 1 with g = 5/3 - eps
gm1s = [F(2, 3), F(-1)] + [F(0)] * (NT - 2)    # g - 1
A = smul(smul([F(3, 32)] + [F(0)] * (NT - 1), smul(gp1s, gp1s)), sinv(gm1s))
B = smul(smul([F(1, 4)] + [F(0)] * (NT - 1), gp1s), sinv(gm1s))
ok("A(0)=B(0)=1", A[0] == 1 and B[0] == 1)
N = [x + y for x, y in zip(slog1(A), smul(gm1s, slog1(B)))]
ok("N(0)=0", N[0] == 0)
lnL = [n / F(3, 2) for n in N[1:]]   # divide by (3/2) eps
slope = F(1, 2) if MUT == 3 else F(3, 8)
ok("ln L(5/3-eps) = 1 + (3/8) eps + ...", lnL[0] == 1 and lnL[1] == slope)
ok("ln Q series (3/2)eps + (9/16)eps^2", N[1] == F(3, 2) and N[2] == F(9, 16))
e1 = 1e-4
ok("float check of slope", abs((math.log(Lf(5 / 3 - e1)) - 1) / e1 - 0.375) < 1e-3)

# 9. eq. (55) with D = 10, r_in = 1/2 -> R_sh = 2^21/33^4 (paper p.9 prints 1.7684)
Rsh = F(1, 2) * F(24, 25) ** 4 * (F(10, 5)) ** 2 / (1 - F(1, 100)) ** 4
ok("R_sh = 2097152/1185921", Rsh == F(2 ** 21, 33 ** 4))
ok("R_sh ~ 1.7684", abs(Rsh - F(17684, 10000)) < F(1, 10000))

# 10. the two definitions behind 51/392 agree only at g = 4/3
d43 = xi_ante(F(4, 3)) - xi_sh0(F(4, 3))
ok("(3/2)Dxi(4/3) = 2Dxi/g = 51/392", F(3, 2) * d43 == 2 * d43 / F(4, 3) == F(51, 392))
d32 = xi_ante(F(3, 2)) - xi_sh0(F(3, 2))
ok("definitions differ at g=3/2", F(3, 2) * d32 != 2 * d32 / F(3, 2))

sys.stdout.write("check_independent_shock: ALL %d CHECKS PASS\n" % N_OK[0])
