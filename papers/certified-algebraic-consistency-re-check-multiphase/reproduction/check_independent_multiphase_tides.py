#!/usr/bin/env python3
"""Independent exact checker for algebraic consistency properties of the
equations printed in van Dijk, Farhat, Nicholls & Lichtenberg,
"Multiphase tides in a solidifying Hadean Earth rapidly drive the Moon
beyond 20 Earth radii", arXiv:2612.21882v1 (PDF equation numbers).

Written from the PDF, not from any other verifier. Stdlib only:
math, fractions, itertools, sys. Exact rational / Laurent-polynomial
arithmetic; the only floating-point use is the illustrative gate G9.

Gates
  G1  Motion matrices (A1), (A3)-(A7): J(A + I/r) is symmetric as an
      identity in all symbols (so r^2 * yA^T J yB is constant inside a
      layer), and tr A = -6/r, -8/r.
  G2  Table 1 interface rows preserve yA^T J yB (symbolic), and the
      condition counts x = (M- + M+)/2 of Eq. (B29).
  G3  Gassmann, Eq. (5): exact gaps kV-ku = v t (ks-kl)^2/Q and
      ku-kR = kd ks v^2 (ks-kl)^2/(Q DR), t = (1-v)ks - kd, Q = ks DR - kl kd.
  G4  Eq. (D55): the real-grain rank-1 form stated in the paper.
  G5  Eq. (25): -Im k_n closed form, drag involution, drag ceiling.
  G6  Eq. (25): peak equation P(x) = a^2 + 2 a x - 3 x^2 - sR^2 x = 0
      (x = freq^2), unique positive root, exact bracket
      a^2/sR^2 < x* < a^2/(sR^2 - 2a) for 2 sR^2 > 3a.
  G7  Eq. (17): |Im k_n| <= (3/(4(n-1))) a/(1+a) whenever
      Re(mu * J(freq)) >= 1 (Maxwell attains it).
  G8  Eqs. (35)-(38), (47): per-harmonic angular-momentum conservation
      and energy loss -(I/4) freq K W (symbolic).
  G9  Illustration (floats): Andrade (7) satisfies Re(mu J) >= 1.
"""

import math
import sys
from fractions import Fraction
from itertools import product

F = Fraction


# ---------------------------------------------------------------- Laurent polys
class LP:
    """Laurent polynomial over Q in a fixed list of symbols."""

    def __init__(self, nv, terms=None):
        self.nv = nv
        self.t = {}
        if terms:
            for k, c in terms.items():
                if c != 0:
                    self.t[k] = self.t.get(k, F(0)) + c
            self.t = {k: c for k, c in self.t.items() if c != 0}

    @staticmethod
    def const(nv, c):
        return LP(nv, {tuple([0] * nv): F(c)})

    def __add__(self, o):
        o = o if isinstance(o, LP) else LP.const(self.nv, o)
        r = dict(self.t)
        for k, c in o.t.items():
            r[k] = r.get(k, F(0)) + c
        return LP(self.nv, r)

    __radd__ = __add__

    def __neg__(self):
        return LP(self.nv, {k: -c for k, c in self.t.items()})

    def __sub__(self, o):
        o = o if isinstance(o, LP) else LP.const(self.nv, o)
        return self + (-o)

    def __rsub__(self, o):
        return LP.const(self.nv, o) - self

    def __mul__(self, o):
        if not isinstance(o, LP):
            return LP(self.nv, {k: c * F(o) for k, c in self.t.items()})
        r = {}
        for k1, c1 in self.t.items():
            for k2, c2 in o.t.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                r[k] = r.get(k, F(0)) + c1 * c2
        return LP(self.nv, r)

    __rmul__ = __mul__

    def is_zero(self):
        return len(self.t) == 0


def symbols(names):
    nv = len(names)
    out = {}
    for i, nm in enumerate(names):
        e = [0] * nv
        e[i] = 1
        out[nm] = LP(nv, {tuple(e): F(1)})
        e2 = [0] * nv
        e2[i] = -1
        out["inv_" + nm] = LP(nv, {tuple(e2): F(1)})
    out["_nv"] = nv
    return out


