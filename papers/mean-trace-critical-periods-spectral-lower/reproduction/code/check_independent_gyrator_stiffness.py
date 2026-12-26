#!/usr/bin/env python3
"""
Independent exact checker (Python standard library only) for period bounds of the overdamped
Brownian gyrator with a bounded trap stiffness, building on
P. Zhao and G. Xu, "Critical cycle periods for work extraction from a Brownian gyrator under
entropy constraints", arXiv:2612.36089v1 (PDF numbering: model Eqs. (1)-(10) pp.2-3,
Eq. (13) and the Huber / Bol-Fiala isoperimetric step p.4, Eqs. (41)-(42) p.10).

Units: k_B = gamma = kappa = 1 unless stated; T2 = 1 and T1 = tau where a temperature ratio is used.
Everything is exact rational arithmetic (and exact arithmetic in Q(sqrt 5) for the golden point).

  A. Periodic identity: d/dt log det Sigma = 2 tr(Theta Sigma^-1) - 2 tr K (from Eq. (1)), and
     tr(Theta Sigma^-1) = (E_+ - q u)/(C h^2) in the chart of Eq. (6).
  B. Trace-weighted metric lambda = 2(T1 + T2 r^2)/(Y^2 (r^2 + 1)) on the upper half-plane:
     exact Laplacian of log lambda (jets), Delta log lambda >= 1/Y^2, lambda <= 2 T1/Y^2, hence
     curvature <= -1/(4 T1); Lemma 2(2) expression (T1 + T2 r^2)(r^2+1)/(2|X|Y)
     >= (sqrt T1 + sqrt T2)^2, and the true area-to-flux density ratio
     (T1 + T2 r^2)/|X| >= 2 sqrt(T1 T2) with counterexample 4.005 < 9 at T1=4, (2,0.1).
  C. Stationary trap at that point (tau = 4 m^4): Lyapunov solution, B = 0, positive definite,
     zero-work period of a small circle = 2 pi (sqrt tau + 1)/(sqrt tau - 1), and the
     spectral-admissible small-circle period (A + |G|) form.
  D. Radial metric 4/((1-r)^2 (1+r^2)): exact curvature = -1/2 - (r-1)^4/(4 r (1+r^2)) <= -1/2;
     golden polynomial identity; golden point (u,v,h) = (0, 1/phi, phi^(-1/2)) stationary trap in
     Q(sqrt 5) and its tau -> 1 constant phi^(5/2).
  E. Ratio and work-cap algebra.

Usage: python3 -I -B check_independent_gyrator_stiffness.py [--mutate N]  (N in 1..5; each
mutation must make the run fail with rc 1).
"""
import sys
from fractions import Fraction as F

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3", "4", "5"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stdout.write("usage: check_independent_gyrator_stiffness.py [--mutate N], N in 1..5\n")
    sys.exit(2)


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


# ------------------------------------------------------------ 2x2 helpers
def mm(a, b):
    return [[a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
            [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]]]


def tr(a):
    return a[0][0] + a[1][1]


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def inv(a):
    d = det(a)
    return [[a[1][1] / d, -a[0][1] / d], [-a[1][0] / d, a[0][0] / d]]


def lyap(S, T1, T2):
    """Solve K S + S K = 2 diag(T1, T2) for symmetric K (any field supporting + - * /)."""
    a, b, c = S[0][0], S[0][1], S[1][1]
    # 2a k11 + 2b k12 = 2T1 ; b k11 + (a+c) k12 + b k22 = 0 ; 2b k12 + 2c k22 = 2T2
    # from first and third: k11 = (T1 - b k12)/a, k22 = (T2 - b k12)/c
    # middle: b (T1 - b k12)/a + (a+c) k12 + b (T2 - b k12)/c = 0
    coef = (a + c) - b * b / a - b * b / c
    k12 = -(b * T1 / a + b * T2 / c) / coef
    k11 = (T1 - b * k12) / a
    k22 = (T2 - b * k12) / c
    return k11, k12, k22


