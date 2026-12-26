"""Exact rational verifier for the Universal Odd-Moment Sign-Lock Threshold
and Exact Two-Point Attainment Theorem on bounded centered distributions.

Uses strictly fractions.Fraction and sys. Zero floating-point literals,
zero assert statements.
"""

from fractions import Fraction
import sys


def v_feas_min(L, d):
    R = Fraction(1) - L
    if d <= min(L, R):
        return d * d
    if d > L:
        return L * L * d / (2 * L - d)
    return R * R * d / (2 * R - d)


def j_odd(R, d, k, bug_factor=False):
    """Exact closed-form Jensen odd-moment upper bound J_{2k+1}(R, d)
    for x = d / (2R) in (0, 1):
      J_{2k+1}(R, d) = R^{2k+1} * x * (1 - (x / (1 - x))^{2k}).
    """
    x = d / (2 * R)
    if bug_factor:
        # Deliberate bug: replace x / (1-x) with 2x / (1-x), giving false threshold d = 2R/3
        ratio = (2 * x) / (1 - x)
    else:
        ratio = x / (1 - x)
    return (R ** (2 * k + 1)) * x * (1 - ratio ** (2 * k))


def u_kc(L, d, v):
    R = Fraction(1) - L
    if v >= R * d / 4:
        return v * (2 * R - 2 * v / d)
    return R * (v + d * R / 8)


def odd_moment(law, order):
    return sum(w * (y ** order) for y, w in law)