# ---------------------------------------------------------------- reporting
RESULTS = []


def record(name, ok, detail):
    RESULTS.append((name, ok))
    sys.stdout.write(("PASS " if ok else "FAIL ") + name + " :: " + detail + "\n")


def parse_mutation(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 3 and argv[1] == "--mutate" and argv[2] in ("1", "2", "3", "4", "5", "6"):
        return int(argv[2])
    sys.stdout.write("usage: check_independent_multiphase_tides.py [--mutate 1..6]\n")
    sys.exit(2)


# ---------------------------------------------------------------- G1
def motion_matrices(s, porous, mut):
    nv = s["_nv"]
    n, r, ir = s["n"], s["r"], s["inv_r"]
    b, ib = s["b"], s["inv_b"]          # beta (or beta_d)
    mu, imu = s["mu"], s["inv_mu"]
    rho, g, G4, s2 = s["rho"], s["g"], s["G4"], s["s2"]
    drag = s["T"]                        # i * freq * rho * freq_R  (Eq. A7)
    N = n * n + n
    lam = b - 2 * mu                     # lambda = beta - 2 mu   (A2)
    kap = b - F(4, 3) * mu               # kappa  = beta - 4mu/3  (A2)
    Z = LP.const(nv, 0)
    one = LP.const(nv, 1)
    kmr = kap * mu * ir * ib             # kappa mu / (r beta)
    A = [[Z] * 8 for _ in range(8)]
    A[0][0] = -2 * lam * ir * ib
    A[0][1] = N * lam * ir * ib
    A[0][2] = ib
    A[1][0] = -ir
    A[1][1] = ir
    A[1][3] = imu
    A[2][0] = 4 * ir * (3 * kmr - rho * g) - rho * s2
    A[2][1] = N * ir * (rho * g - 6 * kmr)
    A[2][2] = -4 * mu * ir * ib
    A[2][3] = N * ir
    A[2][4] = (n + 1) * rho * ir
    A[2][5] = -rho
    A[3][0] = ir * (rho * g - 6 * kmr)
    A[3][1] = 2 * mu * ir * ir * (N * (one + lam * ib) - 1) - rho * s2 + drag
    A[3][2] = -lam * ir * ib
    A[3][3] = -3 * ir
    A[3][4] = -rho * ir
    A[4][0] = G4 * rho
    A[4][4] = -(n + 1) * ir
    A[4][5] = one
    A[5][0] = G4 * rho * (n + 1) * ir
    A[5][1] = -G4 * rho * N * ir
    A[5][5] = (n - 1) * ir
    if not porous:
        return [row[:6] for row in A[:6]]
    rl, L, iv, al, S, Dr = s["rl"], s["L"], s["inv_v"], s["al"], s["S"], s["Dr"]
    v = s["v"]
    av = [Z, Z, g, Z, Z, -G4]            # a (A3)
    bv = [g, Z, Z, Z, -one, Z]           # b (A3)
    for i in range(6):
        for j in range(6):
            A[i][j] = A[i][j] + rl * rl * L * av[i] * bv[j]
    amr = al * mu * ir * ib              # biot mu / (r beta_d)
    # (A4)
    A[0][6] = al * ib
    A[2][6] = rl * g * L - 4 * amr
    A[2][7] = rl * rl * g * g * L * iv - 4 * rl * g * ir
    A[3][6] = 2 * amr
    A[3][7] = rl * g * ir
    A[4][7] = G4 * rl
    A[5][6] = -G4 * rl * L
    A[5][7] = G4 * rl * ((n + 1) * ir - rl * g * L * iv)
    # (A5)
    A[6][0] = 4 * rl * g * ir - rl * rl * g * g * L * iv
    A[6][1] = -N * rl * g * ir
    A[6][4] = rl * rl * g * L * iv - (n + 1) * rl * ir
    A[6][5] = rl if mut != 1 else -rl
    A[7][0] = rl * g * L - 4 * amr
    A[7][1] = 2 * amr * N
    A[7][2] = -al * ib
    A[7][4] = -rl * L
    # (A6)
    A[6][6] = -rl * g * L * iv
    A[6][7] = Dr + iv * (4 * rl * g * ir - G4 * (rho - v * rl) * rl - rl * rl * g * g * L * iv)
    A[7][6] = L - S - al * al * ib
    A[7][7] = rl * g * L * iv - 2 * ir
    return A


def jmatrix(s, dim):
    nv = s["_nv"]
    n = s["n"]
    N = n * n + n
    Z = LP.const(nv, 0)
    J = [[Z] * dim for _ in range(dim)]
    J[0][2], J[2][0] = LP.const(nv, 1), LP.const(nv, -1)
    J[1][3], J[3][1] = N, -N
    J[4][5], J[5][4] = s["inv_G4"], -s["inv_G4"]
    if dim == 8:
        J[6][7], J[7][6] = LP.const(nv, 1), LP.const(nv, -1)
    return J


def gate_motion(mut):
    names = ["n", "r", "b", "mu", "rho", "g", "G4", "s2", "T", "rl", "L", "v", "al", "S", "Dr"]
    s = symbols(names)
    ok_all = True
    info = []
    for porous, dim in ((False, 6), (True, 8)):
        A = motion_matrices(s, porous, mut)
        J = jmatrix(s, dim)
        ir = s["inv_r"]
        Ap = [[A[i][j] + (ir if i == j else 0) for j in range(dim)] for i in range(dim)]
        M = [[LP.const(s["_nv"], 0)] * dim for _ in range(dim)]
        for i, j in product(range(dim), range(dim)):
            acc = LP.const(s["_nv"], 0)
            for k in range(dim):
                if not J[i][k].is_zero() and not Ap[k][j].is_zero():
                    acc = acc + J[i][k] * Ap[k][j]
            M[i][j] = acc
        bad = [(i, j) for i, j in product(range(dim), range(dim)) if i < j and not (M[i][j] - M[j][i]).is_zero()]
        tr = LP.const(s["_nv"], 0)
        for i in range(dim):
            tr = tr + A[i][i]
        tr_ok = (tr + dim * ir).is_zero()
        ok = (len(bad) == 0) and tr_ok
        ok_all = ok_all and ok
        info.append(f"{dim}x{dim}: asym_pairs={len(bad)} trace=-{dim}/r:{tr_ok}")
    record("G1_MOTION_MATRIX_RECIPROCITY_SYMBOLIC", ok_all, "; ".join(info))


# ---------------------------------------------------------------- G2
def gate_interfaces(mut):
    names = ["N", "iG", "U1", "V1", "X1", "Y1", "F1", "Q1", "P1", "W1",
             "U2", "V2", "X2", "Y2", "F2", "Q2", "P2", "W2", "Va", "Vb", "Pa", "Pb"]
    s = symbols(names)
    nv = s["_nv"]
    Z = LP.const(nv, 0)

    def form(y1, y2):
        # y = (U, V, X, Y, -Phi, Psi, P, W); weights 1, n(n+1), 1/(4 pi G), 1
        return (y1[0] * y2[2] - y1[2] * y2[0]
                + s["N"] * (y1[1] * y2[3] - y1[3] * y2[1])
                + s["iG"] * (y1[4] * y2[5] - y1[5] * y2[4])
                + (y1[6] * y2[7] - y1[7] * y2[6]))

    U1, V1, X1, Y1, F1, Q1, P1, W1 = (s[k] for k in ("U1", "V1", "X1", "Y1", "F1", "Q1", "P1", "W1"))
    U2, V2, X2, Y2, F2, Q2, P2, W2 = (s[k] for k in ("U2", "V2", "X2", "Y2", "F2", "Q2", "P2", "W2"))
    Va, Vb, Pa, Pb = s["Va"], s["Vb"], s["Pa"], s["Pb"]
    sg = 1 if mut == 2 else -1
    rows = {}
    # solid -> mush (closed pores): W+ = 0, P+ free, first six continuous
    rows["solid->mush"] = ((U1, V1, X1, Y1, F1, Q1, Z, Z), (U2, V2, X2, Y2, F2, Q2, Z, Z),
                           (U1, V1, X1, Y1, F1, Q1, Pa, Z), (U2, V2, X2, Y2, F2, Q2, Pb, Z))
    rows["mush->solid"] = (rows["solid->mush"][2], rows["solid->mush"][3],
                           rows["solid->mush"][0], rows["solid->mush"][1])
    # solid -> fluid (free slip): Y- = Y+ = 0, V jumps
    rows["solid->fluid"] = ((U1, V1, X1, Z, F1, Q1, Z, Z), (U2, V2, X2, Z, F2, Q2, Z, Z),
                            (U1, Va, X1, Z, F1, Q1, Z, Z), (U2, Vb, X2, Z, F2, Q2, Z, Z))
    rows["fluid->solid"] = (rows["solid->fluid"][2], rows["solid->fluid"][3],
                            rows["solid->fluid"][0], rows["solid->fluid"][1])
    # mush -> fluid (free slip, open pores): U+ = U- + W-, P- + X+ = 0, X continuous
    rows["mush->fluid"] = ((U1, V1, X1, Z, F1, Q1, sg * X1, W1), (U2, V2, X2, Z, F2, Q2, sg * X2, W2),
                           (U1 + W1, Va, X1, Z, F1, Q1, Z, Z), (U2 + W2, Vb, X2, Z, F2, Q2, Z, Z))
    # fluid -> mush: U- = U+ + W+, P+ + X- = 0
    rows["fluid->mush"] = ((U1 + W1, Va, X1, Z, F1, Q1, Z, Z), (U2 + W2, Vb, X2, Z, F2, Q2, Z, Z),
                           (U1, V1, X1, Z, F1, Q1, sg * X1, W1), (U2, V2, X2, Z, F2, Q2, sg * X2, W2))
    jumps_ok = all((form(p1, p2) - form(m1, m2)).is_zero() for (m1, m2, p1, p2) in rows.values())
    # Table 1 counts, Eq. (B29); M: fluid core 4, solid 6, mush 8, fluid 6, surface 0
    M = {"fc": 4, "solid": 6, "mush": 8, "fluid": 6, "surf": 0}
    table = [("fc", "solid", 5), ("fc", "mush", 6), ("fc", "fluid", 5), ("solid", "mush", 7),
             ("mush", "solid", 7), ("solid", "fluid", 6), ("fluid", "solid", 6), ("mush", "fluid", 7),
             ("fluid", "mush", 7), ("solid", "surf", 3), ("mush", "surf", 4)]
    count_ok = all(F(M[a] + M[c], 2) == x for a, c, x in table)
    record("G2_TABLE1_INTERFACE_FORM_AND_COUNTS", jumps_ok and count_ok,
           f"6 interior rows symbolic jump=0:{jumps_ok}; 11 rows x=(M-+M+)/2:{count_ok}")


# ---------------------------------------------------------------- G3
def gate_gassmann(mut):
    s = symbols(["ks", "kl", "v", "t"])
    ks, kl, v, t = s["ks"], s["kl"], s["v"], s["t"]
    kd = (1 - v) * ks - t
    DR = v * ks + (1 - v) * kl
    Q = ks * DR - kl * kd                       # = ks^2 kl S
    # ku = kd + kl (ks - kd)^2 / Q ; multiply gaps by Q (and DR)
    kV = v * kl + (1 - v) * ks
    upper = (kV - kd) * Q - kl * (ks - kd) * (ks - kd)
    upper_rhs = v * t * (ks - kl) * (ks - kl) if mut != 3 else v * t * (ks + kl) * (ks + kl)
    lower = (kd * Q + kl * (ks - kd) * (ks - kd)) * DR - kl * ks * Q
    lower_rhs = kd * ks * v * v * (ks - kl) * (ks - kl)
    q_floor = Q - v * ks * ks - kl * t          # Q = v ks^2 + kl t  >= v ks^2 > 0
    sym_ok = (upper - upper_rhs).is_zero() and (lower - lower_rhs).is_zero() and q_floor.is_zero()
    # Q = ks^2 kl S cross-check with Eq. (5) on rationals
    num_ok = True
    for ksv, klv, vv, kdv in ((F(100), F(25), F(2, 5), F(30)), (F(70), F(20), F(1, 5), F(500, 11)),
                              (F(150), F(25), F(3, 5), F(0)), (F(9), F(2), F(1, 3), F(6))):
        biot = 1 - kdv / ksv
        S = vv / klv + (biot - vv) / ksv
        ku = kdv + biot * biot / S
        kR = 1 / (vv / klv + (1 - vv) / ksv)
        kVv = vv * klv + (1 - vv) * ksv
        if not (kR <= ku <= kVv):
            num_ok = False
        if kdv == 0 and ku != kR:
            num_ok = False
        if kdv == (1 - vv) * ksv and ku != kVv:
            num_ok = False
        Qv = ksv * (vv * ksv + (1 - vv) * klv) - klv * kdv
        if Qv != ksv * ksv * klv * S:
            num_ok = False
    record("G3_GASSMANN_REUSS_VOIGT_EXACT_GAPS", sym_ok and num_ok,
           f"symbolic gaps:{sym_ok}; rational cases incl. kd=0 (=Reuss) and kd=(1-v)ks (=Voigt):{num_ok}")


# ---------------------------------------------------------------- G4
def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cdiv(a, b):
    d = b[0] * b[0] + b[1] * b[1]
    return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)