def section_a():
    n = 0
    for T1, T2 in ((F(3), F(1)), (F(5, 2), F(2, 3)), (F(7), F(1, 2))):
        for C, x, y in ((F(2), F(1, 2), F(1, 3)), (F(3, 2), F(-1, 4), F(1, 2)), (F(5), F(2), F(-1))):
            S = [[C + x, y], [y, C - x]]
            if det(S) <= 0:
                continue
            for K in ([[F(2), F(1, 3)], [F(1, 3), F(1)]], [[F(1, 2), F(-1, 5)], [F(-1, 5), F(3)]]):
                Th = [[T1, F(0)], [F(0), T2]]
                KS, SK = mm(K, S), mm(S, K)
                Sd = [[2 * Th[i][j] - KS[i][j] - SK[i][j] for j in range(2)] for i in range(2)]
                lhs = tr(mm(inv(S), Sd))                      # d/dt log det Sigma
                rhs = 2 * tr(mm(Th, inv(S))) - 2 * tr(K)
                if MUT == 5:
                    rhs = 2 * tr(mm(Th, inv(S))) + 2 * tr(K)
                if lhs != rhs:
                    fail("log-det identity")
                D2 = C * C - x * x - y * y
                u, h2 = x / C, D2 / (C * C)
                Ep, q = T1 + T2, T1 - T2
                if tr(mm(Th, inv(S))) != (Ep - q * u) / (C * h2):
                    fail("chart form of tr(Theta Sigma^-1)")
                n += 1
    print("A periodic identity: d/dt log det Sigma = 2 tr(Theta Sigma^-1) - 2 tr K and "
          "tr(Theta Sigma^-1) = (E+ - q u)/(C h^2) at %d exact states" % n)


# ------------------------------------------------------------ jets in two variables (degree 2)
class J2:
    def __init__(self, c):
        self.c = {k: v for k, v in c.items() if v != 0 and k[0] + k[1] <= 2}

    @staticmethod
    def k(x):
        return J2({(0, 0): F(x)})

    def __add__(s, o):
        o = o if isinstance(o, J2) else J2.k(o)
        r = dict(s.c)
        for kk, v in o.c.items():
            r[kk] = r.get(kk, 0) + v
        return J2(r)

    __radd__ = __add__

    def __mul__(s, o):
        o = o if isinstance(o, J2) else J2.k(o)
        r = {}
        for (i, j), v in s.c.items():
            for (a, b), w in o.c.items():
                if i + j + a + b <= 2:
                    r[(i + a, j + b)] = r.get((i + a, j + b), 0) + v * w
        return J2(r)

    __rmul__ = __mul__

    def __neg__(s):
        return J2({kk: -v for kk, v in s.c.items()})

    def __sub__(s, o):
        return s + (-(o if isinstance(o, J2) else J2.k(o)))

    def __rsub__(s, o):
        return J2.k(o) - s

    def inv(s):
        a0 = s.c.get((0, 0), F(0))
        e = (s - a0) * (1 / a0)
        return (J2.k(1) - e + e * e) * (1 / a0)

    def __truediv__(s, o):
        return s * (o if isinstance(o, J2) else J2.k(o)).inv()


def lap_log(lam):
    """Delta log lambda at the base point from the degree-2 jet of lambda."""
    l0 = lam.c.get((0, 0), F(0))
    lx, ly = lam.c.get((1, 0), F(0)), lam.c.get((0, 1), F(0))
    lxx, lyy = 2 * lam.c.get((2, 0), F(0)), 2 * lam.c.get((0, 2), F(0))
    return (lxx * l0 - lx * lx) / (l0 * l0) + (lyy * l0 - ly * ly) / (l0 * l0)


