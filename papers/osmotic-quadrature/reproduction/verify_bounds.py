# Pure-rational verification for two-sided quadrature bounds on ideal-solution
# osmotic pressure and Kirchhoff isochore extremum domain conditions.
# 5-gate pure fractions.Fraction check: zero floats, zero assert, zero /, zero eval/exec.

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
        fail(label + " strict gt failed")


def check_ge(a, b, label):
    if not (a >= b):
        fail(label + " ge failed")


def gate1_ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    floats = 0
    asserts = 0
    divs = 0
    evals = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                if node.func.id == "float":
                    floats += 1
                else:
                    evals += 1
    if floats != 0 or asserts != 0 or divs != 0 or evals != 0:
        fail("AST audit failed")


def gate2_hundred_rational_gap_identities():
    # Verify all four exact monomial gap identities and strict ordering
    # across 100 distinct rational inputs x = k / 101 for k = 1..100.
    count = 0
    for k in range(1, 101):
        x = Fraction(k, 101)
        x2 = x * x
        x3 = x2 * x
        x5 = x3 * x2
        omx = Fraction(1) - x
        tmx = Fraction(2) - x
        qden = Fraction(6) - Fraction(6) * x + x2

        L1 = fdiv(Fraction(2) * x, tmx)
        L2 = fdiv(Fraction(3) * x * tmx, qden)
        U2 = fdiv(x * (Fraction(12) - Fraction(12) * x + x2), Fraction(6) * omx * tmx)
        U1 = fdiv(x * tmx, Fraction(2) * omx)
        morse = fdiv(x, omx)

        check_eq(U1 - L1, fdiv(x3, Fraction(2) * omx * tmx), "gap_U1_L1")
        check_eq(U1 - U2, fdiv(x3, Fraction(3) * omx * tmx), "gap_U1_U2")
        check_eq(L2 - L1, fdiv(x3, tmx * qden), "gap_L2_L1")
        check_eq(U2 - L2, fdiv(x5, Fraction(6) * omx * tmx * qden), "gap_U2_L2")

        check_gt(L1, x, "L1_gt_x")
        check_gt(L2, L1, "L2_gt_L1")
        check_gt(U2, L2, "U2_gt_L2")
        check_gt(U1, U2, "U1_gt_U2")
        check_gt(morse, U1, "morse_gt_U1")
        count += 1
    check_eq(count, 100, "hundred_inputs_count")
    return count


def gate3_equimolar_and_twenty_percent_witnesses():
    # x = 1/2
    x = Fraction(1, 2)
    L2_h = fdiv(Fraction(3) * x * (Fraction(2) - x), Fraction(6) - Fraction(6) * x + x * x)
    U2_h = fdiv(x * (Fraction(12) - Fraction(12) * x + x * x), Fraction(6) * (Fraction(1) - x) * (Fraction(2) - x))
    check_eq(L2_h, Fraction(9, 13), "L2_half")
    check_eq(U2_h, Fraction(25, 36), "U2_half")
    check_eq(U2_h - L2_h, Fraction(1, 468), "gap_half")
    check_eq(fdiv(L2_h, x) - Fraction(1), Fraction(5, 13), "rel_err_lo_half")
    check_eq(fdiv(U2_h, x) - Fraction(1), Fraction(7, 18), "rel_err_hi_half")

    # x = 1/3 (also appears in ice/enthalpy bounds: 15/37 < ln(3/2) < 73/180)
    x3 = Fraction(1, 3)
    L2_3 = fdiv(Fraction(3) * x3 * (Fraction(2) - x3), Fraction(6) - Fraction(6) * x3 + x3 * x3)
    U2_3 = fdiv(x3 * (Fraction(12) - Fraction(12) * x3 + x3 * x3), Fraction(6) * (Fraction(1) - x3) * (Fraction(2) - x3))
    check_eq(L2_3, Fraction(15, 37), "L2_third")
    check_eq(U2_3, Fraction(73, 180), "U2_third")
    check_eq(U2_3 - L2_3, Fraction(1, 6660), "gap_third")

    # x = 1/5
    x5 = Fraction(1, 5)
    L2_5 = fdiv(Fraction(3) * x5 * (Fraction(2) - x5), Fraction(6) - Fraction(6) * x5 + x5 * x5)
    U2_5 = fdiv(x5 * (Fraction(12) - Fraction(12) * x5 + x5 * x5), Fraction(6) * (Fraction(1) - x5) * (Fraction(2) - x5))
    check_eq(L2_5, Fraction(27, 121), "L2_fifth")
    check_eq(U2_5, Fraction(241, 1080), "U2_fifth")
    check_eq(fdiv(L2_5, x5) - Fraction(1), Fraction(14, 121), "rel_err_lo_fifth")
    check_eq(fdiv(U2_5, x5) - Fraction(1), Fraction(25, 216), "rel_err_hi_fifth")