def gate_compaction():
    ok = True
    for ks, kl, v, kd, th, pf in ((F(120), F(30), F(3, 10), (F(40), F(15)), (F(3), F(-2)), (F(-5), F(7))),
                                  (F(70), F(20), F(1, 4), (F(40), F(3, 2)), (F(2, 3), F(-1, 5)), (F(7, 2), F(5, 3)))):
        biot = (1 - cdiv(kd, (ks, F(0)))[0], -cdiv(kd, (ks, F(0)))[1])
        S = (v / kl + (biot[0] - v) / ks, biot[1] / ks)
        cross = cmul(pf, (th[0], -th[1]))[0]
        lhs = kd[1] * (th[0] ** 2 + th[1] ** 2) - S[1] * (pf[0] ** 2 + pf[1] ** 2) - 2 * biot[1] * cross
        sh = (th[0] + pf[0] / ks, th[1] + pf[1] / ks)
        rhs = kd[1] * (sh[0] ** 2 + sh[1] ** 2)
        ok = ok and lhs == rhs
    record("G4_D55_REAL_GRAIN_FORM_AS_STATED_IN_PAPER", ok,
           "bracket of (D55) == Im[kd] |tr(e) + pf/ks|^2 for real ks, kl (paper's own sentence under D55)")


# ---------------------------------------------------------------- G5, G6
def gate_ocean(mut):
    ok = True
    for xi, sn2, sig, sR in ((F(3, 10), F(10), F(2), F(1, 2)), (F(1, 5), F(15), F(3), F(2, 3)),
                             (F(2, 7), F(14), F(4), F(5, 4)), (F(1, 3), F(9), F(1, 2), F(7))):
        a = (1 - xi) * sn2
        st = (sig, -sR)                                  # (18)
        den = (a - sig * st[0], -sig * st[1])            # (1-xi) sn^2 - freq*freq_tilde
        k = cdiv((xi * sn2, F(0)), den)                  # (25)
        B = a - sig * sig
        closed = xi * sn2 * sig * sR / (B * B + sig * sig * sR * sR)
        ok = ok and (-k[1] == closed)

        def f(x):
            return xi * sn2 * sig * x / (B * B + sig * sig * x * x)
        star = abs(B) / sig
        ok = ok and f(star * star / sR) == f(sR)                         # involution
        ceil = xi * sn2 / (2 * abs(B))
        gap = xi * sn2 * (abs(B) - sig * sR) ** 2 / (2 * abs(B) * (B * B + sig * sig * sR * sR))
        ok = ok and (ceil - f(sR) == gap) and f(star) == ceil
    # G6: peak of -Im k in freq at fixed sR. -Im k ∝ freq / D(freq^2),
    # D = (a - x)^2 + x sR^2, x = freq^2.  d/dfreq[freq/D] ∝ D - 2x D'(x) = P(x).
    s = symbols(["a", "x", "sR"])
    a, x, sR = s["a"], s["x"], s["sR"]
    D = (a - x) * (a - x) + x * sR * sR
    Dp = -2 * (a - x) + sR * sR
    P = a * a + 2 * a * x - 3 * x * x - sR * sR * x
    c3 = 3 if mut != 4 else 2
    claimed = a * a + 2 * a * x - c3 * x * x - sR * sR * x
    deriv_ok = (D - 2 * x * Dp - claimed).is_zero() and (D - 2 * x * Dp - P).is_zero()
    # unique positive root: P(0) = a^2 > 0, leading coeff -3 < 0 (product of roots = -a^2/3 < 0)
    br_ok = True
    for av, sRv in product((F(1), F(7), F(3, 2)), (F(2), F(3), F(10), F(40))):
        if 2 * sRv * sRv <= 3 * av or sRv * sRv <= 2 * av:
            continue
        def Pv(xx):
            return av * av + 2 * av * xx - 3 * xx * xx - sRv * sRv * xx
        lo, hi = av * av / (sRv * sRv), av * av / (sRv * sRv - 2 * av)
        br_ok = br_ok and Pv(lo) > 0 and Pv(hi) < 0
        br_ok = br_ok and Pv(lo) == av ** 3 * (2 * sRv * sRv - 3 * av) / sRv ** 4
        br_ok = br_ok and Pv(hi) == -3 * hi * hi
    record("G5_EQ25_CLOSED_FORM_INVOLUTION_CEILING", ok, "4 rational cases, exact")
    record("G6_EQ25_PEAK_EQUATION_AND_BRACKET", deriv_ok and br_ok,
           f"P(x)=a^2+2ax-3x^2-sR^2 x symbolic:{deriv_ok}; a^2/sR^2 < x* < a^2/(sR^2-2a):{br_ok}")