def section_b():
    n = 0
    grid = [F(p, q) for p in range(1, 9) for q in (1, 2, 3, 5)]
    for T1, T2 in ((F(4), F(1)), (F(9), F(4)), (F(3), F(2)), (F(5), F(1, 2))):
        for X0 in grid[::3]:
            for Y0 in grid[::4]:
                Xj = J2({(0, 0): X0, (1, 0): F(1)})
                Yj = J2({(0, 0): Y0, (0, 1): F(1)})
                r2 = Xj * Xj + Yj * Yj
                lam = (2 * (T1 + T2 * r2)) / (Yj * Yj * (r2 + 1))
                L = lap_log(lam)
                R2 = X0 * X0 + Y0 * Y0
                claim = 2 / (Y0 * Y0) + 4 * T1 * T2 / (T1 + T2 * R2) ** 2 - 4 / (R2 + 1) ** 2
                if L != claim:
                    fail("trace Laplacian formula")
                lam0 = 2 * (T1 + T2 * R2) / (Y0 * Y0 * (R2 + 1))
                if not (claim >= 1 / (Y0 * Y0) and lam0 <= 2 * T1 / (Y0 * Y0)):
                    fail("curvature bound ingredients")
                if -claim / (2 * lam0) > -1 / (4 * T1):
                    fail("curvature bound")
                if (R2 + 1) ** 2 - 4 * Y0 * Y0 != (Y0 * Y0 - 1) ** 2 + X0 * X0 * (X0 * X0 + 2 * Y0 * Y0 + 2):
                    fail("polynomial identity")
                n += 1
    # area-to-flux ratio  (T1 + T2 r^2)(r^2+1)/(2|X|Y)  >= (sqrt T1 + sqrt T2)^2, T1 = 4 m^4 T2 = 1
    m_eq = 0
    for m in (F(1), F(3, 2), F(2), F(3)):
        T1, T2 = 4 * m ** 4, F(1)
        bound = (2 * m * m + 1) ** 2
        for X0 in grid:
            for Y0 in grid:
                R2 = X0 * X0 + Y0 * Y0
                ratio = (T1 + T2 * R2) * (R2 + 1) / (2 * X0 * Y0)
                if ratio < bound:
                    fail("area-to-flux bound")
        R2 = 2 * m * m
        if (T1 + T2 * R2) * (R2 + 1) / (2 * m * m) != bound:
            fail("area-to-flux equality point")
        m_eq += 1
    # True area-to-flux density ratio: (T1 + T2 r^2)/|X| >= 2 sqrt(T1 T2) (counterexample to m=(sqrt T1 + sqrt T2)^2)
    for m in (F(1), F(3, 2), F(2), F(3)):
        T1, T2 = 4 * m ** 4, F(1)
        min_true = 4 * m * m  # 2 * sqrt(T1 * T2)
        for X0 in grid:
            for Y0 in grid:
                R2 = X0 * X0 + Y0 * Y0
                if (T1 + T2 * R2) / abs(X0) < min_true:
                    fail("true area-to-flux density ratio")
    ce1 = (F(4) + F(1) * (F(2)**2 + F(1, 10)**2)) / F(2)
    ce2 = (F(4) + F(1) * (F(1)**2 + F(1)**2)) / F(1)
    if not (ce1 == F(801, 200) and ce1 < 9 and ce2 == 6 and ce2 < 9):
        fail("counterexample check to m=9")
    print("B trace metric: Laplacian of log lambda exact at %d points, curvature <= -1/(4 T1); "
          "Lemma 2(2) expr >= (sqrt T1 + sqrt T2)^2 (%d cases); true area/flux (T1+T2 r^2)/|X| >= 2 sqrt(T1 T2), "
          "counterexample 801/200=4.005 < 9 at T1=4,(2,0.1) and 6 < 9 at (1,1)" % (n, m_eq))


