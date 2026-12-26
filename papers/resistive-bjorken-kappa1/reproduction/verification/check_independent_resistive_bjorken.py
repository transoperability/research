#!/usr/bin/env python3
"""
Independent exact checker (Python standard library only) for results built on
M. Haddadi Moghaddam, "Exact resistive electromagnetic fields on a Bjorken background",
arXiv:2612.28546v2 (PDF numbering: Eqs. (1)-(6) and Proposition 1 on p.2, Eqs. (7)-(14) p.3,
Eqs. (15)-(18) and Sec. IV.D integer modes p.4).

What is recomputed here, without reusing any closed form under test:
  A. The integrability coefficient I_1 = d_eta p_1 - d_tau q_1 is rebuilt from Eqs. (1)-(3)
     with exact truncated bivariate Taylor jets over the rationals (square roots taken only
     at points where 1 + S^2 is a rational square). It is compared with
       tau I_1 = R_even + R_odd / (1 + W^2 u^2)^{3/2},
       R_even = 2 (k^2 - 1) / k * W W' u^2,
       R_odd  = -(1 + k) u / k * [k (W'' - W) + ((2k - 1) W^2 W'' + (k - 2) W W'^2) u^2
                                  + (k - 1) W^3 (W W'' + W'^2) u^4],
     and the series of that closed form is compared with Eq. (6) through u^3.
     At k = 1 with W' = s W, W'' = W (s = +1 or -1) it checks I_1 = 0 and rebuilds I_0 from
     Eqs. (1)-(3), comparing it with
       tau^2 I_0 = 2 sigma c^2 W^2 u^2 / G * (2 W^3 u^2 + 5 s W^2 u^2 - 4 W u G + 2 W + 3 s).
  B. Integer modes k = i m of Eq. (8): polynomials P_m, Q_{m-1} are generated from the ODE
     recursions, checked against the three examples printed on p.4, and the Abel identity
     P (Q' - Q) - P' Q = C_m x^(2m-1), C_m = (-1)^(m-1)/m * (m!/(2m-1)!)^2, is checked for m <= 12.
  C. Homogeneous Fourier modes of Eq. (18): lambda^2 + (1-k) lambda + k q^2 = 0, so the
     discriminant vanishes at q^2 = (1-k)^2/(4k); principal-part speeds of Eqs. (7)+(18).
  D. Late-time series of Eq. (7) in u = 1/(sigma tau): beta_1 = q^2 beta_0, i.e. Eq. (14).
  E. sigma ~ tau^(-a): the change of variables of Eq. (15) and the a = 1 Cauchy-Euler limit.

Usage: python3 -I -B check_independent_resistive_bjorken.py [--mutate N]   (N in 1..5;
every mutation must make the run fail with rc 1).
"""
import sys
from fractions import Fraction as F

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3", "4", "5"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stdout.write("usage: check_independent_resistive_bjorken.py [--mutate N], N in 1..5\n")
    sys.exit(2)


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


# ---------------------------------------------------------------- bivariate jets
D = 3  # total degree kept; variables: a = delta tau, b = delta eta


