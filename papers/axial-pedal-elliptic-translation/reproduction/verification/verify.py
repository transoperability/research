#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  Global QRT-Weierstrass Isomorphism, Unconditional Non-Regularity of V(3,-2,3),
  and General m-Factor Concentric-Sphere Polar Duality.

Audit contract:
  - Python 3.9+ stdlib only (fractions.Fraction, itertools, sys)
  - Zero floating-point literals or float() calls
  - Zero assert statements (safe under python3 -I -B -O)
  - 3/3 strict negative controls
"""

from fractions import Fraction
from itertools import combinations, product
import sys


class AuditTracker:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.negative_control_passed = 0
        self.negative_control_total = 0

    def check(self, name, cond, detail=""):
        if cond:
            self.passed += 1
            print(f"[PASS] {name}" + (f" ({detail})" if detail else ""))
        else:
            self.failed += 1
            print(f"[FAIL] {name}" + (f" ({detail})" if detail else ""))

    def negative_control(self, name, rejected, detail=""):
        self.negative_control_total += 1
        if rejected:
            self.negative_control_passed += 1
            self.passed += 1
            print(f"[NEGATIVE_CONTROL PASS] {name}" + (f" ({detail})" if detail else ""))
        else:
            self.failed += 1
            print(f"[NEGATIVE_CONTROL FAIL] {name}" + (f" ({detail})" if detail else ""))


# ---------------------------------------------------------------------------
# Univariate polynomial arithmetic over Q (exact Fraction)
# ---------------------------------------------------------------------------

def p_trim(p):
    res = list(p)
    while res and res[-1] == 0:
        res.pop()
    return res


def p_add(a, b):
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i, c in enumerate(a):
        res[i] += c
    for i, c in enumerate(b):
        res[i] += c
    return p_trim(res)


def p_sub(a, b):
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i, c in enumerate(a):
        res[i] += c
    for i, c in enumerate(b):
        res[i] -= c
    return p_trim(res)


def p_mul(a, b):
    if not a or not b:
        return []
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    res[i + j] += ca * cb
    return p_trim(res)


def p_divmod(a, b):
    a = p_trim(a)
    b = p_trim(b)
    if not b:
        raise ZeroDivisionError("Polynomial division by zero")
    db = len(b) - 1
    lb = b[-1]
    q = [Fraction(0)] * max(0, len(a) - db)
    r = list(a)
    while len(r) - 1 >= db:
        dr = len(r) - 1
        coef = r[-1] / lb
        shift = dr - db
        q[shift] = coef
        for i in range(db + 1):
            r[shift + i] -= coef * b[i]
        r = p_trim(r)
    return p_trim(q), r


def p_gcd(a, b):
    a, b = p_trim(a), p_trim(b)
    while b:
        _, r = p_divmod(a, b)
        a, b = b, r
    if a:
        lc = a[-1]
        a = [c / lc for c in a]
    return a


class QuadFunctionField:
    """Exact arithmetic in Q(t)[s] / (s^2 - f(t))."""

    def __init__(self, f):
        self.f = p_trim(f)

    def norm(self, a, b, d):
        a, b, d = p_trim(a), p_trim(b), p_trim(d)
        if not a and not b:
            return ([], [], [Fraction(1)])
        g = d
        if a:
            g = p_gcd(g, a)
        if b:
            g = p_gcd(g, b)
        if len(g) > 1 or (g and g[0] != 1):
            a = p_divmod(a, g)[0] if a else []
            b = p_divmod(b, g)[0] if b else []
            d = p_divmod(d, g)[0]
        lc = d[-1]
        return ([c / lc for c in a], [c / lc for c in b], [c / lc for c in d])

    def const(self, c):
        c = Fraction(c)
        return ([c] if c else [], [], [Fraction(1)])

    def var_t(self):
        return ([Fraction(0), Fraction(1)], [], [Fraction(1)])

    def var_s(self):
        return ([], [Fraction(1)], [Fraction(1)])

    def add(self, u, v):
        a1, b1, d1 = u
        a2, b2, d2 = v
        return self.norm(
            p_add(p_mul(a1, d2), p_mul(a2, d1)),
            p_add(p_mul(b1, d2), p_mul(b2, d1)),
            p_mul(d1, d2),
        )

    def sub(self, u, v):
        a1, b1, d1 = u
        a2, b2, d2 = v
        return self.norm(
            p_sub(p_mul(a1, d2), p_mul(a2, d1)),
            p_sub(p_mul(b1, d2), p_mul(b2, d1)),
            p_mul(d1, d2),
        )

    def mul(self, u, v):
        a1, b1, d1 = u
        a2, b2, d2 = v
        na = p_add(p_mul(a1, a2), p_mul(p_mul(b1, b2), self.f))
        nb = p_add(p_mul(a1, b2), p_mul(a2, b1))
        nd = p_mul(d1, d2)
        return self.norm(na, nb, nd)

    def inv(self, u):
        a, b, d = u
        denom = p_sub(p_mul(a, a), p_mul(p_mul(b, b), self.f))
        na = p_mul(d, a)
        nb = p_mul(d, [-c for c in b])
        return self.norm(na, nb, denom)

    def div(self, u, v):
        return self.mul(u, self.inv(v))

    def is_zero(self, u):
        return not u[0] and not u[1]


# ---------------------------------------------------------------------------
# Elliptic curve E_22 and axial QRT map F
# ---------------------------------------------------------------------------

def F_map(x, y):
    return (y, (Fraction(1) - x * y) / (Fraction(2) * x + y))


def psi_point(P):
    if P is None:
        return (Fraction(1), Fraction(1, 2))
    X, Y = P
    u = Fraction(6) * (Y - Fraction(11) * X - Fraction(528)) / (X * X + Fraction(1584))
    x = u + Fraction(1)
    w = X * u * u / Fraction(6) + Fraction(11) * u - Fraction(3)
    y = (w + Fraction(9) * x) / (Fraction(22) * x * x + Fraction(2))
    return (x, y)


def on_E22(P):
    if P is None:
        return True
    X, Y = P
    return Y * Y == X**3 - Fraction(209) * X**2 + Fraction(13200) * X - Fraction(243936)


def add_E22(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if y1 + y2 == 0:
            return None
        lam = (Fraction(3) * x1 * x1 - Fraction(418) * x1 + Fraction(13200)) / (Fraction(2) * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam + Fraction(209) - x1 - x2
    y3 = lam * (x1 - x3) - y1
    return (x3, y3)


def on_E22_mod(X, Y, p):
    return (Y * Y - (X**3 - 209 * X**2 + 13200 * X - 243936)) % p == 0


def add_E22_mod(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = ((3 * x1 * x1 - 418 * x1 + 13200) * pow(2 * y1, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (lam * lam + 209 - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


# ---------------------------------------------------------------------------
# Exact rational facet-and-foot engine for polytopes in R^d
# ---------------------------------------------------------------------------

def solve_linear(A, b):
    n = len(b)
    M = [list(row) + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= fac * M[col][j]
    return tuple(M[i][n] for i in range(n))


def pedal_step(verts):
    d = len(verts[0])
    normals = set()
    ones = [Fraction(1)] * d
    for comb in combinations(verts, d):
        h = solve_linear(comb, ones)
        if h is None:
            continue
        if all(sum(h[i] * v[i] for i in range(d)) <= 1 for v in verts):
            normals.add(h)
    feet = set()
    for h in normals:
        n2 = sum(c * c for c in h)
        feet.add(tuple(c / n2 for c in h))
    return sorted(feet)


def scale_pts(pts, lam):
    return sorted(tuple(c * lam for c in v) for v in pts)


def is_positive_homothety(pts_a, pts_b):
    if len(pts_a) != len(pts_b):
        return False
    # Match largest-norm vertex or test ratio of max coordinate norm
    max_a = max(sum(c * c for c in v) for v in pts_a)
    max_b = max(sum(c * c for c in v) for v in pts_b)
    if max_a == 0 or max_b == 0:
        return False
    # Check candidate positive ratio lam such that lam^2 = max_b / max_a
    # Find a nonzero coordinate ratio from first vertex with nonzero entry
    for va in pts_a:
        for vb in pts_b:
            lam = None
            ok = True
            for ca, cb in zip(va, vb):
                if ca == 0 and cb == 0:
                    continue
                if ca == 0 or cb == 0:
                    ok = False
                    break
                r = cb / ca
                if r <= 0:
                    ok = False
                    break
                if lam is None:
                    lam = r
                elif lam != r:
                    ok = False
                    break
            if ok and lam is not None:
                if scale_pts(pts_a, lam) == sorted(pts_b):
                    return True
    return False


# ---------------------------------------------------------------------------
# Main audit suite
# ---------------------------------------------------------------------------

def run_audit():
    audit = AuditTracker()

    # ===== PART 1: Theorem 1 — Global Birational Isomorphism & Translation Law =====
    E22 = QuadFunctionField([Fraction(-243936), Fraction(13200), Fraction(-209), Fraction(1)])
    X = E22.var_t()
    Y = E22.var_s()

    def psi_ff(Xe, Ye):
        denom = E22.add(E22.mul(Xe, Xe), E22.const(1584))
        u = E22.div(
            E22.mul(E22.const(6), E22.sub(E22.sub(Ye, E22.mul(E22.const(11), Xe)), E22.const(528))),
            denom,
        )
        x = E22.add(u, E22.const(1))
        w = E22.sub(
            E22.add(E22.div(E22.mul(Xe, E22.mul(u, u)), E22.const(6)), E22.mul(E22.const(11), u)),
            E22.const(3),
        )
        y = E22.div(
            E22.add(w, E22.mul(E22.const(9), x)),
            E22.add(E22.mul(E22.const(22), E22.mul(x, x)), E22.const(2)),
        )
        return x, y

    x_ff, y_ff = psi_ff(X, Y)
    xy_ff = E22.mul(x_ff, y_ff)
    xpy_ff = E22.add(x_ff, y_ff)
    Q_val = E22.add(
        E22.sub(
            E22.add(E22.mul(E22.const(22), E22.mul(xy_ff, xy_ff)), E22.mul(E22.const(2), E22.mul(xpy_ff, xpy_ff))),
            E22.mul(E22.const(22), xy_ff),
        ),
        E22.const(1),
    )
    audit.check("T1.1 Q_22(psi(X,Y)) == 0 in Q(E_22)", E22.is_zero(Q_val))

    # Left inverse: phi(psi(X,Y)) == (X,Y) in Q(E_22)
    u2 = E22.sub(x_ff, E22.const(1))
    w2 = E22.sub(
        E22.mul(E22.add(E22.mul(E22.const(22), E22.mul(x_ff, x_ff)), E22.const(2)), y_ff),
        E22.mul(E22.const(9), x_ff),
    )
    X2 = E22.div(E22.sub(E22.mul(E22.const(6), E22.add(w2, E22.const(3))), E22.mul(E22.const(66), u2)), E22.mul(u2, u2))
    Y2 = E22.mul(
        E22.const(3),
        E22.add(
            E22.add(
                E22.mul(E22.const(2), E22.mul(E22.add(E22.div(E22.mul(X2, X2), E22.const(36)), E22.const(44)), u2)),
                E22.div(E22.mul(E22.const(66), X2), E22.const(18)),
            ),
            E22.const(176),
        ),
    )
    audit.check(
        "T1.2 phi(psi(X,Y)) == (X,Y) in Q(E_22)",
        E22.is_zero(E22.sub(X2, X)) and E22.is_zero(E22.sub(Y2, Y)),
    )

    # Right inverse: psi(phi(x,y)) == (x,y) in Q(C_22) where w^2 = -44*x^4 + 55*x^2 - 2
    C22 = QuadFunctionField([Fraction(-2), Fraction(0), Fraction(55), Fraction(0), Fraction(-44)])
    xc = C22.var_t()
    wc = C22.var_s()
    yc = C22.div(
        C22.add(wc, C22.mul(C22.const(9), xc)),
        C22.add(C22.mul(C22.const(22), C22.mul(xc, xc)), C22.const(2)),
    )
    uc = C22.sub(xc, C22.const(1))
    Xc = C22.div(C22.sub(C22.mul(C22.const(6), C22.add(wc, C22.const(3))), C22.mul(C22.const(66), uc)), C22.mul(uc, uc))
    Yc = C22.mul(
        C22.const(3),
        C22.add(
            C22.add(
                C22.mul(C22.const(2), C22.mul(C22.add(C22.div(C22.mul(Xc, Xc), C22.const(36)), C22.const(44)), uc)),
                C22.div(C22.mul(C22.const(66), Xc), C22.const(18)),
            ),
            C22.const(176),
        ),
    )
    den_c = C22.add(C22.mul(Xc, Xc), C22.const(1584))
    uc2 = C22.div(
        C22.mul(C22.const(6), C22.sub(C22.sub(Yc, C22.mul(C22.const(11), Xc)), C22.const(528))),
        den_c,
    )
    xc2 = C22.add(uc2, C22.const(1))
    wc2 = C22.sub(
        C22.add(C22.div(C22.mul(Xc, C22.mul(uc2, uc2)), C22.const(6)), C22.mul(C22.const(11), uc2)),
        C22.const(3),
    )
    yc2 = C22.div(
        C22.add(wc2, C22.mul(C22.const(9), xc2)),
        C22.add(C22.mul(C22.const(22), C22.mul(xc2, xc2)), C22.const(2)),
    )
    audit.check(
        "T1.3 psi(phi(x,y)) == (x,y) in Q(C_22)",
        C22.is_zero(C22.sub(xc2, xc)) and C22.is_zero(C22.sub(yc2, yc)),
    )

    # Global translation law: F(psi(X,Y)) == psi((X,Y) + T) in Q(E_22)
    def translate_ff(Tx, Ty):
        lam = E22.div(E22.sub(Y, E22.const(Ty)), E22.sub(X, E22.const(Tx)))
        Xp = E22.sub(E22.sub(E22.add(E22.mul(lam, lam), E22.const(209)), X), E22.const(Tx))
        Yp = E22.sub(E22.mul(lam, E22.sub(E22.const(Tx), Xp)), E22.const(Ty))
        return Xp, Yp

    Xp, Yp = translate_ff(132, 396)
    xp_ff, yp_ff = psi_ff(Xp, Yp)
    Fx_ff = y_ff
    Fy_ff = E22.div(E22.sub(E22.const(1), E22.mul(x_ff, y_ff)), E22.add(E22.mul(E22.const(2), x_ff), y_ff))
    audit.check(
        "T1.4 F(psi(P)) == psi(P + T) identically in Q(E_22)",
        E22.is_zero(E22.sub(Fx_ff, xp_ff)) and E22.is_zero(E22.sub(Fy_ff, yp_ff)),
    )

    # NEGATIVE_CONTROL 1: Falsified translation T' = -T = (132, -396) must fail
    Xp_bad, Yp_bad = translate_ff(132, -396)
    xp_bad, yp_bad = psi_ff(Xp_bad, Yp_bad)
    audit.negative_control(
        "NC1 F(psi(P)) != psi(P - T) in Q(E_22)",
        not (E22.is_zero(E22.sub(Fx_ff, xp_bad)) and E22.is_zero(E22.sub(Fy_ff, yp_bad))),
        "reversed translation sign rejected",
    )

    # Exceptional points check
    T = (Fraction(132), Fraction(396))
    neg_T = (Fraction(132), Fraction(-396))
    two_T = add_E22(T, T)
    P2 = (Fraction(330), Fraction(4158))
    exc_ok = (
        F_map(*psi_point(None)) == psi_point(T)
        and F_map(*psi_point(neg_T)) == psi_point(None)
        and F_map(*psi_point(T)) == psi_point(two_T)
        and psi_point(P2) == (Fraction(1), Fraction(1, 4))
        and F_map(*psi_point(P2)) == psi_point(add_E22(P2, T))
    )
    audit.check("T1.5 All 4 exceptional points (O, -T, T, (330,4158)) verified", exc_ok)

    # Direct orbit check 0 <= k <= 12
    P0 = (Fraction(429, 4), Fraction(-297, 8))
    cur_E = P0
    cur_C = (Fraction(1, 5), Fraction(1, 2))
    orb_ok = True
    for _ in range(13):
        if psi_point(cur_E) != cur_C or not on_E22(cur_E):
            orb_ok = False
            break
        cur_E = add_E22(cur_E, T)
        cur_C = F_map(*cur_C)
    audit.check("T1.6 Exact orbit match F^k(1/5,1/2) == psi(P0+kT) for 0<=k<=12", orb_ok)

    # ===== PART 2: Theorem 2 — Unconditional Non-Regularity of V(3,-2,3) =====
    a2, a4, a6 = -209, 13200, -243936
    b2, b4, b6, b8 = 4 * a2, 2 * a4, 4 * a6, 4 * a2 * a6 - a4 * a4
    Delta = -b2 * b2 * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6
    audit.check(
        "T2.1 Exact discriminant Delta(E_22) = 2^11 * 3^10 * 11^3",
        Delta == (2**11) * (3**10) * (11**3) == 160960960512,
        f"Delta={Delta}",
    )

    T2 = add_E22(T, T)
    T3 = add_E22(T2, T)
    T4 = add_E22(T3, T)
    T5 = add_E22(T4, T)
    audit.check(
        "T2.2 Nagell-Lutz witness: 5T = (2684/25, -5148/125) non-integral => ord(T)=inf",
        on_E22(T5) and T5 == (Fraction(2684, 25), Fraction(-5148, 125)) and T5[0].denominator != 1,
    )

    for p, exp_size, exp_ord in ((7, 12, 6), (13, 20, 10)):
        good = (Delta % p != 0)
        pts = [None] + [(x, y) for x in range(p) for y in range(p) if on_E22_mod(x, y, p)]
        T_m = (132 % p, 396 % p)
        P0_m = ((429 * pow(4, -1, p)) % p, (-297 * pow(8, -1, p)) % p)
        cur_m = T_m
        ord_T = 1
        sub = {None, T_m}
        while cur_m is not None:
            cur_m = add_E22_mod(cur_m, T_m, p)
            ord_T += 1
            sub.add(cur_m)
        coset = set()
        cur_m = P0_m
        for _ in range(ord_T):
            coset.add(cur_m)
            cur_m = add_E22_mod(cur_m, T_m, p)
        audit.check(
            f"T2.3 Good reduction mod {p}: |E|={exp_size}, ord(T)={exp_ord}, O not in P0+<T>",
            good and len(pts) == exp_size and ord_T == exp_ord and (None not in coset),
            f"P0_mod={P0_m}",
        )

    # ===== PART 3: Theorem 3 — General m-Factor Polar Duality & Sharp Bounds =====
    A_tet = [
        (Fraction(2), Fraction(2), Fraction(2)),
        (Fraction(2), Fraction(-2), Fraction(-2)),
        (Fraction(-2), Fraction(2), Fraction(-2)),
        (Fraction(-2), Fraction(-2), Fraction(2)),
    ]
    J3 = [(Fraction(-3),), (Fraction(3),)]
    J5 = [(Fraction(-5),), (Fraction(5),)]

    K3 = sorted(a + b + c for a, b, c in product(A_tet, J3, J5))
    L3 = sorted(
        [a + (Fraction(0), Fraction(0)) for a in A_tet]
        + [(Fraction(0), Fraction(0), Fraction(0)) + b + (Fraction(0),) for b in J3]
        + [(Fraction(0), Fraction(0), Fraction(0), Fraction(0)) + c for c in J5]
    )

    r2s = [Fraction(4, 3), Fraction(9), Fraction(25)]
    R2s = [Fraction(12), Fraction(9), Fraction(25)]
    S_K3 = sum(R2 / (r2 * r2) for r2, R2 in zip(r2s, R2s))
    T_K3 = sum(R2s)
    sig_L3 = sum(Fraction(1) / r2 for r2 in r2s)
    tau_L3 = sum((R2 * R2) / r2 for r2, R2 in zip(r2s, R2s))
    cs_bound_3 = Fraction(1) / (sum(R2 / r2 for r2, R2 in zip(r2s, R2s)) ** 2)

    K3_2 = pedal_step(pedal_step(K3))
    K3_4 = pedal_step(pedal_step(K3_2))
    lam_K3 = Fraction(1) / (S_K3 * T_K3)
    audit.check(
        "T3.1 3-factor 5D product D^4(K3) = (450/142853) K3 < 1/121",
        lam_K3 == Fraction(450, 142853)
        and K3_4 == scale_pts(K3, lam_K3)
        and lam_K3 < cs_bound_3
        and not is_positive_homothety(K3, K3_2),
        f"lam={lam_K3}, cs_bound={cs_bound_3}",
    )

    L3_2 = pedal_step(pedal_step(L3))
    L3_4 = pedal_step(pedal_step(L3_2))
    lam_L3 = Fraction(1) / (sig_L3 * tau_L3)
    audit.check(
        "T3.2 3-factor 5D free sum D^4(L3) = (450/57581) L3 < 1/121",
        lam_L3 == Fraction(450, 57581)
        and L3_4 == scale_pts(L3, lam_L3)
        and lam_L3 < cs_bound_3
        and not is_positive_homothety(L3, L3_2),
        f"lam={lam_L3}, cs_bound={cs_bound_3}",
    )

    # Non-box 5D 2-step product saturation witness: 16-cell C4 x [-1,1] (r1=r2=1, R1=2 != R2=1)
    C4 = []
    for i in range(4):
        for s in (Fraction(-2), Fraction(2)):
            v = [Fraction(0)] * 4
            v[i] = s
            C4.append(tuple(v))
    J1 = [(Fraction(-1),), (Fraction(1),)]
    P5 = sorted(a + b for a, b in product(C4, J1))
    P5_2 = pedal_step(pedal_step(P5))
    audit.check(
        "T3.3 Non-box 5D 2-step saturation: D^2(C4 x [-1,1]) = (1/5)(C4 x [-1,1])",
        P5_2 == scale_pts(P5, Fraction(1, 5)),
        "r1=r2=1 => Cauchy-Schwarz equality 1/25 at step 4",
    )

    # 3D dual pair: D2 (+) [-2,2] (R1=R2=2 => 2-step 1/3) vs D2 x [-2,2] (r1^2=2 != r2^2=4 => 4-step 1/10)
    D2 = [
        (Fraction(2), Fraction(0)),
        (Fraction(-2), Fraction(0)),
        (Fraction(0), Fraction(2)),
        (Fraction(0), Fraction(-2)),
    ]
    J2 = [(Fraction(-2),), (Fraction(2),)]
    oct_L = sorted([a + (Fraction(0),) for a in D2] + [(Fraction(0), Fraction(0)) + b for b in J2])
    oct_L2 = pedal_step(pedal_step(oct_L))
    audit.check(
        "T3.4 3D free-sum 2-step saturation: D^2(D2 (+) [-2,2]) = (1/3)(D2 (+) [-2,2])",
        oct_L2 == scale_pts(oct_L, Fraction(1, 3)),
        "R1=R2=2 => Cauchy-Schwarz equality 1/9 at step 4",
    )

    prism_K = sorted(a + b for a, b in product(D2, J2))
    prism_K2 = pedal_step(pedal_step(prism_K))
    prism_K4 = pedal_step(pedal_step(prism_K2))
    audit.check(
        "T3.5 3D product D^4(D2 x [-2,2]) = (1/10)(D2 x [-2,2]) < 1/9",
        prism_K4 == scale_pts(prism_K, Fraction(1, 10)) and Fraction(1, 10) < Fraction(1, 9),
    )

    # NEGATIVE_CONTROL 2: Non-concentric Hanner bipyramid ([-1,1]x[-2,2]) (+) [-3,3] fails 4-step homothety
    H_verts = sorted([
        (Fraction(-1), Fraction(-2), Fraction(0)),
        (Fraction(-1), Fraction(2), Fraction(0)),
        (Fraction(1), Fraction(-2), Fraction(0)),
        (Fraction(1), Fraction(2), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(-3)),
        (Fraction(0), Fraction(0), Fraction(3)),
    ])
    H_4 = pedal_step(pedal_step(pedal_step(pedal_step(H_verts))))
    audit.negative_control(
        "NC2 Non-concentric Hanner bipyramid fails 4-step homothety",
        len(H_verts) == 6 and len(H_4) == 8 and not is_positive_homothety(H_verts, H_4),
        f"|V(H)|={len(H_verts)}, |V(D^4(H))|={len(H_4)}",
    )

    # NEGATIVE_CONTROL 3: Unequal-inradius product D2 x [-2,2] fails 2-step homothety
    audit.negative_control(
        "NC3 Unequal-inradius product D2 x [-2,2] fails 2-step homothety",
        not is_positive_homothety(prism_K, prism_K2),
        "r1^2=2 != r2^2=4",
    )

    print(
        f"PEDAL_POLYTOPE_REPLAY_PASS "
        f"passed={audit.passed} failures={audit.failed} "
        f"negative_control={audit.negative_control_passed}/{audit.negative_control_total}"
    )
    if audit.failed != 0:
        sys.exit(1)


if __name__ == "__main__":
    run_audit()