# ---------------------------------------------------------------- G7
def gate_ceiling(mut):
    # k = K0 c/(c+a), c = mu*J = x - i y ; -Im k = K0 a y / ((x+a)^2 + y^2)
    s = symbols(["a", "x", "y"])
    a, x, y = s["a"], s["x"], s["y"]
    Dn = (x + a) * (x + a) + y * y
    # K0 a/(2(1+a)) - K0 a y/Dn = K0 a [ (y-(1+a))^2 + (x+a)^2 - (1+a)^2 ] / (2(1+a) Dn)
    lhs = Dn - 2 * y * (1 + a)
    rhs = (y - (1 + a)) * (y - (1 + a)) + (x + a) * (x + a) - (1 + a) * (1 + a)
    sym_ok = (lhs - rhs).is_zero()
    num_ok = True
    xs = (F(1), F(5, 4), F(3)) if mut != 6 else (F(1, 2), F(1), F(3))
    for n in (2, 3, 4):
        K0 = F(3, 2 * (n - 1))
        for av, xv, yv in product((F(1, 2), F(3), F(7)), xs, (F(0), F(1, 3), F(2), F(8))):
            c = (xv, -yv)
            k = cdiv((K0 * c[0], K0 * c[1]), (c[0] + av, c[1]))
            bound = K0 * av / (2 * (1 + av))
            num_ok = num_ok and abs(k[1]) <= bound
            if xv == 1 and yv == 1 + av:
                num_ok = num_ok and abs(k[1]) == bound
        # Maxwell: mu*J = 1 + 1/(i w) = 1 - i/w  ->  y = 1/w; peak at w = 1/(1+a)
        for av in (F(1), F(7)):
            w = 1 / (1 + av)
            c = (F(1), -1 / w)
            k = cdiv((K0 * c[0], K0 * c[1]), (c[0] + av, c[1]))
            num_ok = num_ok and -k[1] == K0 * av / (2 * (1 + av))
    record("G7_EQ17_DISSIPATION_CEILING_ANY_RHEOLOGY_REJ_GE_1", sym_ok and num_ok,
           f"symbolic gap:{sym_ok}; rational samples n=2..4, Maxwell attains:{num_ok}")


