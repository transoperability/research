"""Independent exact check of algebraic facts about the draining-vortex solutions of
B. Nazari, arXiv:2612.29918v1 (PDF equation numbers).

Written from the paper, not from any other verifier. Exact arithmetic only
(fractions.Fraction, integer polynomials). Uses fractions, itertools, sys only.

Checks
 C1  Eq. (10) first relation, with x = rho/(1-rho), equals xi^3 (A x^2 + B x + C)
     as a polynomial identity in (x, xi) for the quintic step of Eq. (7).
 C2  B^2 - 4AC = 4 xi^2 Q_D(xi), Q_D = 513xi^4 - 2160xi^3 + 3420xi^2 - 2400xi + 625.
 C3  Eq. (10) first relation is the dry-edge condition G(r1) = gH = G(r_h), with
     Gamma^2 from Eq. (10) second relation (G'(r_h) = 0, Eq. (4)); equivalently the
     radial speed sqrt(2gH - Gamma^2/r1^2) at the dry edge (p. 4) vanishes.
 C4  From Eq. (4) and Eq. (5): r_h^2 G''(r_h) / h_* = -K/3 with
     K = R1^2 - 5 R1 - 3 R2 + 4, R1 = r q'/q, R2 = r^2 q''/q, so
     kappa^2 = c_h^2 K / (4 r_h^2). Checked from first principles (exact Laurent
     polynomials, r = t^3, q = w(t)^3) on six discharge profiles; the general
     identity is the one-line derivation G'' = (3/2)F'' + 3Gamma^2/r^4, F = h_*.
 C5  Sign table of A, B, C, Q_D on (0,1) (Sturm counts): on the admissibility
     boundary the horizon position satisfies xi_A < xi_h <= xi_D, where
     xi_A = (25 - sqrt 65)/28 and xi_D is the unique root of Q_D in (0,1);
     two boundary values of rho exist exactly for xi_h in (xi_C, xi_D),
     xi_C = (45 - sqrt 105)/48.
 C6  Point values at rho = 4/5: xi_h = 2/5 gives R1 = 1485/62, R2 = 5445/31,
     K = -265289/3844 (a local minimum of G); xi_h = 1/2 gives K = 13081/64.
 C7  Jump of Eq. (11): with R = h+/h-, Fr_-^2 = R(R+1)/2, radial momentum is
     conserved and 4R(H - H2)/h- = (R-1)^3 (classical Belanger loss; the swirl
     term Gamma^2/(2 r_j^2) is the same on both sides).

Usage: python3 -I -B check_independent_draining_vortex.py [--mutate N]   (N = 1..5)
"""
import itertools
import sys
from fractions import Fraction as Fr

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
    if sys.argv[2] not in ("1", "2", "3", "4", "5"):
        sys.stdout.write("invalid mutation id (expected 1..5)\n")
        sys.exit(2)
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stdout.write("usage: [--mutate N]\n")
    sys.exit(2)


# ---------- polynomials in two variables (x, xi): dict {(i, j): Fraction} ----------
def padd(p, q, s=1):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, Fr(0)) + s * v
    return {k: v for k, v in out.items() if v != 0}


def pmul(p, q):
    out = {}
    for (k1, v1), (k2, v2) in itertools.product(p.items(), q.items()):
        k = (k1[0] + k2[0], k1[1] + k2[1])
        out[k] = out.get(k, Fr(0)) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def const(c):
    return {(0, 0): Fr(c)} if c != 0 else {}


X = {(1, 0): Fr(1)}
XI = {(0, 1): Fr(1)}


def uni(coeffs):  # polynomial in xi from coefficient list c0 + c1 xi + ...
    return {(0, j): Fr(c) for j, c in enumerate(coeffs) if c != 0}


P = uni([0, 0, 0, 10, -15, 6])           # Eq. (7): xi^3 (10 - 15 xi + 6 xi^2)
Pp = uni([0, 0, 30, -60, 30])            # P' = 30 xi^2 (1 - xi)^2
Ppp = uni([0, 60, -180, 120])            # P'' = 60 xi (xi - 1)(2 xi - 1)


def deriv_xi(p):
    return {(i, j - 1): v * j for (i, j), v in p.items() if j > 0}


ok_all = True
lines = []


def report(tag, ok, detail):
    global ok_all
    ok_all = ok_all and ok
    lines.append(tag + ": " + ("PASS" if ok else "FAIL") + " ; " + detail)


# P' and P'' are the derivatives of P
report("C0_STEP_DERIVATIVES", deriv_xi(P) == Pp and deriv_xi(Pp) == Ppp, "P'=30xi^2(1-xi)^2;P''=60xi(xi-1)(2xi-1)")

