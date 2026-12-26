# Pure-rational verification for denominator-weighted isotope mixing and Keeling plots:
# Denominator-isotope weighting, hyperbolic mixing bias, and Keeling-plot intercept overshoot.
from fractions import Fraction
import ast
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


def gate1_denominator_vs_total_concentration():
    # Two-isotope counterexample: C_A = C_B = C = 1, x = 1/2, R_A = 1, R_B = 2
    C_A = Fraction(1)
    C_B = Fraction(1)
    R_A = Fraction(1)
    R_B = Fraction(2)
    x = Fraction(1, 2)
    L_A = fdiv(C_A, Fraction(1) + R_A)
    L_B = fdiv(C_B, Fraction(1) + R_B)
    H_A = L_A * R_A
    H_B = L_B * R_B
    H_mix = (Fraction(1) - x) * H_A + x * H_B
    L_mix = (Fraction(1) - x) * L_A + x * L_B
    R_mix = fdiv(H_mix, L_mix)
    check_eq(L_A, Fraction(1, 2), "gate1_LA")
    check_eq(L_B, Fraction(1, 3), "gate1_LB")
    check_eq(R_mix, Fraction(7, 5), "gate1_R_mix_7_5")
    naive_R = (Fraction(1) - x) * R_A + x * R_B
    check_eq(naive_R, Fraction(3, 2), "gate1_naive_3_2")
    check_gt(naive_R, R_mix, "gate1_naive_gt_exact")

    # General check: exact delta_mix uses L_A, L_B, not C_A, C_B when R_A != R_B
    R_std = Fraction(1, 100)
    for CA in [Fraction(1), Fraction(2), Fraction(5, 2)]:
        for CB in [Fraction(1), Fraction(3), Fraction(7, 2)]:
            for RA in [Fraction(1, 2), Fraction(1)]:
                for RB in [Fraction(3, 2), Fraction(2)]:
                    for xv in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]:
                        la = fdiv(CA, Fraction(1) + RA)
                        lb = fdiv(CB, Fraction(1) + RB)
                        ha = la * RA
                        hb = lb * RB
                        rmix = fdiv((Fraction(1) - xv) * ha + xv * hb, (Fraction(1) - xv) * la + xv * lb)
                        dmix_from_R = fdiv(rmix, R_std) - Fraction(1)
                        dA = fdiv(RA, R_std) - Fraction(1)
                        dB = fdiv(RB, R_std) - Fraction(1)
                        dmix_from_L = fdiv((Fraction(1) - xv) * la * dA + xv * lb * dB, (Fraction(1) - xv) * la + xv * lb)
                        check_eq(dmix_from_R, dmix_from_L, "gate1_exact_L_weight")
                        dmix_from_C = fdiv((Fraction(1) - xv) * CA * dA + xv * CB * dB, (Fraction(1) - xv) * CA + xv * CB)
                        if dmix_from_C == dmix_from_L:
                            fail("gate1_total_C_should_differ_when_RA_ne_RB")


def gate2_common_cause_and_r1_degeneracy():
    # Verify delta_mix - delta_lin = B(x; r) * (delta_B - delta_A) and r=1 degeneracy
    for r in [Fraction(1, 3), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(4)]:
        L_A = Fraction(3)
        L_B = r * L_A
        dA = Fraction(-25)
        dB = Fraction(-5)
        for xv in [Fraction(0), Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5), Fraction(1)]:
            L_mix = (Fraction(1) - xv) * L_A + xv * L_B
            d_mix = fdiv((Fraction(1) - xv) * L_A * dA + xv * L_B * dB, L_mix)
            d_lin = (Fraction(1) - xv) * dA + xv * dB
            B = fdiv((r - Fraction(1)) * xv * (Fraction(1) - xv), Fraction(1) + (r - Fraction(1)) * xv)
            check_eq(d_mix - d_lin, B * (dB - dA), "gate2_bias_id")
            if r == Fraction(1):
                check_eq(B, Fraction(0), "gate2_r1_zero_bias")
                check_eq(L_mix, L_A, "gate2_r1_const_L")