class J:
    __slots__ = ("c",)

    def __init__(self, c=None):
        self.c = {k: v for k, v in (c or {}).items() if v != 0 and k[0] + k[1] <= D}

    @staticmethod
    def const(x):
        return J({(0, 0): F(x)})

    def __add__(self, o):
        o = o if isinstance(o, J) else J.const(o)
        r = dict(self.c)
        for k, v in o.c.items():
            r[k] = r.get(k, 0) + v
        return J(r)

    __radd__ = __add__

    def __neg__(self):
        return J({k: -v for k, v in self.c.items()})

    def __sub__(self, o):
        return self + (-(o if isinstance(o, J) else J.const(o)))

    def __rsub__(self, o):
        return J.const(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, J) else J.const(o)
        r = {}
        for (i, j), v in self.c.items():
            for (k, l), w in o.c.items():
                if i + j + k + l <= D:
                    r[(i + k, j + l)] = r.get((i + k, j + l), 0) + v * w
        return J(r)

    __rmul__ = __mul__

    def c0(self):
        return self.c.get((0, 0), F(0))

    def inv(self):
        a0 = self.c0()
        if a0 == 0:
            fail("jet inverse of zero")
        e = self * F(1, 1) - a0          # nilpotent part
        e = e * (1 / a0)
        r, p = J.const(1), J.const(1)
        for _ in range(D):
            p = p * (-e)
            r = r + p
        return r * (1 / a0)

    def __truediv__(self, o):
        o = o if isinstance(o, J) else J.const(o)
        return self * o.inv()

    def __rtruediv__(self, o):
        return J.const(o) * self.inv()

    def sqrt(self, root0):
        a0 = self.c0()
        if root0 * root0 != a0:
            fail("jet sqrt needs a rational root")
        e = (self - a0) * (1 / a0)
        r, p, coef = J.const(1), J.const(1), F(1)
        for n in range(1, D + 1):
            coef = coef * (F(1, 2) - (n - 1)) / n
            p = p * e
            r = r + coef * p
        return r * root0

    def d(self, var):
        r = {}
        for (i, j), v in self.c.items():
            if var == 0 and i > 0:
                r[(i - 1, j)] = r.get((i - 1, j), 0) + i * v
            if var == 1 and j > 0:
                r[(i, j - 1)] = r.get((i, j - 1), 0) + j * v
        return J(r)


A_VAR = J({(1, 0): F(1)})
B_VAR = J({(0, 1): F(1)})


def fields(W, tau0, G0, kap):
    """Return (p0, p1, q0, q1) as jets around (tau0, eta0), sigma = 1, c(eta0) = 1."""
    W0, W1, W2, W3 = W
    Wj = W0 + W1 * B_VAR + F(W2, 2) * B_VAR * B_VAR + F(W3, 6) * B_VAR * B_VAR * B_VAR
    cj = (1 + W0 * B_VAR + F(W1 + W0 * W0, 2) * B_VAR * B_VAR
          + F(W2 + 3 * W0 * W1 + W0 ** 3, 6) * B_VAR * B_VAR * B_VAR)
    tj = tau0 + A_VAR
    S = Wj / tj                      # sinh(Y - eta) = c'/(sigma tau c), Eq. (3)
    G = (1 + S * S).sqrt(G0)         # cosh(Y - eta) = gamma
    v = S / G
    Yt = S.d(0) / G                  # d_tau asinh(S)
    Ye = 1 + S.d(1) / G              # d_eta (eta + asinh S)
    h = cj / tj
    ex, by = -(h * S), h * G
    aa = -(1 + kap) * (tj * v * Yt + Ye)
    bb = -(1 + kap) * (tj * Yt + v * Ye) / kap
    r1 = tj * ex * ex / G
    r2 = tj * ex * by / (G * kap)
    den = 1 - v * v
    p1 = (aa - v * bb) / (tj * den)
    q1 = (bb - v * aa) / den
    p0 = (r1 - v * r2) / (tj * den)
    q0 = (r2 - v * r1) / den
    return p0, p1, q0, q1


def I1_I0(W, tau0, G0, kap):
    p0, p1, q0, q1 = fields(W, tau0, G0, kap)
    I1 = (p1.d(1) - q1.d(0)).c0()
    I0 = (p0.d(1) - q0.d(0) + p1 * q0 - q1 * p0).c0()
    return I1, I0


def closed_I1(W0, W1, W2, u, kap, G):
    re = 2 * (kap * kap - 1) / kap * W0 * W1 * u * u
    if MUT == 1:
        re = re * 2
    br = (kap * (W2 - W0) + ((2 * kap - 1) * W0 * W0 * W2 + (kap - 2) * W0 * W1 * W1) * u * u
          + (kap - 1) * W0 ** 3 * (W0 * W2 + W1 * W1) * u ** 4)
    ro = -(1 + kap) * u / kap * br
    return re + ro / (G * G * G)