# ---------- C1 ----------
a14 = 15 if MUT == 1 else 14
A = uni([30, -75, 3 * a14])                 # 3(14xi^2 - 25xi + 10)
B = uni([0, 70, -150, 78])                  # 2xi(39xi^2 - 75xi + 35)
C = uni([0, 0, 20, -45, 24])                # xi^2(24xi^2 - 45xi + 20)
two_x_xi = padd(pmul(const(2), X), XI)
x_xi = padd(X, XI)
lhs = padd(pmul(pmul(XI, two_x_xi), padd(pmul(x_xi, Pp), P, -1)), pmul(pmul(const(3), pmul(X, X)), P), -1)
xi3 = uni([0, 0, 0, 1])
rhs = pmul(xi3, padd(padd(pmul(A, pmul(X, X)), pmul(B, X)), C))
report("C1_EQ10_QUADRATIC_IN_X_IDENTITY", lhs == rhs, "xi(2x+xi)[(x+xi)P'-P]-3x^2P == xi^3(Ax^2+Bx+C) as polynomials")

# ---------- C2 ----------
q625 = 626 if MUT == 2 else 625
QD = uni([q625, -2400, 3420, -2160, 513])
disc = padd(pmul(B, B), pmul(const(4), pmul(A, C)), -1)
report("C2_DISCRIMINANT_FACTOR", disc == pmul(pmul(const(4), uni([0, 0, 1])), QD), "B^2-4AC == 4xi^2 Q_D")

# ---------- C3: dry-edge equivalence ----------
# Variables of a 4-variable polynomial: (Rm1 = R1 - 1, rh, r1, hs = h_*(r_h)).
def p4(terms):
    return {k: Fr(v) for k, v in terms.items() if v != 0}


def m4(p, q):
    out = {}
    for (k1, v1), (k2, v2) in itertools.product(p.items(), q.items()):
        k = tuple(a + b for a, b in zip(k1, k2))
        out[k] = out.get(k, Fr(0)) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def a4(p, q, s=1):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, Fr(0)) + s * v
    return {k: v for k, v in out.items() if v != 0}


Rm1 = p4({(1, 0, 0, 0): 1})
RH = p4({(0, 1, 0, 0): 1})
R1v = p4({(0, 0, 1, 0): 1})
HS = p4({(0, 0, 0, 1): 1})
G2 = m4(m4(RH, RH), m4(HS, Rm1))         # Gamma^2 = r_h^2 h_* (R1 - 1)  [G'(r_h) = 0, Eq. (4)]
# 2 r1^2 rh^2 (G(r1) - G(rh)), with G(r1) = Gamma^2/(2 r1^2), G(rh) = (3/2) hs + Gamma^2/(2 rh^2)
lhs3 = a4(a4(m4(G2, m4(RH, RH)), m4(G2, m4(R1v, R1v)), -1), m4(p4({(0, 0, 0, 0): 3}), m4(HS, m4(m4(R1v, R1v), m4(RH, RH)))), -1)
k3 = 2 if MUT == 5 else 3
rhs3 = m4(m4(HS, m4(RH, RH)), a4(m4(Rm1, a4(m4(RH, RH), m4(R1v, R1v), -1)), m4(p4({(0, 0, 0, 0): k3}), m4(R1v, R1v)), -1))
ok3 = lhs3 == rhs3
# scaling: r1 = (1-rho) x, rh = (1-rho)(x+xi): rh^2 - r1^2 = (1-rho)^2 xi (2x + xi)
ok3 = ok3 and padd(pmul(x_xi, x_xi), pmul(X, X), -1) == pmul(XI, two_x_xi)
# (R1 - 1) P = (x+xi) P' - P, so Rm1 (rh^2 - r1^2) = 3 r1^2  <=>  first relation of Eq. (10)
report("C3_EQ10_IS_DRY_EDGE_CONDITION", ok3,
       "2r1^2rh^2[G(r1)-G(rh)] = hs rh^2[(R1-1)(rh^2-r1^2)-3r1^2]; zero <=> Eq.(10); radial edge speed^2 = 2(gH-G(r1))")

# ---------- C4: K from first principles on Laurent polynomials in t (r = t^3) ----------
def lmul(p, q):
    out = {}
    for (e1, v1), (e2, v2) in itertools.product(p.items(), q.items()):
        out[e1 + e2] = out.get(e1 + e2, Fr(0)) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def ladd(p, q, s=1):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, Fr(0)) + s * v
    return {k: v for k, v in out.items() if v != 0}


def ldt(p):
    return {e - 1: v * e for e, v in p.items() if e != 0}


def ldr(p):  # d/dr = (1/3) t^-2 d/dt
    return lmul({-2: Fr(1, 3)}, ldt(p))


def lev(p, t):
    return sum((v * t ** e for e, v in p.items()), Fr(0))


