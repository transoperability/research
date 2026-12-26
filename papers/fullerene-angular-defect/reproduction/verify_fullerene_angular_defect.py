# Exact Rational Verifier: Fullerene Angular-Defect Variance and Stone-Wales Step Laws
# Standard library only (Python 3.9+); zero float, zero assert, zero division operator, zero eval/exec.

import ast
from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def self_audit_ast():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    float_type_name = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            fail("assert statement is forbidden")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            fail("division operator is forbidden")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == float_type_name:
            fail("floating-point literal is forbidden")
        if isinstance(node, ast.Name) and node.id in (float_type_name, "eval", "exec"):
            fail("forbidden builtin name: " + node.id)


def gate1_euler_and_bond_partition():
    # Positive controls across canonical fullerene families
    cases = [
        ("C20_Ih", 0, 30),
        ("C24_D6d", 2, 24),
        ("C60_IPR", 20, 0),
        ("C60_1SW", 20, 2),
        ("C70_IPR", 25, 0),
        ("C80_IPR", 30, 0),
        ("C240_IPR", 110, 0),
    ]
    for name, f6, e55 in cases:
        f5 = 12
        V = 20 + 2 * f6
        E = 30 + 3 * f6
        F = f5 + f6
        check(V - E + F == 2, "Euler identity failed in " + name)
        check(3 * V == 2 * E, "Cubic handshaking failed in " + name)
        check(5 * f5 + 6 * f6 == 2 * E, "Face-edge handshaking failed in " + name)
        e56 = 60 - 2 * e55
        e66 = 3 * f6 - 30 + e55
        check(e55 >= 0 and e56 >= 0 and e66 >= 0, "Negative edge count in " + name)
        check(e55 + e56 + e66 == E, "Edge partition sum mismatch in " + name)
        if e55 == 0:
            check(V >= 60 and f6 >= 20, "IPR bound violated in " + name)


def gate2_quadratic_incidence_identity():
    cages = [
        ("C20_Ih", 20, 0, 0, 0, 20, 30),
        ("C24_D6d", 24, 0, 0, 12, 12, 24),
        ("C60_IPR", 60, 0, 60, 0, 0, 0),
        ("C60_1SW", 60, 4, 52, 4, 0, 2),
        ("C70_IPR", 70, 10, 60, 0, 0, 0),
        ("C80_IPR", 80, 20, 60, 0, 0, 0),
        ("C240_IPR", 240, 180, 60, 0, 0, 0),
    ]
    for name, V, n0, n1, n2, n3, e55 in cages:
        check(n0 + n1 + n2 + n3 == V, "Vertex count sum mismatch in " + name)
        sum_p = n1 + 2 * n2 + 3 * n3
        check(sum_p == 60, "Pentagon incidence sum != 60 in " + name)
        check(n2 + 3 * n3 == 2 * e55, "Adjacent-pentagon incidence identity failed in " + name)
        sum_p2 = n1 + 4 * n2 + 9 * n3
        check(sum_p2 == 60 + 4 * e55, "Quadratic sum_p2 identity failed in " + name)
        check(Fraction(sum_p, 15) == Fraction(4, 1), "Discrete Gauss-Bonnet sum != 4pi in " + name)


def gate3_angular_defect_sos_variance():
    # S_kappa / pi^2 = (4/15) * (1 + e55/15 - 60/V)
    cages = [
        ("C20_Ih", 20, 0, 0, 0, 20, 30, Fraction(0, 1)),
        ("C24_D6d", 24, 0, 0, 12, 12, 24, Fraction(2, 75)),
        ("C60_IPR", 60, 0, 60, 0, 0, 0, Fraction(0, 1)),
        ("C60_1SW", 60, 4, 52, 4, 0, 2, Fraction(8, 225)),
        ("C70_IPR", 70, 10, 60, 0, 0, 0, Fraction(4, 105)),
        ("C80_IPR", 80, 20, 60, 0, 0, 0, Fraction(1, 15)),
        ("C240_IPR", 240, 180, 60, 0, 0, 0, Fraction(1, 5)),
    ]
    for name, V, n0, n1, n2, n3, e55, expected_s_over_pi2 in cages:
        i_kappa = Fraction(60 + 4 * e55, 225)
        i_kappa_alt = Fraction(4, 15) * (Fraction(1, 1) + Fraction(e55, 15))
        check(i_kappa == i_kappa_alt, "I_kappa identity failed in " + name)
        mean_k = Fraction(4, V)
        s_direct = (
            n0 * (Fraction(0, 1) - mean_k) ** 2
            + n1 * (Fraction(1, 15) - mean_k) ** 2
            + n2 * (Fraction(2, 15) - mean_k) ** 2
            + n3 * (Fraction(3, 15) - mean_k) ** 2
        )
        s_closed = Fraction(4, 15) * (Fraction(1, 1) + Fraction(e55, 15) - Fraction(60, V))
        check(s_direct == s_closed, "Closed-form S_kappa mismatch in " + name)
        check(s_closed == expected_s_over_pi2, "Expected S_kappa value mismatch in " + name)
        check(s_closed >= Fraction(0, 1), "Non-negativity violated in " + name)