# ---------------------------------------------------------------- G8
def gate_orbit(mut):
    s = symbols(["n", "a", "Mj", "Ml", "T", "R", "q", "e", "s", "m", "K", "W", "Om"])
    n, a, Mj, Ml, R, q, e = s["n"], s["a"], s["Mj"], s["Ml"], s["R"], s["q"], s["e"]
    sh, m, K, W, Om = s["s"], s["m"], s["K"], s["W"], s["Om"]
    iT, ia, iMj, ie, iq = s["inv_T"], s["inv_a"], s["inv_Mj"], s["inv_e"], s["inv_q"]
    # T = Mj + Ml ; G = n^2 a^3 / T (Kepler) ; beta = Mj Ml / T
    G = n * n * a * a * a * iT
    beta = Mj * Ml * iT
    E = n * Ml * iMj * R * R * R * R * R * ia * ia * ia * ia * ia
    I = G * Ml * Ml * R * R * R * R * R * ia * ia * ia * ia * ia * ia
    CdOm = -I * F(1, 4) * m * K * W                                             # C * dSpin/dt (36)
    qq = q if mut != 5 else LP.const(s["_nv"], 1)
    e_dot = E * q * F(1, 4) * ie * (sh * qq - m) * K * W                        # (37)
    adot_a = E * F(1, 2) * sh * K * W                                            # (38)
    L_orb = beta * n * a * a * q                                                 # (47)
    # dL_orb/dt = L_orb (adot/(2a) + qdot/q), qdot/q = -e edot / q^2
    dL = L_orb * (adot_a * F(1, 2) - e * e_dot * iq * iq)
    am_ok = (CdOm + dL).is_zero()
    # energy: d/dt(C Om^2/2) + d/dt(-G Mj Ml/(2a)) = Om * C Om_dot + G Mj Ml/(2a) * adot/a
    dE = Om * CdOm + G * Mj * Ml * F(1, 2) * ia * adot_a
    freq = m * Om - sh * n                                                      # (27)
    en_ok = (dE + I * F(1, 4) * freq * K * W).is_zero()
    record("G8_EQ36_38_47_PER_HARMONIC_AM_AND_ENERGY", am_ok and en_ok,
           f"C*dSpin+dL_orb=0 symbolic:{am_ok}; dE=-(I/4) freq K W symbolic:{en_ok}")