kc = 5 if MUT == 3 else 4
ok4 = True
cases = 0
for wco, t_h in (([0, 0, 1], Fr(1, 2)), ([0, 0, 1, 1], Fr(2, 3)), ([1, 0, 0, 1], Fr(3, 2)), ([1, 3, 0, 1], Fr(5, 4)), ([0, 1, 0, 2], Fr(7, 5)), ([0, 0, 0, 1, 1], Fr(1))):
    w = {e: Fr(c) for e, c in enumerate(wco) if c != 0}
    q = lmul(lmul(w, w), w)                   # q = w^3
    hstar = lmul(lmul(w, w), {-2: Fr(1)})     # (q^2/r^2)^(1/3) = w^2 / t^2
    Gh = lmul({0: Fr(3, 2)}, hstar)           # (3/2) h_*  (g = 1)
    # G = Gh + Gam2/(2 r^2) = Gh + Gam2/2 * t^-6; choose Gam2 so G'(r_h) = 0
    dGh = lev(ldr(Gh), t_h)
    dsw = lev(ldr({-6: Fr(1, 2)}), t_h)
    if dsw == 0:
        ok4 = False
        continue
    Gam2 = -dGh / dsw
    if Gam2 <= 0:
        ok4 = False
        continue
    G = ladd(Gh, {-6: Gam2 / 2})
    r_h = t_h ** 3
    G1 = lev(ldr(G), t_h)
    G2v = lev(ldr(ldr(G)), t_h)
    qv = lev(q, t_h)
    R1 = r_h * lev(ldr(q), t_h) / qv
    R2 = r_h ** 2 * lev(ldr(ldr(q)), t_h) / qv
    K = R1 * R1 - 5 * R1 - 3 * R2 + kc
    hs = lev(hstar, t_h)
    ok4 = ok4 and G1 == 0 and r_h ** 2 * G2v / hs == -K / 3
    ok4 = ok4 and Gam2 == r_h ** 2 * hs * (R1 - 1)          # Eq. (10) second relation, general q
    cases += 1
ok4 = ok4 and cases == 6
report("C4_SURFACE_GRAVITY_INVARIANT_K", ok4, "profiles=" + str(cases) + ";r^2G''/h*=-K/3 exact;Gamma^2=r^2h*(R1-1)")

# ---------- C5: Sturm sign table on (0,1) ----------
def u_list(p):  # univariate (xi) coefficient list from 2-var poly in xi only
    n = max((j for (_, j) in p), default=0)
    return [p.get((0, j), Fr(0)) for j in range(n + 1)]


def u_trim(c):
    c = list(c)
    while c and c[-1] == 0:
        c.pop()
    return c


def u_eval(c, t):
    return sum((v * t ** i for i, v in enumerate(c)), Fr(0))


def u_rem(a, b):
    a = u_trim(a)
    b = u_trim(b)
    while len(a) >= len(b) and a:
        f = a[-1] / b[-1]
        s = len(a) - len(b)
        for i, v in enumerate(b):
            a[i + s] -= f * v
        a = u_trim(a)
    return a


def sturm_count(c, lo, hi):
    c = u_trim(c)
    seq = [c, u_trim([i * v for i, v in enumerate(c)][1:])]
    while len(seq[-1]) > 1:
        r = u_rem(seq[-2], seq[-1])
        if not r:
            break
        seq.append([-v for v in r])

    def changes(t):
        vals = [u_eval(s, t) for s in seq]
        vals = [v for v in vals if v != 0]
        return sum(1 for a, b in zip(vals, vals[1:]) if (a > 0) != (b > 0))
    return changes(lo) - changes(hi)


cA, cB, cC, cQ = u_list(A), [Fr(70), Fr(-150), Fr(78)], [Fr(20), Fr(-45), Fr(24)], u_list(QD)
zero, one = Fr(0), Fr(1)
ok5 = True
# one root each in (0,1) for 14xi^2-25xi+10 (A), 39xi^2-75xi+35 (B/2xi), 24xi^2-45xi+20 (C/xi^2), Q_D
for c in (cA, cB, cC, cQ):
    ok5 = ok5 and sturm_count(c, zero, one) == 1
# brackets, each certified by a sign change; closed forms checked by exact squares
br = {"A": (cA, Fr(6049, 10000), Fr(6050, 10000)), "C": (cC, Fr(7240, 10000), Fr(7241, 10000)),
      "D": (cQ, Fr(7463, 10000), Fr(7464, 10000)), "B": (cB, Fr(7968, 10000), Fr(7969, 10000))}
for k, (c, lo, hi) in br.items():
    ok5 = ok5 and u_eval(c, lo) > 0 and u_eval(c, hi) < 0