def run_checks(negative_mode=False):
    passed = 0
    failed = 0

    def check(name, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {name} {detail}")

    means = [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(1, 2), Fraction(3, 5)]
    ratios = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6), Fraction(11, 12)]
    ks = (1, 2, 3, 4, 5)

    # Check 1: Universal exact two-point attainment for k = 1..5 across all feasible (L, d) with L >= dR/(2R-d)
    attain_total = 0
    attain_ok = 0
    sign_gt_total = 0
    sign_gt_ok = 0
    sign_lt_total = 0
    sign_lt_ok = 0

    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            x = d / (2 * R)
            u = R * x / (1 - x)
            if u <= L:
                law = ((-u, 1 - x), (R, x))
                m0 = sum(w for _, w in law)
                m1 = odd_moment(law, 1)
                md = sum(w * abs(y) for y, w in law)
                for k in ks:
                    attain_total += 1
                    jv = j_odd(R, d, k, bug_factor=negative_mode)
                    mv = odd_moment(law, 2 * k + 1)
                    if m0 == 1 and m1 == 0 and md == d and mv == jv:
                        attain_ok += 1
                    if d > R:
                        sign_gt_total += 1
                        if jv < 0 and mv == jv:
                            sign_gt_ok += 1
                    elif d < R:
                        sign_lt_total += 1
                        if jv > 0 and mv == jv:
                            sign_lt_ok += 1

    check("universal_2pt_attainment_all_k1_5", attain_total > 0 and attain_ok == attain_total,
          f"{attain_ok}/{attain_total}")
    check("strict_negative_when_d_gt_R", sign_gt_total > 0 and sign_gt_ok == sign_gt_total,
          f"{sign_gt_ok}/{sign_gt_total}")
    check("strict_positive_sharpness_when_d_lt_R", sign_lt_total > 0 and sign_lt_ok == sign_lt_total,
          f"{sign_lt_ok}/{sign_lt_total}")

    # Check 4: Universal equality at d = R for k = 1..5
    eq_ok = 0
    for R in [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(1, 2)]:
        d = R
        law = ((-R, Fraction(1, 2)), (R, Fraction(1, 2)))
        for k in ks:
            jv = j_odd(R, d, k, bug_factor=negative_mode)
            if jv == 0 and odd_moment(law, 2 * k + 1) == 0:
                eq_ok += 1
    check("exact_zero_threshold_d_eq_R", eq_ok == 4 * len(ks), f"{eq_ok}/{4 * len(ks)}")

    # Check 5: Refutation of the false d = (2/3)R threshold across k = 1..5
    false_thresh_ok = 0
    for k in ks:
        R = Fraction(1, 5)
        d = Fraction(2, 3) * R
        x = d / (2 * R)
        u = R * x / (1 - x)
        law = ((-u, 1 - x), (R, x))
        mv = odd_moment(law, 2 * k + 1)
        jv = j_odd(R, d, k, bug_factor=negative_mode)
        if mv > 0 and jv == mv:
            false_thresh_ok += 1
    check("refute_false_2R_over_3_threshold", false_thresh_ok == len(ks), f"{false_thresh_ok}/{len(ks)}")

    # Check 6: Algebraic identity U_kc(L, d, v_2pt) == J_3(R, d) and U_kc(L, d, v) <= J_3(R, d) on 1,230-pt grid
    grid_total = 0
    d_gt_side = 0
    ukc_le_j3 = 0
    ukc_eq_j3 = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            vmin = v_feas_min(L, d)
            v2ptR = R * R * d / (2 * R - d)
            for j in range(41):
                v = vmin + Fraction(j, 40) * (v2ptR - vmin)
                grid_total += 1
                if d > R:
                    d_gt_side += 1
                    j3 = j_odd(R, d, 1, bug_factor=negative_mode)
                    uk = u_kc(L, d, v)
                    if uk <= j3:
                        ukc_le_j3 += 1
                    if uk == j3:
                        ukc_eq_j3 += 1
                if d > L:
                    d_gt_side += 1
                    j3 = j_odd(L, d, 1, bug_factor=negative_mode)
                    uk = u_kc(R, d, v)
                    if uk <= j3:
                        ukc_le_j3 += 1
                    if uk == j3:
                        ukc_eq_j3 += 1
    check("grid_total_1230", grid_total == 1230, f"got {grid_total}")
    check("d_gt_side_count_287", d_gt_side == 287, f"got {d_gt_side}")
    check("ukc_le_j3_all_287", ukc_le_j3 == 287, f"{ukc_le_j3}/287")
    check("ukc_eq_j3_boundary_47", ukc_eq_j3 == 47, f"{ukc_eq_j3}/47")

    # Check 10: Concrete witness (L=4/5, R=1/5, d=4/15 -> x=2/3, u=2/5) for k = 1, 2, 3, 4
    R_w = Fraction(1, 5)
    d_w = Fraction(4, 15)
    expected = {
        1: Fraction(-2, 125),
        2: Fraction(-2, 625),
        3: Fraction(-42, 78125),
        4: Fraction(-34, 390625),
    }
    wit_ok = all(j_odd(R_w, d_w, k, bug_factor=negative_mode) == val for k, val in expected.items())
    check("concrete_witness_4_5_1_5_k1_4", wit_ok, "mismatch on concrete witness")

    # Check 11: Exact algebraic match of J_3(R, d) = 2*R^3*d*(R-d) / (2R-d)^2
    alg_ok = True
    for R in [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5)]:
        for frac in [Fraction(1, 2), Fraction(4, 5), Fraction(1, 1), Fraction(6, 5), Fraction(4, 3)]:
            d = frac * R
            if d < 2 * R:
                lhs = j_odd(R, d, 1, bug_factor=negative_mode)
                rhs = 2 * (R**3) * d * (R - d) / ((2 * R - d) ** 2)
                if lhs != rhs:
                    alg_ok = False
    check("algebraic_identity_j3_rational_form", alg_ok, "identity mismatch")

    print(
        f"ATTAIN={attain_ok}/{attain_total} GT_NEG={sign_gt_ok}/{sign_gt_total} "
        f"LT_POS={sign_lt_ok}/{sign_lt_total} EQ_ZERO={eq_ok}/{4 * len(ks)} "
        f"GRID={grid_total} D_GT_SIDE={d_gt_side} UKC_LE_J3={ukc_le_j3} UKC_EQ_J3={ukc_eq_j3}"
    )
    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    sys.exit(run_checks(negative_mode=neg))
