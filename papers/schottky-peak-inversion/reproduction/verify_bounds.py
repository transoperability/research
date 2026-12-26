import ast
from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def fdiv(a, b):
    if b == 0:
        fail("zero denominator")
    return a * Fraction(b.denominator, b.numerator)


def check_eq(a, b, label):
    if a != b:
        fail(label + " mismatch")


def check_gt(a, b, label):
    if not (a > b):
        fail(label + " strict inequality failed")


def check_ge(a, b, label):
    if not (a >= b):
        fail(label + " non-strict inequality failed")


def exp_partial_sum(x, order):
    total = Fraction(1)
    term = Fraction(1)
    for k in range(1, order + 1):
        term = fdiv(term * x, Fraction(k))
        total = total + term
    return total


def gate1_schottky_height_inversion_100():
    # Verify exact g-free height identity and inversion 4*(1+h) = x^2 across 100 rational inputs
    for k in range(1, 101):
        x = Fraction(2) + fdiv(Fraction(k), Fraction(20))
        x2 = x * x
        h = fdiv(x2 - Fraction(4), Fraction(4))
        check_eq(Fraction(4) * (Fraction(1) + h), x2, "gate1_inv_x2")
        check_gt(h, Fraction(0), "gate1_h_pos")
        # Derivative identity d(ln g)/dx = x^2 / (x^2 - 4) > 0
        dlog_g = Fraction(1) + fdiv(Fraction(1), x - Fraction(2)) - fdiv(Fraction(1), x + Fraction(2))
        check_eq(dlog_g, fdiv(x2, x2 - Fraction(4)), "gate1_dlog_g")
        # Check g cancellation at E = exp(x) = g*(x+2)/(x-2)
        g = fdiv(Fraction(k + 1), Fraction(k + 2))
        E = g * fdiv(x + Fraction(2), x - Fraction(2))
        c_peak = fdiv(g * x2 * E, (E + g) * (E + g))
        check_eq(c_peak, h, "gate1_g_cancellation")
    # Integer witness x* = 3 -> h = 5/4 > 1
    check_eq(fdiv(Fraction(9) - Fraction(4), Fraction(4)), Fraction(5, 4), "gate1_x3_h")


def gate2_symmetric_sos_ceiling_100():
    for k in range(1, 101):
        x = fdiv(Fraction(k), Fraction(20))
        x2 = x * x
        den = (Fraction(8) + x2) * (Fraction(8) + x2)
        lhs = Fraction(1, 2) - fdiv(Fraction(16) * x2, den)
        rhs = fdiv((x2 - Fraction(8)) * (x2 - Fraction(8)), Fraction(2) * den)
        check_eq(lhs, rhs, "gate2_sos_id")
        check_ge(lhs, Fraction(0), "gate2_sos_ge0")


def gate3_rational_peak_bracket_g1():
    x_hi = Fraction(12, 5)
    check_gt(exp_partial_sum(x_hi, 8), Fraction(11), "gate3_xhi_cert")

    x_lo = Fraction(239, 100)
    x_lo_7 = x_lo * x_lo * x_lo * x_lo * x_lo * x_lo * x_lo
    tail_hi = fdiv(x_lo_7, Fraction(5040) * (Fraction(1) - fdiv(x_lo, Fraction(8))))
    u_exp6 = exp_partial_sum(x_lo, 6) + tail_hi
    check_gt(Fraction(439, 39), u_exp6, "gate3_xlo_cert")

    h_lo = fdiv(x_lo * x_lo - Fraction(4), Fraction(4))
    h_hi = fdiv(x_hi * x_hi - Fraction(4), Fraction(4))
    check_eq(h_lo, Fraction(17121, 40000), "gate3_hlo")
    check_eq(h_hi, Fraction(11, 25), "gate3_hhi")
    check_gt(h_hi, h_lo, "gate3_h_order")


def gate4_demagnetization_and_debye():
    for r, floor in [
        (Fraction(3, 4), Fraction(3, 5)),
        (Fraction(5, 12), Fraction(5, 13)),
        (Fraction(7, 24), Fraction(7, 25)),
    ]:
        check_eq(fdiv(r * r, Fraction(1) + r * r), floor * floor, "gate4_pythag_floor")
    # Debye n = 3 linear extrapolation overestimation (n - 2)/2 = 1/2
    check_eq(fdiv(Fraction(1, 2) - Fraction(1, 3), Fraction(1, 3)), Fraction(1, 2), "gate4_debye_50pct")


def gate5_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            fail("float literal found")
        if isinstance(node, ast.Assert):
            fail("assert statement found")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            fail("division operator found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                fail("forbidden call: " + node.func.id)


def main():
    gate1_schottky_height_inversion_100()
    gate2_symmetric_sos_ceiling_100()
    gate3_rational_peak_bracket_g1()
    gate4_demagnetization_and_debye()
    gate5_ast_hygiene()
    print("ALL 5 GATES PASSED (exact rational arithmetic; rational_inputs=100)")


if __name__ == "__main__":
    main()