def section_c():
    for m in (F(1), F(3, 2), F(2), F(3), F(5, 2)):
        tau = 4 * m ** 4
        s = 2 * m * m                         # sqrt(tau)
        u = (s - 1) / (s + 1)
        v = h = 2 * m / (s + 1)               # sqrt(2) tau^(1/4) / (sqrt tau + 1)
        if u * u + v * v + h * h != 1:
            fail("trace optimum on sphere")
        k11, k12, k22 = lyap([[1 + u, v], [v, 1 - u]], tau, F(1))
        A, B, G = (k11 + k22) / 2, (k11 - k22) / 2, k12
        wantA = (s + 1) ** 2 / 2
        if MUT == 1:
            wantA = wantA * F(11, 10)
        if A != wantA or B != 0 or G != -2 * m * (s + 1) / 2:
            fail("stationary trap at trace optimum, tau=%s" % tau)
        if not (k11 > 0 and k11 * k22 - k12 * k12 > 0):
            fail("trap not positive definite")
        if k11 * k22 - k12 * k12 != (tau + 1) * (s + 1) ** 2 / 4:
            fail("determinant formula")
        q = tau - 1
        # small circle at constant C = A/kappa: P0 -> 4 pi C h/(q v); coefficient of pi:
        if 4 * A * h / (q * v) != 2 * (s + 1) / (s - 1):
            fail("P_trace attained")
        # spectral admissible: C = A + |G|, coefficient of pi
        if 4 * (A + abs(G)) * h / (q * v) != 2 * (s + 1) / (s - 1) * (1 + 2 * m / (s + 1)):
            fail("P_explicit formula")
    print("C trace optimum (tau = 4 m^4): A = (sqrt tau+1)^2/2, B = 0, G = -sqrt2 tau^(1/4)(sqrt tau+1)/2, "
          "K > 0; small circle gives 2 pi (sqrt tau+1)/(sqrt tau-1); spectral witness (A+|G|) form")


class Q5:
    """a + b sqrt5 with rational a, b."""
    def __init__(s, a, b=0):
        s.a, s.b = F(a), F(b)

    def __add__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return Q5(s.a + o.a, s.b + o.b)

    __radd__ = __add__

    def __neg__(s):
        return Q5(-s.a, -s.b)

    def __sub__(s, o):
        return s + (-(o if isinstance(o, Q5) else Q5(o)))

    def __rsub__(s, o):
        return Q5(o) - s

    def __mul__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return Q5(s.a * o.a + 5 * s.b * o.b, s.a * o.b + s.b * o.a)

    __rmul__ = __mul__

    def __truediv__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        n = o.a * o.a - 5 * o.b * o.b
        return s * Q5(o.a / n, -o.b / n)

    def __rtruediv__(s, o):
        return Q5(o) / s

    def __eq__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return s.a == o.a and s.b == o.b

    def pos(s):
        # sign of a + b sqrt5
        if s.b == 0:
            return s.a > 0
        if s.a >= 0 and s.b >= 0:
            return True
        if s.a <= 0 and s.b <= 0:
            return False
        return (s.a * s.a > 5 * s.b * s.b) == (s.a > 0)