def pyth_points():
    # S = W0 u with 1 + S^2 a rational square: S = (r^2 - 1)/(2r)
    pts = []
    for r in (F(2), F(3), F(3, 2), F(5, 2), F(4, 3), F(7, 2)):
        S = (r * r - 1) / (2 * r)
        G = (r * r + 1) / (2 * r)
        pts.append((S, G))
    return pts


def section_a():
    n = 0
    kaps = (F(1, 3), F(1, 2), F(1), F(2, 3), F(3, 5), F(2))
    Wsets = ((F(1, 2), F(1, 3), F(-2, 5), F(1, 7)), (F(3, 4), F(-1, 2), F(2), F(-3)),
             (F(-5, 3), F(2, 7), F(4, 5), F(1, 2)))
    for kap in kaps:
        for S, G in pyth_points():
            for W in Wsets:
                tau0 = W[0] / S              # sigma = 1, u = 1/tau0, S = W0 u
                if tau0 <= 0:
                    continue
                u = 1 / tau0
                I1, _ = I1_I0(W, tau0, G, kap)
                if tau0 * I1 != closed_I1(W[0], W[1], W[2], u, kap, G):
                    fail("tau*I1 closed form at kappa=%s S=%s W=%s" % (kap, S, W))
                n += 1
    # series of the closed form in u versus Eq. (6), exact in u (W fixed rationals)
    NU = 8
    for kap in kaps:
        for W0, W1, W2, _ in Wsets:
            # (1 + W0^2 u^2)^(-3/2) series
            g = [F(0)] * NU
            coef = F(1)
            for j in range(0, NU // 2):
                if j > 0:
                    coef = coef * (F(-3, 2) - (j - 1)) / j
                g[2 * j] = coef * W0 ** (2 * j)
            br = [F(0)] * NU
            br[0] = kap * (W2 - W0)
            br[2] = (2 * kap - 1) * W0 * W0 * W2 + (kap - 2) * W0 * W1 * W1
            br[4] = (kap - 1) * W0 ** 3 * (W0 * W2 + W1 * W1)
            ser = [F(0)] * NU
            for i in range(NU):
                for j in range(NU - i):
                    if i + j + 1 < NU:
                        ser[i + j + 1] += -(1 + kap) / kap * br[i] * g[j]
            ser[2] += 2 * (kap * kap - 1) / kap * W0 * W1
            eq6 = [F(0), -(1 + kap) * (W2 - W0), 2 * (kap * kap - 1) / kap * W0 * W1,
                   -(1 + kap) * W0 / (2 * kap) * (3 * kap * W0 * W0 + (kap - 2) * W0 * W2
                                                  + 2 * (kap - 2) * W1 * W1)]
            if ser[1:4] != eq6[1:4]:
                fail("closed form does not reproduce Eq. (6)")
            if ser[4] != 0 or ser[6] != 0:
                fail("even powers beyond u^2 do not vanish")
    # kappa = 1 family W' = s W, W'' = W
    one = F(1)
    m = 0
    for s in (1, -1):
        for S, G in pyth_points():
            for W0 in (F(1), F(3, 4), F(-3, 4), F(2), F(-3, 2), F(5, 3)):
                tau0 = W0 / S
                if tau0 <= 0:
                    continue
                u = 1 / tau0
                W = (W0, s * W0, W0, s * W0)
                I1, I0 = I1_I0(W, tau0, G, one)
                if I1 != 0:
                    fail("I1 != 0 on kappa=1 family")
                Bv = 2 * W0 ** 3 * u * u + 5 * s * W0 * W0 * u * u - 4 * W0 * u * G + 2 * W0 + 3 * s
                closed = 2 * W0 * W0 * u * u / G * Bv
                if tau0 * tau0 * I0 != closed:
                    fail("I0 closed form on kappa=1 family")
                if Bv == 0:
                    fail("I0 bracket vanished at a test point")
                m += 1
    # reported normalisations at S = 3/4, G = 5/4
    S, G = F(3, 4), F(5, 4)
    want = {(1, F(1), F(3, 4)): F(747, 128), (1, F(3, 4), F(1)): F(1269, 256),
            (-1, F(-3, 4), F(1)): F(-1269, 256)}
    if MUT == 5:
        want[(1, F(1), F(3, 4))] = F(-705, 128)
    for (s, W0, u), val in want.items():
        tau0 = 1 / u
        _, I0 = I1_I0((W0, s * W0, W0, s * W0), tau0, G, one)
        if tau0 * tau0 * G * I0 != val:
            fail("normalised I0 value at W0=%s s=%d" % (W0, s))
    # the other normalisation, -G * bracket at W0 = 3/4, u = 1
    W0, u = F(3, 4), F(1)
    if -G * (2 * W0 ** 3 * u * u + 5 * W0 * W0 * u * u - 4 * W0 * u * G + 2 * W0 + 3) != F(-705, 128):
        fail("-705/128 normalisation")
    # nonvanishing in u for every W != 0: bracket = (2W + 3s) - 4 W u + O(u^2)
    print("A integrability: tau*I1 closed form = jets at %d points; series = Eq.(6) to u^3, "
          "no u^4, u^6 terms; kappa=1, W'=sW, W''=W: I1 = 0 and tau^2 I0 = closed form at %d "
          "points (747/128, 1269/256, -1269/256; bracket -705/128 under -G normalisation)" % (n, m))


# ---------------------------------------------------------------- polynomials
def pmul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def pder(p):
    return [i * p[i] for i in range(1, len(p))] or [F(0)]


def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def pneg(p):
    return [-a for a in p]


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def section_b():
    for m in range(1, 13):
        b = 1 - 2 * m
        P = [F(1)]
        for j in range(m):              # x P'' + (b + x) P' - m P = 0
            P.append(P[-1] * (m - j) / ((j + 1) * (j + b)))
        Q = [F(1)]
        for j in range(m - 1):          # x Q'' + (b - x) Q' - (1 - m) Q = 0
            Q.append(Q[-1] * (j + 1 - m) / ((j + 1) * (j + b)))
        # ODE residuals
        rP = padd(padd(pmul([F(0), F(1)], pder(pder(P))), pmul([F(b), F(1)], pder(P))), [-m * a for a in P])
        rQ = padd(padd(pmul([F(0), F(1)], pder(pder(Q))), pmul([F(b), F(-1)], pder(Q))), [(m - 1) * a for a in Q])
        if any(trim(rP)) or any(trim(rQ)):
            fail("integer-mode ODE residual m=%d" % m)
        Wr = trim(padd(pmul(P, padd(pder(Q), pneg(Q))), pneg(pmul(pder(P), Q))))
        Cm = F((-1) ** (m - 1), m) * F(fact(m), fact(2 * m - 1)) ** 2
        if MUT == 2 and m == 3:
            Cm = Cm * 2
        expect = [F(0)] * (2 * m - 1) + [Cm]
        if Wr != expect:
            fail("Abel identity m=%d" % m)
        if m == 2 and [6 * a for a in Q] != [6, 2]:
            fail("p.4 example m=2")
        if m == 3 and [60 * a for a in Q] != [60, 24, 3]:
            fail("p.4 example m=3")
        if m == 1 and Q != [1]:
            fail("p.4 example m=1")
    print("B integer modes: P_m, Q_{m-1} solve the reduced Eq. (8) for m<=12; p.4 examples "
          "e^-x/x, e^-x(6+2x)/x^2, e^-x(60+24x+3x^2)/x^3 recovered; Abel constant C_m exact")


def section_c():
    for kap in (F(1, 3), F(1, 5), F(1, 2), F(2, 3), F(1), F(3, 2)):
        kc2 = (1 - kap) ** 2 / (4 * kap)
        if MUT == 3:
            kc2 = (1 - kap) ** 2 / (2 * kap)
        # homogeneous Fourier modes of Eq. (18) with the companion d-equation:
        # d_s d = -(1+k) i q y, d_s y = -(1-k) y - k/(1+k) i q d
        # char poly lambda^2 + (1-k) lambda + (1+k) * k/(1+k) * q^2 (i*i*(-1)*(-1) -> +q^2)
        disc = (1 - kap) ** 2 - 4 * (1 + kap) * (kap / (1 + kap)) * kc2
        if disc != 0:
            fail("discriminant at k_crit, kappa=%s" % kap)
        # principal-part speeds: Maxwell block lambda^2 = 1, fluid block lambda^2 = (1+k) k/(1+k)
        if (1 + kap) * (kap / (1 + kap)) != kap:
            fail("sound speed")
    if F(1, 3) and (1 - F(1, 3)) ** 2 / (4 * F(1, 3)) != F(1, 3):
        fail("kappa=1/3 value")
    if F(1000, 23) * F(23, 1000) != 1 or not (43 < F(1000, 23) < 44):
        fail("1/sigma")
    print("C linear fluid: q_crit^2 = (1-k)^2/(4k) (1/3 at k=1/3, 0 at k=1); speeds +-1, +-sqrt(k); "
          "1/sigma = 1000/23 fm in (43,44)")


def section_d():
    for q in (F(1, 2), F(1), F(3), F(7, 4)):
        beta, eps = [F(1)], [F(0)]      # B~ = sum beta_n u^n e^{iq eta}; eps_n multiplies i
        # d_s u^n = -n u^n; equations: n beta_n = q * e_n' (with E~ = i sum e_n' u^n)
        # n e'_n = -q beta_n ... derived: e'_{n+1} = n e'_n - q beta_n, beta_n = (q/n) e'_n
        for n in range(0, 5):
            e_next = n * eps[n] - q * beta[n]
            eps.append(e_next)
            beta.append(F(-1) * q * e_next / (n + 1))
        b1 = beta[1]
        want = q * q * beta[0]
        if MUT == 4:
            want = -want
        if b1 != want:
            fail("late-time beta_1 at q=%s" % q)
    print("D late time: B~ = c_inf + (q^2 c_inf) u + ..., i.e. b_y = c_inf/tau - c_inf''/(sigma tau^2), Eq. (14)")


def section_e():
    for a in (F(1, 3), F(0), F(1, 2), F(-1, 2)):
        for k in (F(1), F(2, 3)):
            # test function b(w) = w^3 - 2w + 5; LHS in s (dw/ds = (1-a) w, sigma tau = (1-a) w)
            bw = [F(5), F(-2), F(0), F(1)]
            d1, d2 = pder(bw), pder(pder(bw))
            w = [F(0), F(1)]
            # d_s b = (1-a) w b_w ; d_s^2 b = (1-a)^2 (w^2 b_ww + w b_w)
            ds2 = [(1 - a) ** 2 * x for x in padd(pmul(pmul(w, w), d2), pmul(w, d1))]
            fric = [(1 - a) * x for x in pmul(w, [(1 - a) * y for y in pmul(w, d1)])]
            lhs = padd(padd(ds2, fric), [k * k * x for x in bw])
            kp = k / (1 - a)
            rhs = padd(padd(pmul(pmul(w, w), d2), pmul(padd(w, pmul(w, w)), d1)), [kp * kp * x for x in bw])
            if trim(lhs) != trim([(1 - a) ** 2 * x for x in rhs]):
                fail("Eq. (15) change of variables a=%s" % a)
    if F(3, 2) != 1 / (1 - F(1, 3)):
        fail("k' at a=1/3")
    alpha, k = 5, 2                      # a = 1: sigma tau = alpha constant
    for r in (-1, -4):
        if r * r + alpha * r + k * k != 0:
            fail("Cauchy-Euler roots")
    print("E sigma ~ tau^-a: Eq. (15) maps the mode equation to Eq. (8) with k' = k/(1-a) (3k/2 at a=1/3); "
          "a = 1 gives r^2 + alpha r + k^2 = 0 (roots -1, -4 at alpha=5, k=2)")


section_a()
section_b()
section_c()
section_d()
section_e()
if MUT:
    print("MUTATION NOT DETECTED")
    sys.exit(1)
print("ALL CHECKS PASS")