def gate3_sos_ceiling_sqrt_r():
    # k = sqrt(r), r = k^2 over positive rationals (representing all real r > 0 via k = sqrt(r))
    ks = [Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(3, 2), Fraction(2), Fraction(5, 2), Fraction(3), Fraction(4)]
    xs = [Fraction(1, 10), Fraction(1, 5), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(9, 10)]
    for k in ks:
        r = k * k
        peak = fdiv(k - Fraction(1), k + Fraction(1))
        x_star = fdiv(Fraction(1), k + Fraction(1))
        B_star = fdiv((r - Fraction(1)) * x_star * (Fraction(1) - x_star), Fraction(1) + (r - Fraction(1)) * x_star)
        check_eq(B_star, peak, "gate3_peak_attain")
        for xv in xs:
            B = fdiv((r - Fraction(1)) * xv * (Fraction(1) - xv), Fraction(1) + (r - Fraction(1)) * xv)
            sq = ((k + Fraction(1)) * xv - Fraction(1)) * ((k + Fraction(1)) * xv - Fraction(1))
            rhs = fdiv((k - Fraction(1)) * sq, (k + Fraction(1)) * (Fraction(1) + (r - Fraction(1)) * xv))
            check_eq(peak - B, rhs, "gate3_sos_id")
            if k > Fraction(1):
                check_ge(peak - B, Fraction(0), "gate3_max_bound")
            else:
                check_ge(B - peak, Fraction(0), "gate3_min_bound")


def gate4_keeling_linearity_and_overshoot():
    # Test 404+ rational mixing & intercept cases across r > 1 and 0 < r < 1
    count = 0
    L_As = [Fraction(1), Fraction(2), Fraction(3, 2), Fraction(5, 3)]
    rs = [Fraction(1, 4), Fraction(1, 2), Fraction(2, 3), Fraction(3, 2), Fraction(2), Fraction(3), Fraction(5), Fraction(9)]
    xs = [Fraction(1, 10), Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(4, 5)]
    deltas = [(Fraction(-30), Fraction(-10)), (Fraction(-24), Fraction(-8))]
    for L_A in L_As:
        for r in rs:
            L_B = r * L_A
            for dA, dB in deltas:
                d_int = fdiv(L_B * dB - L_A * dA, L_B - L_A)
                slope = fdiv(L_A * L_B * (dB - dA), L_B - L_A)
                overshoot_rhs = fdiv(dB - dA, r - Fraction(1))
                check_eq(d_int - dB, overshoot_rhs, "gate4_overshoot_id")
                if r > Fraction(1):
                    check_gt(d_int, dB, "gate4_overshoot_pos")
                else:
                    # For 0 < r < 1, L_B < L_A, intercept as 1/L_mix -> 0 lies below dA (undershoots dB)
                    check_eq(d_int - dA, fdiv(r * (dA - dB), Fraction(1) - r), "gate4_r_lt_1_id")
                for xv in xs:
                    L_mix = (Fraction(1) - xv) * L_A + xv * L_B
                    d_mix = fdiv((Fraction(1) - xv) * L_A * dA + xv * L_B * dB, L_mix)
                    d_keel = d_int - fdiv(slope, L_mix)
                    check_eq(d_mix, d_keel, "gate4_keeling_line")
                    count = count + 1
    check_ge(Fraction(count), Fraction(404), "gate4_min_404_cases")
    return count


def gate5_ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            fail("float constant detected")
        if isinstance(node, ast.Assert):
            fail("assert statement detected")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            fail("division operator detected")
        if isinstance(node, ast.Name) and node.id in ("float", "eval", "exec"):
            fail("disallowed builtin name: " + node.id)


def main():
    gate1_denominator_vs_total_concentration()
    gate2_common_cause_and_r1_degeneracy()
    gate3_sos_ceiling_sqrt_r()
    n_cases = gate4_keeling_linearity_and_overshoot()
    gate5_ast_self_audit()
    print("ALL 5 GATES PASSED (exact rational arithmetic; keeling_cases=" + str(n_cases) + ")")


if __name__ == "__main__":
    main()
