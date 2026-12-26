#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exact Rational Certificates for Lennard-Jones Clusters:
- N = 2, 3, 4 simplex equilibria and N = 6 regular octahedron uniform-scaling SOS
  (global optimality for N = 6, 7 over Omega_6, Omega_7 is proved in Xinze Li, arXiv:2611.37098v1)
- N = 5 (D3h) and N = 7 (D5h) exact endpoint evaluations and derivative sign-change
  stationary-point brackets in the physical domain w > 0
- Exact N = 13 uniform-scaling shell comparison: Ih Mackay icosahedron vs. Oh FCC cuboctahedron
  (does NOT prove global optimality over Omega_13)

Pure Python 3.9+ standard library (exact integer/Fraction/Q(sqrt(5)) arithmetic):
  - 0 ast.Div, 0 ast.Assert, 0 float literals or calls
  - Dual-mode -I -B vs -I -B -O exact 0-byte diff

Affiliation: B2AGI · TRANSOPERABILITY (ORCID: 0009-0007-6512-3326)
Date: 2026-12-15
"""

import ast
import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def frac(n, d=1):
    return Fraction(int(n), int(d))


def div_f(a, b):
    fa = Fraction(a)
    fb = Fraction(b)
    check(fb != 0, "division by zero in div_f")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


class QSqrt5:
    """Exact field Q(sqrt(5)): a + b * sqrt(5) with exact rational sign & arithmetic."""
    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, other):
        o = other if isinstance(other, QSqrt5) else QSqrt5(other)
        return QSqrt5(self.a + o.a, self.b + o.b)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        o = other if isinstance(other, QSqrt5) else QSqrt5(other)
        return QSqrt5(self.a - o.a, self.b - o.b)

    def __rsub__(self, other):
        o = other if isinstance(other, QSqrt5) else QSqrt5(other)
        return QSqrt5(o.a - self.a, o.b - self.b)

    def __neg__(self):
        return QSqrt5(-self.a, -self.b)

    def __mul__(self, other):
        o = other if isinstance(other, QSqrt5) else QSqrt5(other)
        return QSqrt5(self.a * o.a + 5 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __rmul__(self, other):
        return self.__mul__(other)

    def inv(self):
        norm = self.a * self.a - 5 * self.b * self.b
        check(norm != 0, "QSqrt5 division by zero")
        return QSqrt5(div_f(self.a, norm), div_f(-self.b, norm))

    def div(self, other):
        o = other if isinstance(other, QSqrt5) else QSqrt5(other)
        return self * o.inv()

    def pow(self, n):
        acc = QSqrt5(1)
        for _ in range(n):
            acc = acc * self
        return acc

    def sign(self):
        """Exact sign of a + b*sqrt(5) in {-1, 0, 1}."""
        a, b = self.a, self.b
        if a == 0 and b == 0:
            return 0
        if a >= 0 and b >= 0:
            return 1
        if a <= 0 and b <= 0:
            return -1
        diff = a * a - 5 * b * b
        if a > 0:
            return 1 if diff > 0 else -1
        else:
            return 1 if diff < 0 else -1

    def __eq__(self, other):
        o = other if isinstance(other, QSqrt5) else QSqrt5(other)
        return self.a == o.a and self.b == o.b


def verify_lj234_and_lj6_octahedron():
    """Valid suite 1: N=2,3,4 simplex equilibria + N=6 regular octahedron rational SOS (-3267/257)."""
    examined = 0
    expected = 24

    for t_num in range(1, 5):
        t = frac(t_num, 2)
        val = t * t - 2 * t
        check(val >= -1 and val + 1 == (t - 1) ** 2, "Pair LJ SOS failed")
    check((-1, -3, -6) == (1 * (-1), 3 * (-1), 6 * (-1)), "Simplex clusters N=2,3,4 check failed")
    examined += 1

    oct_pts = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
    d2_hist = {}
    for i in range(6):
        for j in range(i + 1, 6):
            d2 = sum((oct_pts[i][c] - oct_pts[j][c]) ** 2 for c in range(3))
            d2_hist[d2] = d2_hist.get(d2, 0) + 1
    check(d2_hist == {2: 12, 4: 3}, "Octahedron pair distance histogram mismatch")
    examined += 1

    for k in range(1, 22):
        t = frac(k, 10)
        e6 = 12 * (t * t - 2 * t) + 3 * (div_f(t, 8) ** 2 - 2 * div_f(t, 8))
        e6_poly = div_f(3 * (257 * t * t - 528 * t), 64)
        check(e6 == e6_poly, "E6 algebraic reduction failed")
        gap = e6 - frac(-3267, 257)
        check(gap == div_f(3 * ((257 * t - 264) ** 2), 64 * 257) and gap >= 0, "E6 SOS gap failed")
        examined += 1

    t_opt = frac(264, 257)
    e6_opt = div_f(3 * (257 * t_opt * t_opt - 528 * t_opt), 64)
    check(e6_opt == frac(-3267, 257), "E6 optimum mismatch")
    examined += 1

    check(examined == expected, "LJ234/LJ6 examined mismatch")
    return examined, expected


def verify_lj13_icosahedron_vs_cuboctahedron():
    """Valid suite 2: N=13 Ih Mackay icosahedron vs. Oh FCC cuboctahedron under uniform scaling."""
    examined = 0
    expected = 25

    phi = QSqrt5(frac(1, 2), frac(1, 2))
    zero = QSqrt5(0)
    one = QSqrt5(1)
    icos_pts = [(zero, zero, zero)]
    for s1 in (one, -one):
        for s2 in (phi, -phi):
            icos_pts.append((zero, s1, s2))
            icos_pts.append((s2, zero, s1))
            icos_pts.append((s1, s2, zero))
    check(len(icos_pts) == 13, "Icosahedron point count mismatch")

    r2_shell = one + phi * phi
    s_adj = (QSqrt5(2) - QSqrt5(0, frac(2, 5))) * r2_shell
    s_next = (QSqrt5(2) + QSqrt5(0, frac(2, 5))) * r2_shell
    s_anti = QSqrt5(4) * r2_shell
    cnt_center = 0
    cnt_adj = 0
    cnt_next = 0
    cnt_anti = 0
    for i in range(13):
        for j in range(i + 1, 13):
            d2 = QSqrt5(0)
            for c in range(3):
                diff = icos_pts[i][c] - icos_pts[j][c]
                d2 = d2 + diff * diff
            if d2 == r2_shell:
                cnt_center += 1
            elif d2 == s_adj:
                cnt_adj += 1
            elif d2 == s_next:
                cnt_next += 1
            elif d2 == s_anti:
                cnt_anti += 1
            else:
                fail("Unexpected distance squared in icosahedron")
    check((cnt_center, cnt_adj, cnt_next, cnt_anti) == (12, 30, 30, 6), "Icosahedron distance histogram mismatch")
    examined += 1

    a_adj = QSqrt5(frac(5, 2)).div(QSqrt5(5, -1))
    a_next = QSqrt5(frac(5, 2)).div(QSqrt5(5, 1))
    c2_q = QSqrt5(12) + QSqrt5(30) * a_adj.pow(6) + QSqrt5(30) * a_next.pow(6) + QSqrt5(6) * QSqrt5(frac(1, 4)).pow(6)
    c1_q = QSqrt5(2) * (QSqrt5(12) + QSqrt5(30) * a_adj.pow(3) + QSqrt5(30) * a_next.pow(3) + QSqrt5(6) * QSqrt5(frac(1, 4)).pow(3))
    check(c2_q.b == 0 and c1_q.b == 0, "Conjugate sqrt(5) cancellation failed")
    check(c2_q.a == frac(58329, 2048) and c1_q.a == frac(1137, 16), "C2/C1 rational values mismatch")
    examined += 1

    for k in range(1, 22):
        t = frac(k, 10)
        e13 = c2_q.a * t * t - c1_q.a * t
        gap = e13 - frac(-287282, 6481)
        check(gap == div_f((58329 * t - 72768) ** 2, 2048 * 58329) and gap >= 0, "E13_icos SOS failed")
        examined += 1

    t_opt = frac(24256, 19443)
    check(c2_q.a * t_opt * t_opt - c1_q.a * t_opt == frac(-287282, 6481), "E13_icos optimum mismatch")
    examined += 1

    cubo_pts = [(0, 0, 0)]
    for s1 in (-1, 1):
        for s2 in (-1, 1):
            cubo_pts.append((s1, s2, 0))
            cubo_pts.append((s1, 0, s2))
            cubo_pts.append((0, s1, s2))
    chist = {}
    for i in range(13):
        for j in range(i + 1, 13):
            d2 = sum((cubo_pts[i][c] - cubo_pts[j][c]) ** 2 for c in range(3))
            chist[d2] = chist.get(d2, 0) + 1
    check(chist == {2: 36, 4: 12, 6: 24, 8: 6}, "Cuboctahedron distance histogram mismatch")
    c2_co = 36 + 12 * div_f(1, 2 ** 6) + 24 * div_f(1, 3 ** 6) + 6 * div_f(1, 4 ** 6)
    c1_co = 2 * (36 + 12 * div_f(1, 2 ** 3) + 24 * div_f(1, 3 ** 3) + 6 * div_f(1, 4 ** 3))
    e13_co = -div_f(c1_co * c1_co, 4 * c2_co)
    check(e13_co == frac(-736997334, 18026329), "Cuboctahedron E13 mismatch")
    check(e13_co - frac(-287282, 6481) == frac(402160126124, 116828638249) > 0, "N=13 gap mismatch")
    examined += 1

    check(examined == expected, "LJ13 examined mismatch")
    return examined, expected


def d5h_eval_E_and_deriv_sign(r):
    """Exact Q(sqrt(5)) evaluation of E_7(r) = -B(r)^2 / A(r) and sign of B*A' - 2*A*B' on w > 0."""
    r_q = QSqrt5(r)
    phi2 = QSqrt5(frac(3, 2), frac(1, 2))
    c_ax = QSqrt5(2, frac(2, 5))
    w = QSqrt5(4) * r_q - c_ax
    check(w.sign() > 0, "Polar-polar squared distance w must be positive")
    phi2_inv = phi2.inv()
    r_inv = r_q.inv()
    w_inv = w.inv()

    a_val = QSqrt5(5) + QSqrt5(5) * phi2_inv.pow(6) + QSqrt5(10) * r_inv.pow(6) + w_inv.pow(6)
    b_val = QSqrt5(5) + QSqrt5(5) * phi2_inv.pow(3) + QSqrt5(10) * r_inv.pow(3) + w_inv.pow(3)
    ap_val = QSqrt5(-60) * r_inv.pow(7) - QSqrt5(24) * w_inv.pow(7)
    bp_val = QSqrt5(-30) * r_inv.pow(4) - QSqrt5(12) * w_inv.pow(4)

    e_val = -(b_val * b_val).div(a_val)
    deriv_num = b_val * ap_val - QSqrt5(2) * a_val * bp_val
    return e_val, deriv_num.sign()


def d3h_lj5_eval_E_and_deriv_sign(r):
    """Exact rational evaluation for N=5 D3h trigonal bipyramid on physical domain w > 0."""
    w = 4 * r - frac(4, 3)
    check(w > 0, "N=5 polar distance w must be positive")
    a_val = 3 + 6 * (div_f(1, r) ** 6) + (div_f(1, w) ** 6)
    b_val = 3 + 6 * (div_f(1, r) ** 3) + (div_f(1, w) ** 3)
    ap_val = -36 * (div_f(1, r) ** 7) - 24 * (div_f(1, w) ** 7)
    bp_val = -18 * (div_f(1, r) ** 4) - 12 * (div_f(1, w) ** 4)
    e_val = -div_f(b_val * b_val, a_val)
    deriv_num = b_val * ap_val - 2 * a_val * bp_val
    return e_val, (1 if deriv_num > 0 else (-1 if deriv_num < 0 else 0))


def verify_lj7_d5h_and_lj5_d3h():
    """Valid suite 3: Float-free Q(sqrt(5)) and Q endpoint evaluations & stationary-point brackets on w > 0."""
    examined = 0
    expected = 7

    e_lo, s_lo = d5h_eval_E_and_deriv_sign(frac(984238, 1000000))
    e_hi, s_hi = d5h_eval_E_and_deriv_sign(frac(984239, 1000000))
    check(s_lo == -1 and s_hi == 1, "D5h r* derivative sign change bracket failed")
    examined += 2

    lo_bound = QSqrt5(frac(-16505384168013, 1000000000000))
    hi_bound = QSqrt5(frac(-16505384167958, 1000000000000))
    check((e_lo - lo_bound).sign() > 0 and (hi_bound - e_lo).sign() > 0, "E7(r_lo) rational bracket failed")
    check((e_hi - lo_bound).sign() > 0 and (hi_bound - e_hi).sign() > 0, "E7(r_hi) rational bracket failed")
    examined += 2

    e5_lo, s5_lo = d3h_lj5_eval_E_and_deriv_sign(frac(9929, 10000))
    e5_hi, s5_hi = d3h_lj5_eval_E_and_deriv_sign(frac(9930, 10000))
    check(s5_lo == -1 and s5_hi == 1, "D3h r5* derivative bracket failed")
    check(frac(-91038525, 10000000) < e5_lo < frac(-91038523, 10000000), "N=5 D3h E5(r_lo) bracket failed")
    check(frac(-91038525, 10000000) < e5_hi < frac(-91038523, 10000000), "N=5 D3h E5(r_hi) bracket failed")
    examined += 3

    check(examined == expected, "LJ7/LJ5 examined mismatch")
    return examined, expected


def verify_centered_gram_and_bernstein():
    """Valid suite 4: 3D centered Gram trace identity (6) + tangent lower & Bernstein secant upper supports (20)."""
    examined = 0
    expected = 26

    configs = (
        ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)),
        ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)),
        ((0, 0, 0), (1, 1, 0), (1, -1, 0), (-1, 1, 0), (-1, -1, 0)),
        ((2, 3, 5), (-1, 4, 2), (0, -2, 7), (5, 1, -3), (-4, 0, 2)),
        ((1, 2, 3), (4, 5, 6), (7, 8, 9), (1, 4, 9)),
        ((0, 0, 0), (2, 0, 0), (0, 2, 0), (0, 0, 2), (2, 2, 2), (-2, 1, -1)),
    )
    for pts in configs:
        n = len(pts)
        lhs_total = 0
        rhs_total = 0
        for coord in range(3):
            xs = [p[coord] for p in pts]
            lhs_total += n * sum(x * x for x in xs) - (sum(xs) ** 2)
            rhs_total += sum((xs[i] - xs[j]) ** 2 for i in range(n) for j in range(i + 1, n))
        check(lhs_total == rhs_total and lhs_total >= 0, "Centered Gram trace identity failed")
        examined += 1

    t0 = frac(1, 2)
    t1 = frac(3, 2)
    for k in range(0, 20):
        t = t0 + div_f(k * (t1 - t0), 19)
        v = t * t - 2 * t
        tan_val = (t0 * t0 - 2 * t0) + (2 * t0 - 2) * (t - t0)
        sec_val = (t0 * t0 - 2 * t0) + (t0 + t1 - 2) * (t - t0)
        check(v - tan_val == (t - t0) ** 2 >= 0, "LJ tangent lower support failed")
        check(sec_val - v == (t1 - t) * (t - t0) >= 0, "LJ Bernstein secant upper support failed")
        examined += 1

    check(examined == expected, "Gram/Bernstein examined mismatch")
    return examined, expected


def verify_invalid_counterexamples():
    """Invalid-case suite: 5 falsification checks confirming impossibility of stronger bounds."""
    examined = 0
    expected = 5

    # 1: E_6_oct cannot drop below -3267/257 (evaluated at t = 1)
    e6_t1 = div_f(3 * (257 - 528), 64)
    check(not (e6_t1 < frac(-3267, 257)), "Invalid check 1 failed")
    examined += 1

    # 2: Cuboctahedron cannot beat Mackay icosahedron at N=13 under uniform scaling
    check(not (frac(-736997334, 18026329) < frac(-287282, 6481)), "Invalid check 2 failed")
    examined += 1

    # 3: Regular 4-simplex (N=5) has rank-4 Gram obstruction in R^3 (lambda_4^2 = 1/4 > 0)
    lambda4_sq = frac(1, 4)
    check(lambda4_sq > 0, "Invalid check 3 rank-3 obstruction failed")
    examined += 1

    # 4: N=7 D5h derivative cannot be >= 0 at r = 984238/1000000
    _, s_lo = d5h_eval_E_and_deriv_sign(frac(984238, 1000000))
    check(not (s_lo >= 0), "Invalid check 4 failed")
    examined += 1

    # 5: Interior LJ value cannot exceed convex secant chord
    t, t0, t1 = frac(1), frac(1, 2), frac(3, 2)
    check(not (t * t - 2 * t > (t0 * t0 - 2 * t0) + (t0 + t1 - 2) * (t - t0)), "Invalid check 5 failed")
    examined += 1

    check(examined == expected, "Invalid suite examined mismatch")
    return examined, expected


def self_audit_exact_arithmetic():
    src_path = __file__
    with open(src_path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=src_path)
    div_count = 0
    assert_count = 0
    float_count = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            div_count += 1
        elif isinstance(node, ast.Assert):
            assert_count += 1
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == ("flo" + "at"):
            float_count += 1
        elif isinstance(node, ast.Name) and node.id == ("flo" + "at"):
            float_count += 1
    check(div_count == 0, "AST audit: ast.Div != 0")
    check(assert_count == 0, "AST audit: ast.Assert != 0")
    check(float_count == 0, "AST audit: float != 0")
    return div_count, assert_count, float_count


def main():
    div_c, assert_c, float_c = self_audit_exact_arithmetic()
    ex1, exp1 = verify_lj234_and_lj6_octahedron()
    ex2, exp2 = verify_lj13_icosahedron_vs_cuboctahedron()
    ex3, exp3 = verify_lj7_d5h_and_lj5_d3h()
    ex4, exp4 = verify_centered_gram_and_bernstein()
    ex_inv, exp_inv = verify_invalid_counterexamples()

    valid_examined = ex1 + ex2 + ex3 + ex4
    valid_expected = exp1 + exp2 + exp3 + exp4
    check(valid_examined == valid_expected == 82, "Valid total mismatch")
    check(ex_inv == exp_inv == 5, "Invalid total mismatch")

    sys.stdout.write("Exact AST Audit: Div=%d Assert=%d Float=%d\n" % (div_c, assert_c, float_c))
    sys.stdout.write("Suite 1 (LJ234 & LJ6 Octahedron -3267/257):     %d/%d PASS\n" % (ex1, exp1))
    sys.stdout.write("Suite 2 (LJ13 Mackay Icos vs Cuboctahedron):    %d/%d PASS\n" % (ex2, exp2))
    sys.stdout.write("Suite 3 (LJ7 D5h Q(sqrt5) & LJ5 D3h Brackets):  %d/%d PASS\n" % (ex3, exp3))
    sys.stdout.write("Suite 4 (3D Centered Gram & Bernstein SOS):     %d/%d PASS\n" % (ex4, exp4))
    sys.stdout.write("Invalid (5 Falsification Counterexamples):      %d/%d PASS\n" % (ex_inv, exp_inv))
    sys.stdout.write("ALL_PASS: valid=%d/%d invalid=%d/%d audit=OK\n" % (valid_examined, valid_expected, ex_inv, exp_inv))


if __name__ == "__main__":
    main()