# xi_A = (25 - sqrt65)/28 in bracket <=> 25 - 28*hi < sqrt65 < 25 - 28*lo (both sides positive)
ok5 = ok5 and (25 - 28 * Fr(6050, 10000)) ** 2 < 65 < (25 - 28 * Fr(6049, 10000)) ** 2
ok5 = ok5 and (45 - 48 * Fr(7241, 10000)) ** 2 < 105 < (45 - 48 * Fr(7240, 10000)) ** 2
# ordering xi_A < xi_C < xi_D < xi_B follows from disjoint brackets; signs at the ends
ok5 = ok5 and u_eval(cA, zero) > 0 and u_eval(cB, zero) > 0 and u_eval(cC, zero) > 0 and u_eval(cQ, zero) > 0
ok5 = ok5 and u_eval(cQ, one) == -2
# hence: (0, xi_A]: A>=0, B>0, C>0 -> no root x>0; (xi_A, xi_C]: A<0, C>=0 -> one; (xi_C, xi_D): A<0, B>0, C<0, D>0 -> two;
# [xi_D, 1): D<=0 -> at most the double root at xi_D. A two-root witness:
xw = Fr(73, 100)
fA, fB, fC = u_eval(cA, xw), xw * u_eval(cB, xw), xw * xw * u_eval(cC, xw)
f = lambda x: fA * x * x + fB * x + fC
ok5 = ok5 and f(Fr(1, 50)) < 0 < f(Fr(1, 40)) and f(Fr(3, 5)) > 0 > f(Fr(13, 20))
report("C5_BOUNDARY_HORIZON_WINDOW", ok5,
       "one root each in (0,1);xi_A=(25-sqrt65)/28 in (0.6049,0.6050);xi_C in (0.7240,0.7241);xi_D in (0.7463,0.7464);xi_B in (0.7968,0.7969);Q_D(1)=-2")

# ---------- C6: point values at rho = 4/5 (x = 4) ----------
def K_at(xi, x):
    Pv = u_eval(u_list(P), xi)
    R1 = (x + xi) * u_eval(u_list(Pp), xi) / Pv
    R2 = (x + xi) ** 2 * u_eval(u_list(Ppp), xi) / Pv
    return R1, R2, R1 * R1 - 5 * R1 - 3 * R2 + kc


r1a, r2a, ka = K_at(Fr(2, 5), Fr(4))
r1b, r2b, kb = K_at(Fr(1, 2), Fr(4))
ok6 = (r1a, r2a, ka) == (Fr(1485, 62), Fr(5445, 31), Fr(-265289, 3844)) and (r1b, r2b, kb) == (Fr(135, 8), Fr(0), Fr(13081, 64))
# the xi_h = 2/5 point is strictly inside the dry-edge side: (R1-1) xi (2x+xi) - 3x^2 > 0, i.e. G(r1) < G(r_h)
ok6 = ok6 and (r1a - 1) * Fr(2, 5) * (8 + Fr(2, 5)) - 48 > 0
report("C6_POINT_VALUES_RHO_4_5", ok6, "xi=2/5:R1=1485/62,R2=5445/31,K=-265289/3844;xi=1/2:K=13081/64")

# ---------- C7: jump of Eq. (11), symbolic in R ----------
kj = 5 if MUT == 4 else 4
ok7 = True
for Rv in (Fr(6, 5), Fr(3, 2), Fr(2), Fr(7, 3), Fr(4), Fr(11, 2), Fr(9)):  # both sides x 2R are cubics in R: 7 points prove them
    F2 = Rv * (Rv + 1) / 2
    # Eq. (11) first relation: (2R + 1)^2 = 1 + 8 Fr^2
    ok7 = ok7 and (2 * Rv + 1) ** 2 == 1 + 8 * F2
    # radial momentum per unit arc (g = h- = 1, u-^2 = F2): h^2/2 + q^2/h, q^2 = F2
    ok7 = ok7 and Fr(1, 2) + F2 == Rv * Rv / 2 + F2 / Rv
    for Gam2 in (Fr(0), Fr(1), Fr(25, 4)):
        sw = Gam2 / 2
        H1 = 1 + F2 / 2 + sw
        H2 = Rv + F2 / (2 * Rv * Rv) + sw
        ok7 = ok7 and kj * Rv * (H1 - H2) == (Rv - 1) ** 3
report("C7_JUMP_HEAD_LOSS", ok7, "Fr^2=R(R+1)/2;momentum conserved;4R(H-H2)/h- = (R-1)^3 (classical), swirl cancels")

for ln in lines:
    sys.stdout.write(ln + "\n")
sys.stdout.write("SUMMARY: " + str(sum(1 for l in lines if ": PASS" in l)) + "/" + str(len(lines)) + (" PASS" if ok_all else " FAIL") + "\n")
sys.exit(0 if ok_all else 1)