def gate4_u_polynomial_factorization():
    # Verify (1 + 10u + u^2)(1 + 4u + u^2) - 18u(1 + u)^2 == (1 - u)^4
    for num in range(1, 20):
        u = Fraction(num, 20)
        lhs = (Fraction(1) + Fraction(10) * u + u * u) * (Fraction(1) + Fraction(4) * u + u * u) - Fraction(18) * u * (Fraction(1) + u) * (Fraction(1) + u)
        om = Fraction(1) - u
        rhs = om * om * om * om
        check_eq(lhs, rhs, "u_poly_factor")


def gate5_kirchhoff_extremum_domain():
    # Case A: Interior extremum (T* > 0 and T* in (T_min, T_max))
    T0, dH0, dCp = Fraction(300), Fraction(1000), Fraction(50)
    T_star_A = T0 - fdiv(dH0, dCp)
    check_eq(T_star_A, Fraction(280), "T_star_A")
    check_gt(T_star_A, Fraction(0), "T_star_A_pos")
    T_min, T_max = Fraction(250), Fraction(350)
    check_gt(T_star_A, T_min, "T_star_A_in_lo")
    check_gt(T_max, T_star_A, "T_star_A_in_hi")
    # Derivative dH(T) = dH0 + dCp*(T - T0) changes sign across T_star_A
    check_gt(Fraction(0), dH0 + dCp * (Fraction(260) - T0), "dH_below_star_neg")
    check_gt(dH0 + dCp * (Fraction(300) - T0), Fraction(0), "dH_above_star_pos")

    # Case B: Non-positive T* <= 0 (monotone on [250, 350])
    T_star_B = Fraction(300) - fdiv(Fraction(20000), Fraction(50))
    check_eq(T_star_B, Fraction(-100), "T_star_B_neg")
    check_gt(Fraction(0), T_star_B, "T_star_B_le_0")
    check_gt(Fraction(20000) + Fraction(50) * (T_min - Fraction(300)), Fraction(0), "monotone_B_pos")

    # Case C: Positive T* outside [250, 350] (monotone on [250, 350])
    T_star_C = Fraction(300) - fdiv(Fraction(-5000), Fraction(50))
    check_eq(T_star_C, Fraction(400), "T_star_C_outside")
    check_gt(T_star_C, T_max, "T_star_C_gt_Tmax")
    check_gt(Fraction(0), Fraction(-5000) + Fraction(50) * (T_max - Fraction(300)), "monotone_C_neg")

    # Envelope gap identity B(tau) - A(tau) == (tau - 1)^3 / (2 * tau^2)
    for tau in [Fraction(1, 2), Fraction(3, 4), Fraction(3, 2), Fraction(2)]:
        tm1 = tau - Fraction(1)
        A = fdiv(tm1 * tm1, Fraction(2) * tau * tau)
        B = fdiv(tm1 * tm1, Fraction(2) * tau)
        check_eq(B - A, fdiv(tm1 * tm1 * tm1, Fraction(2) * tau * tau), "kirchhoff_env_gap")


def main():
    gate1_ast_self_audit()
    n = gate2_hundred_rational_gap_identities()
    gate3_equimolar_and_twenty_percent_witnesses()
    gate4_u_polynomial_factorization()
    gate5_kirchhoff_extremum_domain()
    print("ALL 5 GATES PASSED (exact rational arithmetic; rational_inputs=" + str(n) + ")")


if __name__ == "__main__":
    main()