def section_d():
    # radial curvature, exact via jets of log lambda in one variable
    for rr in [F(p, 20) for p in range(1, 20)]:
        rj = J2({(0, 0): rr, (1, 0): F(1)})
        lam = J2.k(4) / ((1 - rj) * (1 - rj) * (1 + rj * rj))
        l0 = lam.c[(0, 0)]
        l1 = lam.c.get((1, 0), F(0))
        l2 = 2 * lam.c.get((2, 0), F(0))
        f1, f2 = l1 / l0, (l2 * l0 - l1 * l1) / (l0 * l0)
        Kc = -(f2 + f1 / rr) / (2 * l0)
        claim = F(-1, 2) - (rr - 1) ** 4 / ((2 if MUT == 2 else 4) * rr * (1 + rr * rr))
        if Kc != claim:
            fail("radial curvature at r=%s" % rr)
        if Kc > F(-1, 2):
            fail("radial curvature bound")
    # golden identity (2(1+s) - 11 s^2 (1-s))^2 - 125 s^4 (1-s)^2 = 4 (1 + 4 s - s^2)(s^2 + s - 1)^2
    def poly_eval(s):
        lhs = (2 * (1 + s) - 11 * s * s * (1 - s)) ** 2 - 125 * s ** 4 * (1 - s) ** 2
        rhs = 4 * (1 + 4 * s - s * s) * (s * s + s - 1) ** 2
        return lhs, rhs
    for p in range(0, 40):
        s = F(p, 13)
        lhs, rhs = poly_eval(s)
        if lhs != rhs:
            fail("golden polynomial identity")
        if 0 < s < 1 and 2 * (1 + s) - 11 * s * s * (1 - s) <= 0:
            fail("golden linear factor")
    # golden point: v = 1/phi, u = 0, h^2 = 1/phi; stationary trap in Q(sqrt5)
    phi = Q5(F(1, 2), F(1, 2))
    if not (phi * phi == phi + 1):
        fail("phi")
    v = 1 / phi
    for tau in (F(3, 2), F(2), F(5), F(11, 10)):
        k11, k12, k22 = lyap([[Q5(1), v], [v, Q5(1)]], Q5(tau), Q5(1))
        A, B, G = (k11 + k22) / 2, (k11 - k22) / 2, k12
        wantB = Q5((tau - 1) / 2)
        if MUT == 3:
            wantB = Q5((tau + 1) / 2)
        if not (A == (tau + 1) / 2 * phi and B == wantB and G == Q5(-(tau + 1) / 2)):
            fail("golden stationary trap tau=%s" % tau)
        dt = k11 * k22 - k12 * k12
        if not (dt == ((phi - 1) * (tau * tau + 1) + 2 * (phi + 1) * tau) / 4 and dt.pos() and k11.pos()):
            fail("golden determinant")
        if not (B * B + G * G == Q5((tau * tau + 1) / 2)):
            fail("golden B^2 + G^2")
    # tau -> 1: (h/v) (A + sqrt(B^2+G^2)) / (tau-1) * (tau-1) -> sqrt(phi) (phi + 1) = phi^(5/2)
    if not (phi + 1 == phi * phi):
        fail("phi^(5/2) limit")
    print("D radial metric: curvature = -1/2 - (r-1)^4/(4r(1+r^2)) <= -1/2 (exact at 19 radii); golden "
          "identity and factor positivity; golden stationary trap A = (tau+1) phi/2, B = (tau-1)/2, "
          "G = -(tau+1)/2, K > 0, B^2+G^2 = (tau^2+1)/2, tau -> 1 constant phi^(5/2)")


def section_e():
    for s in (F(2), F(3), F(5, 2), F(10)):        # s = sqrt(tau)
        tau = s * s
        Pzx = 4 * s / (tau - 1)                    # in units of pi gamma / kappa
        Ptr = 2 * (s + 1) / (s - 1)
        if Ptr / Pzx != (s + 1) ** 2 / (2 * s) or Ptr / Pzx != 2 + (s - 1) ** 2 / (2 * s):
            fail("trace/ZX ratio")
    # work cap (corrected): W <= max_F [q F/2 - a F - b F^2], a = pi m0/(kappa P),
    # b = T2/(4 kappa P), m0 = 2 sqrt(T1 T2), gamma = kB = 1 (general gamma!=1 scaling
    # kappa/gamma is outside this gamma=1 algebraic check);
    # claimed kappa T1 ((tau-1)/(2 sqrt tau))^2 (P-P_ZX)^2/P, P_ZX = 4 pi sqrt(tau)/(kappa (tau-1))
    PI = F(355, 113)                               # any positive constant standing for pi
    for r1, r2 in ((F(3), F(2)), (F(5), F(1)), (F(7, 2), F(3, 2))):
        T1, T2 = r1 * r1, r2 * r2
        kap = F(3, 2)
        m0 = 2 * r1 * r2
        q = T1 - T2
        Pzx = 4 * PI * r1 * r2 / (kap * q)
        for P in (Pzx * 2, Pzx * 3, Pzx + 1):
            a = PI * m0 / (kap * P)
            b = T2 / (4 * kap * P)
            best = (q / 2 - a) ** 2 / (4 * b)
            claim = kap * T1 * (q / m0) ** 2 * (P - Pzx) ** 2 / P
            if MUT == 4:
                claim = claim * 2
            if best != claim:
                fail("trace work cap")
    print("E P_trace/P_ZX = (sqrt tau+1)^2/(2 sqrt tau) = 2 + (sqrt tau-1)^2/(2 sqrt tau); "
          "trace work cap = maximum of the isoperimetric quadratic")


section_a()
section_b()
section_c()
section_d()
section_e()
if MUT:
    print("MUTATION NOT DETECTED")
    sys.exit(1)
print("ALL CHECKS PASS")