# ---------------------------------------------------------------- G9
def gate_andrade_illustration():
    ok = True
    worst = 10.0
    for andrade_exp in (0.14, 0.2, 0.3, 0.4):
        gam = math.gamma(1.0 + andrade_exp)
        for lw in range(-30, 31):
            w = 10.0 ** (lw * 0.2)                       # freq * tau_A (= freq * tau_M)
            re_muJ = 1.0 + gam * w ** (-andrade_exp) * math.cos(andrade_exp * math.pi * 0.5)
            worst = min(worst, re_muJ)
            ok = ok and re_muJ >= 1.0
    record("G9_ANDRADE_RE_MUJ_GE_1_ILLUSTRATION_FLOAT", ok, f"min Re(mu J) over grid = {worst:.6f} (>= 1)")


def main():
    mut = parse_mutation(sys.argv)
    gate_motion(mut)
    gate_interfaces(mut)
    gate_gassmann(mut)
    gate_compaction()
    gate_ocean(mut)
    gate_ceiling(mut)
    gate_orbit(mut)
    gate_andrade_illustration()
    good = sum(1 for _, ok in RESULTS if ok)
    sys.stdout.write(f"RESULT {'PASS' if good == len(RESULTS) else 'FAIL'} {good}/{len(RESULTS)}"
                     + (f" (mutation {mut})" if mut else "") + "\n")
    return 0 if good == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