def gate4_zero_variance_and_parity_obstruction():
    # Counterexample / obstruction check: p=2 at V=30 fails 5-cycle alternation parity
    valid_uniform = []
    for p in (1, 2, 3):
        check(60 % p == 0, "60 divisibility check failed")
        if p == 2:
            pentagon_len = 5
            check(pentagon_len % 2 == 1, "Odd pentagon cycle parity obstruction failed")
        else:
            valid_uniform.append((p, int(Fraction(60, p))))
    check(valid_uniform == [(1, 60), (3, 20)], "Uniform defect classification failed")
    # Counterexample check: V > 60 IPR must have strictly positive S_kappa
    for V in (70, 72, 74, 80, 90, 240):
        s_ipr = Fraction(4, 15) * (Fraction(1, 1) - Fraction(60, V))
        check(s_ipr > Fraction(0, 1), "Positive variance failed for IPR V > 60")


def gate5_stone_wales_step_law():
    patches = [
        (6, 6, 5, 5, 0),
        (6, 6, 6, 6, 4),
        (6, 5, 5, 6, 4),
        (5, 5, 6, 6, 8),
        (7, 7, 5, 5, -4),
    ]
    for rA, rB, rC, rD, expected_ds2 in patches:
        before = [rA, rB, rC, rD]
        after = [rA - 1, rB - 1, rC + 1, rD + 1]
        check(sum(before) == sum(after), "SW face-degree sum not conserved")
        s2_before = sum((r - 6) ** 2 for r in before)
        s2_after = sum((r - 6) ** 2 for r in after)
        ds2 = 4 + 2 * ((rC + rD) - (rA + rB))
        check(s2_after - s2_before == ds2, "SW delta_S2 formula mismatch")
        check(ds2 == expected_ds2, "SW delta_S2 value mismatch")

    preserving = []
    for rA in (5, 6):
        for rB in (5, 6):
            for rC in (5, 6):
                for rD in (5, 6):
                    after = (rA - 1, rB - 1, rC + 1, rD + 1)
                    if all(r in (5, 6) for r in after):
                        preserving.append((rA, rB, rC, rD))
    check(preserving == [(6, 6, 5, 5)], "Unique pyracylene criterion failed")


def gate6_unified_rotation_variance_connection():
    # Direct link: Delta S_kappa / pi^2 = (4/225) * Delta e_55 = (4/225) * ((pA+pB)-(pC+pD))
    rotations = [
        (60, 0, 1, 1, 0, 0, 2, Fraction(8, 225)),
        (60, 2, 0, 0, 1, 1, -2, Fraction(-8, 225)),
        (70, 0, 1, 0, 0, 0, 1, Fraction(4, 225)),
        (80, 2, 1, 0, 1, 0, 0, Fraction(0, 1)),
    ]
    for V, e55_before, pA, pB, pC, pD, exp_de55, exp_ds_over_pi2 in rotations:
        de55 = (pA + pB) - (pC + pD)
        check(de55 == exp_de55, "Delta e55 mismatch")
        e55_after = e55_before + de55
        s_before = Fraction(4, 15) * (Fraction(1, 1) + Fraction(e55_before, 15) - Fraction(60, V))
        s_after = Fraction(4, 15) * (Fraction(1, 1) + Fraction(e55_after, 15) - Fraction(60, V))
        ds_direct = s_after - s_before
        ds_formula = Fraction(4, 225) * de55
        check(ds_direct == ds_formula, "Unified rotation variance step mismatch")
        check(ds_formula == exp_ds_over_pi2, "Expected Delta S_kappa mismatch")
    # Sharpness check: per-vertex variance step on C60 1-SW
    per_vertex_c60_sw = Fraction(8, 225) * Fraction(1, 60)
    check(per_vertex_c60_sw == Fraction(2, 3375), "C60 per-vertex variance step mismatch")


def main():
    self_audit_ast()
    gate1_euler_and_bond_partition()
    gate2_quadratic_incidence_identity()
    gate3_angular_defect_sos_variance()
    gate4_zero_variance_and_parity_obstruction()
    gate5_stone_wales_step_law()
    gate6_unified_rotation_variance_connection()
    sys.stdout.write("ALL 6 GATES PASSED: FULLERENE ANGULAR-DEFECT VARIANCE AND SW STEP LAWS VERIFIED\n")


if __name__ == "__main__":
    main()
