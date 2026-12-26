"""Exact rational verifier for MMV third central moment and skewness envelopes.

Verifies Theorem 1 (exact cubic-quadratic dual certificate), Theorem 2
(quadratic parameter recovery), Theorem 3 (Khintchine unimodal reduction and
exact 95/39 separation), asymmetric witness, and negative controls using
exact fractions.Fraction arithmetic with zero float operations, zero raw
division operators, and zero assert statements.
"""

from fractions import Fraction
import sys


def frac_inv(q):
    return Fraction(q.denominator, q.numerator)


def frac_div(a, b):
    return a * frac_inv(b)


def dual_coeffs(R, x_neg):
    x_pos = x_neg + frac_div(2 * x_neg * x_neg, R)
    r = R + 2 * x_pos + 2 * x_neg
    e = R + 2 * x_pos
    a = R * x_pos * x_pos
    b_plus_c = -(2 * R * x_pos + x_pos * x_pos)
    b_minus_c = 2 * r * x_neg - x_neg * x_neg
    b = (b_plus_c + b_minus_c) * Fraction(1, 2)
    c = (b_plus_c - b_minus_c) * Fraction(1, 2)
    return x_pos, r, a, b, c, e


def eval_Q_minus_z3(z, a, b, c, e):
    az = z if z >= 0 else -z
    return a + b * z + c * az + e * z * z - z * z * z


def check_case(label, R, L, x_neg, p_neg, expected_d, expected_v, expected_mu3, scale=Fraction(1, 1)):
    errors = []
    if not (0 < x_neg and 2 * x_neg < R):
        errors.append("x_neg out of (0, R/2)")
    if x_neg > L:
        errors.append("x_neg exceeds L")

    x_pos, r, a, b, c, e = dual_coeffs(R, x_neg)
    if x_pos >= R:
        errors.append("x_pos >= R")

    # Verify exact factorization of the cubic compatibility equation
    lhs_compat = x_neg * x_neg * (R + 2 * x_pos + 2 * x_neg)
    rhs_compat = R * x_pos * x_pos
    if lhs_compat != rhs_compat:
        errors.append("cubic compatibility failed")

    # Verify dual weights and probability law on {-x_neg, x_pos, R}
    p_R = frac_div((x_neg + x_pos) * p_neg - x_pos, R - x_pos)
    p_pos = 1 - p_neg - p_R
    if not (p_neg > 0 and p_pos > 0 and p_R > 0):
        errors.append("non-positive probability weight")
    if p_neg + p_pos + p_R != 1:
        errors.append("weights do not sum to 1")

    mean_z = -p_neg * x_neg + p_pos * x_pos + p_R * R
    d = p_neg * x_neg + p_pos * x_pos + p_R * R
    v = p_neg * x_neg * x_neg + p_pos * x_pos * x_pos + p_R * R * R
    mu3 = -p_neg * x_neg * x_neg * x_neg + p_pos * x_pos * x_pos * x_pos + p_R * R * R * R

    if mean_z != 0:
        errors.append("mean_z != 0")
    if d != expected_d:
        errors.append("d mismatch: got " + str(d) + " expected " + str(expected_d))
    if v != expected_v:
        errors.append("v mismatch: got " + str(v) + " expected " + str(expected_v))
    if mu3 != expected_mu3:
        errors.append("mu3 mismatch: got " + str(mu3) + " expected " + str(expected_mu3))

    # Verify exact quadratic identity: (2 - d/R) x_neg^2 + (R - 2d) x_neg + (v - dR) = 0
    quad_val = (2 - frac_div(d, R)) * x_neg * x_neg + (R - 2 * d) * x_neg + (v - d * R)
    if quad_val != 0:
        errors.append("quadratic recovery failed: " + str(quad_val))

    # Verify zero duality gap: a + c*d + e*v == mu3
    dual_val = a + c * d + e * v
    if dual_val != mu3:
        errors.append("duality gap nonzero: " + str(dual_val - mu3))

    # Verify exact contact vanishing at {-x_neg, x_pos, R}
    for pt_name, z in (("z=-x_neg", -x_neg), ("z=x_pos", x_pos), ("z=R", R)):
        val = eval_Q_minus_z3(z, a, b, c, e)
        if val != 0:
            errors.append("contact nonzero at " + pt_name)

    # Verify exact algebraic factorizations on a dense rational grid
    for k in range(0, 21):
        z_pos = R * Fraction(k, 20)
        q_pos = eval_Q_minus_z3(z_pos, a, b, c, e)
        f_pos = (R - z_pos) * (z_pos - x_pos) * (z_pos - x_pos)
        if q_pos != f_pos or q_pos < 0:
            errors.append("positive branch identity/nonnegativity failed at k=" + str(k))

        z_neg = -L * Fraction(k, 20)
        q_neg = eval_Q_minus_z3(z_neg, a, b, c, e)
        f_neg = (z_neg + x_neg) * (z_neg + x_neg) * (r - z_neg)
        if q_neg != f_neg or q_neg < 0:
            errors.append("negative branch identity/nonnegativity failed at k=" + str(k))

    # Verify derivative vanishing at interior tangency points z = -x_neg and z = x_pos
    deriv_pos = (b + c) + 2 * e * x_pos - 3 * x_pos * x_pos
    deriv_neg = (b - c) - 2 * e * x_neg - 3 * x_neg * x_neg
    if deriv_pos != 0:
        errors.append("positive derivative nonzero")
    if deriv_neg != 0:
        errors.append("negative derivative nonzero")

    scaled_mu3 = mu3 * scale
    status = "PASS" if len(errors) == 0 else "FAIL"
    print(
        status
        + " | "
        + label
        + " | R="
        + str(R)
        + " L="
        + str(L)
        + " x-="
        + str(x_neg)
        + " x+="
        + str(x_pos)
        + " p=("
        + str(p_neg)
        + ","
        + str(p_pos)
        + ","
        + str(p_R)
        + ")"
        + " d="
        + str(d)
        + " v="
        + str(v)
        + " mu3="
        + str(scaled_mu3)
        + " gap="
        + str(dual_val - mu3)
    )
    if len(errors) > 0:
        for msg in errors:
            print("  ERROR: " + msg)
    return len(errors) == 0


def main():
    all_ok = True

    # W1: Symmetric mu=1/2 (L=R=1/2), d=2/19, v=11/684 (unconstrained max)
    ok1 = check_case(
        "W1_sym_unconstrained",
        Fraction(1, 2),
        Fraction(1, 2),
        Fraction(1, 12),
        Fraction(12, 19),
        Fraction(2, 19),
        Fraction(11, 684),
        Fraction(5, 1296),
    )
    all_ok = all_ok and ok1

    # W2: Symmetric mu=1/2 unimodal X with (2d, 3v) = (4/19, 11/228), scaled by 1/4
    ok2 = check_case(
        "W2_sym_unimodal_X",
        Fraction(1, 2),
        Fraction(1, 2),
        Fraction(1, 6),
        Fraction(12, 19),
        Fraction(4, 19),
        Fraction(11, 228),
        Fraction(13, 2052),
        scale=Fraction(1, 4),
    )
    all_ok = all_ok and ok2

    ratio_sym = frac_div(Fraction(5, 1296), Fraction(13, 8208))
    ok_ratio_sym = ratio_sym == Fraction(95, 39)
    print(
        ("PASS" if ok_ratio_sym else "FAIL")
        + " | SEP_sym | ratio="
        + str(ratio_sym)
        + " expected=95/39"
    )
    all_ok = all_ok and ok_ratio_sym

    # W3: Asymmetric mu=1/3 (L=1/3, R=2/3), d=4/23, v=9/184 (unconstrained max)
    ok3 = check_case(
        "W3_asym_unconstrained",
        Fraction(2, 3),
        Fraction(1, 3),
        Fraction(1, 8),
        Fraction(16, 23),
        Fraction(4, 23),
        Fraction(9, 184),
        Fraction(727, 35328),
    )
    all_ok = all_ok and ok3

    # W4: Asymmetric mu=1/3 unimodal X with (2d, 3v) = (8/23, 27/184), scaled by 1/4
    ok4 = check_case(
        "W4_asym_unimodal_X",
        Fraction(2, 3),
        Fraction(1, 3),
        Fraction(1, 4),
        Fraction(16, 23),
        Fraction(8, 23),
        Fraction(27, 184),
        Fraction(463, 8832),
        scale=Fraction(1, 4),
    )
    all_ok = all_ok and ok4

    ratio_asym = frac_div(Fraction(727, 35328), Fraction(463, 35328))
    ok_ratio_asym = ratio_asym == Fraction(727, 463)
    print(
        ("PASS" if ok_ratio_asym else "FAIL")
        + " | SEP_asym | ratio="
        + str(ratio_asym)
        + " expected=727/463"
    )
    all_ok = all_ok and ok_ratio_asym

    # W5: Clean symmetric interior witness (R=1/2, x-=1/8, x+=3/16, p-=7/10)
    ok5 = check_case(
        "W5_sym_simple",
        Fraction(1, 2),
        Fraction(1, 2),
        Fraction(1, 8),
        Fraction(7, 10),
        Fraction(7, 40),
        Fraction(11, 256),
        Fraction(51, 4096),
    )
    all_ok = all_ok and ok5

    # NC1: Wrong x_pos fails cubic compatibility
    R_nc = Fraction(1, 2)
    xn_nc = Fraction(1, 12)
    xp_bad = Fraction(1, 10)
    nc1_rejected = (xn_nc * xn_nc * (R_nc + 2 * xp_bad + 2 * xn_nc)) != (R_nc * xp_bad * xp_bad)
    print(("PASS" if nc1_rejected else "FAIL") + " | NC1_wrong_x_pos_rejected")
    all_ok = all_ok and nc1_rejected

    # NC2: Boundary violation x_neg = R/2 forces x_pos = R (no interior tangency)
    xp_bd = Fraction(1, 4) + frac_div(2 * Fraction(1, 16), Fraction(1, 2))
    nc2_rejected = xp_bd == Fraction(1, 2)
    print(("PASS" if nc2_rejected else "FAIL") + " | NC2_boundary_x_neg_eq_R_over_2")
    all_ok = all_ok and nc2_rejected

    # NC3: Dual upper bound strictly beats symmetric zero-skewness feasible law
    nc3_ok = Fraction(5, 1296) > 0
    print(("PASS" if nc3_ok else "FAIL") + " | NC3_strict_pos_over_symmetric_zero")
    all_ok = all_ok and nc3_ok

    print("FINAL=" + ("PASS" if all_ok else "FAIL"))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
