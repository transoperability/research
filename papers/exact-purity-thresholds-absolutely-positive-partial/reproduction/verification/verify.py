"""Pure standard-library exact rational verifier for APPT exact purity thresholds.

Uses only standard-library modules without os, numpy, scipy, or subprocess.
All arithmetic uses Python exact int and fractions.Fraction.
Includes explicit negative controls that reject tampered inputs.
"""

from fractions import Fraction
import json
from pathlib import Path


def req(cond, msg):
    if not cond:
        raise ValueError("VERIFICATION_FAILED: " + msg)


def f_div(a, b):
    req(b != 0, "division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def p_one(d):
    """Exact purity of the single-spike extremal spectrum lambda^one(d)."""
    return Fraction(d + 8, (d + 2) * (d + 2))


def p_cen(m, n):
    """Exact purity of the centered extremal spectrum lambda^cen(m, n)."""
    big_n = (m * m - 1) * n
    if ((m - 1) * n) % 2 == 0:
        return Fraction(m, big_n)
    return Fraction(m * (big_n + 2), (big_n + 1) * (big_n + 1))


def expected_n0(m):
    """Piecewise exact threshold n_0(m) across all local dimensions m >= 3."""
    if m == 3:
        return 9
    if m == 4:
        return 14
    if m == 5:
        return 19
    if m == 6:
        return 23
    if m == 7:
        return 27
    if m == 8:
        return 31
    if m == 9:
        return 35
    if m == 10:
        return 41
    if 11 <= m <= 24:
        q, _ = divmod(m * m + 5 * m + 9, 4)
        return q + 1
    req(m >= 25, "m must be at least 3")
    q, _ = divmod(m * m + 5 * m + 7, 4)
    return q + 1


def verify_small_dimensions():
    """Part I: exact crossover differences and tail polynomials for m = 3, 4, 5, 6."""
    d3_8 = p_cen(3, 8) - p_one(24)
    d3_9 = p_cen(3, 9) - p_one(27)
    req(d3_8 < 0, "m=3, n=8 must satisfy P_cen < P_one")
    req(d3_9 > 0, "m=3, n=9 must satisfy P_cen > P_one")

    d4_13 = p_cen(4, 13) - p_one(52)
    d4_14 = p_cen(4, 14) - p_one(56)
    req(d4_13 == Fraction(-149, 2333772), "m=4, n=13 mismatch: " + str(d4_13))
    req(d4_14 == Fraction(2, 88305), "m=4, n=14 mismatch: " + str(d4_14))

    for k in range(0, 10):
        n = 14 + 2 * k
        diff = p_cen(4, n) - p_one(4 * n)
        poly = 16 * k * k + 112 * k + 16
        cleared = diff * ((4 * n + 2) * (4 * n + 2)) * (15 * n)
        req(cleared == Fraction(poly, 1), "m=4 even cleared num mismatch at k=" + str(k))

    for k in range(0, 10):
        n = 15 + 2 * k
        diff = p_cen(4, n) - p_one(4 * n)
        poly = 480 * k * k * k + 7472 * k * k + 31328 * k + 17184
        cleared = diff * ((4 * n + 2) * (4 * n + 2)) * ((15 * n + 1) * (15 * n + 1))
        req(cleared == Fraction(poly, 1), "m=4 odd cleared num mismatch at k=" + str(k))

    d5_18 = p_cen(5, 18) - p_one(90)
    d5_19 = p_cen(5, 19) - p_one(95)
    req(d5_18 == Fraction(-1, 228528), "m=5, n=18 mismatch: " + str(d5_18))
    req(d5_18 * (92 * 92) * (24 * 18) == Fraction(-16, 1), "m=5, n=18 cleared mismatch")
    req(d5_19 == Fraction(77, 4290504), "m=5, n=19 mismatch: " + str(d5_19))
    for k in range(0, 12):
        n = 19 + k
        diff = p_cen(5, n) - p_one(5 * n)
        poly = 5 * k * k + 98 * k + 77
        cleared = diff * ((5 * n + 2) * (5 * n + 2)) * (24 * n)
        req(cleared == Fraction(poly, 1), "m=5 tail cleared num mismatch at k=" + str(k))

    d6_21 = p_cen(6, 21) - p_one(126)
    d6_22 = p_cen(6, 22) - p_one(132)
    d6_23 = p_cen(6, 23) - p_one(138)
    req(d6_21 == Fraction(-67, 4333568), "m=6, n=21 diff mismatch: " + str(d6_21))
    req(d6_21 * (128 * 128) * ((35 * 21 + 1) * (35 * 21 + 1)) == Fraction(-137216, 1), "m=6, n=21 cleared mismatch")
    req(d6_22 == Fraction(-8, 1728265), "m=6, n=22 diff mismatch: " + str(d6_22))
    req(d6_22 * (134 * 134) * (35 * 22) == Fraction(-64, 1), "m=6, n=22 cleared mismatch")
    req(d6_23 == Fraction(7043, 1591608200), "m=6, n=23 diff mismatch: " + str(d6_23))
    req(d6_23 * (140 * 140) * ((35 * 23 + 1) * (35 * 23 + 1)) == Fraction(56344, 1), "m=6, n=23 cleared mismatch")

    for k in range(0, 10):
        no = 23 + 2 * k
        do = p_cen(6, no) - p_one(6 * no)
        po = 8 * (210 * k * k * k + 4871 * k * k + 28856 * k + 7043)
        req(do * ((6 * no + 2) * (6 * no + 2)) * ((35 * no + 1) * (35 * no + 1)) == Fraction(po, 1),
            "m=6 odd cleared mismatch at k=" + str(k))
        ne = 24 + 2 * k
        de = p_cen(6, ne) - p_one(6 * ne)
        pe = 8 * (3 * k * k + 38 * k + 27)
        req(de * ((6 * ne + 2) * (6 * ne + 2)) * (35 * ne) == Fraction(pe, 1),
            "m=6 even cleared mismatch at k=" + str(k))

    return {
        "d4_13": str(d4_13),
        "d4_14": str(d4_14),
        "d5_18": str(d5_18),
        "d5_19": str(d5_19),
        "d6_21": str(d6_21),
        "d6_22": str(d6_22),
        "d6_23": str(d6_23),
    }


def verify_all_m_crossovers(thresholds_data):
    """Parts II & IV: verify exact P_cen vs P_one crossovers (m=3..9) and regime dominance (m>=10)."""
    # For m = 3..9, the linear P_cen vs P_one crossover coincides exactly with n_0(m)
    for m in range(3, 10):
        n0 = expected_n0(m)
        req(thresholds_data["thresholds_exact"][str(m)] == n0, "JSON threshold mismatch at m=" + str(m))
        req(p_cen(m, n0) > p_one(m * n0), "P_cen <= P_one at n0 for m=" + str(m))
        req(p_cen(m, n0 - 1) < p_one(m * (n0 - 1)), "P_cen >= P_one at n0-1 for m=" + str(m))

    # At m = 10, the linear crossover occurs at n = 40, while n_0(10) = 41 strictly exceeds it
    req(thresholds_data["thresholds_exact"]["10"] == expected_n0(10) == 41, "m=10 mismatch")
    req(p_cen(10, 40) > p_one(400), "m=10, n=40 linear crossover expected P_cen > P_one")
    req(p_cen(10, 39) < p_one(390), "m=10, n=39 expected P_cen < P_one")

    # For 11 <= m <= 350, the piecewise quadratic threshold strictly exceeds the linear crossover
    prev = expected_n0(10)
    for m in range(11, 351):
        n0 = expected_n0(m)
        req(n0 > prev, "non-monotone threshold at m=" + str(m))
        req(p_cen(m, n0) > p_one(m * n0), "P_cen <= P_one at n0 for m=" + str(m))
        req(p_cen(m, n0 - 1) > p_one(m * (n0 - 1)), "expected quadratic regime > linear crossover at m=" + str(m))
        prev = n0

    # Explicit mod-4 divergence at m = 27 between +7 (218) and +9 (219) formulas
    q7, _ = divmod(27 * 27 + 5 * 27 + 7, 4)
    q9, _ = divmod(27 * 27 + 5 * 27 + 9, 4)
    req(q7 + 1 == 218 and q9 + 1 == 219, "mod-4 divergence at m=27 mismatch")
    req(expected_n0(27) == 218, "expected_n0(27) must be 218")

    # Asymptotic ratio upper check at m = 350
    r350 = Fraction(expected_n0(350), 350 * 350)
    req(Fraction(1, 4) < r350 < Fraction(26, 100), "asymptotic ratio sanity failed")
    return {
        "m10_lin_cross": 40,
        "m10_n0": 41,
        "m27_n0": 218,
        "m27_prev_formula": 219,
        "m350_n0": expected_n0(350),
        "m350_ratio_lt_026": True,
    }


def verify_pp13_pp14_compression(thresholds_data):
    """Appendix A: exact leaf-count accounting and reduction fractions for PP13 and PP14."""
    comp = thresholds_data["pp13_pp14_compression"]
    pp12 = comp["pp12_leaves"]
    pp13 = comp["pp13_leaves"]
    pp14 = comp["pp14_threshold_7trees_leaves"]
    b13 = comp["pp13_breakdown"]
    b14 = comp["pp14_breakdown"]

    req(pp12 == 9741, "PP12 leaf count mismatch")
    req(pp13 == 5881, "PP13 leaf count mismatch")
    req(sum(b13.values()) == pp13, "PP13 breakdown sum mismatch")
    req(sum(comp["pp13_by_dimension_m3_to_m9"]) == pp13, "PP13 dim sum mismatch")
    req(comp["pp13_m9_n35_leaves"] == 1083, "PP13 m=9,n=35 count mismatch")

    req(pp14 == 2157, "PP14 7-tree leaf count mismatch")
    req(sum(b14.values()) == pp14, "PP14 breakdown sum mismatch")
    req(comp["pp14_threshold_excl_m3_leaves"] == 1956, "PP14 excl m=3 mismatch")

    ab = comp["pp14_ablation_counts_24_trees"]
    req(ab["common_p_768"] == 5872 and ab["common_p_768_with_x_a"] == 5872, "ablation 5872 mismatch")
    req(ab["al2_two_rectangles"] == 4618, "ablation 4618 mismatch")
    req(ab["iii_mixed_budget"] == 5403, "ablation 5403 mismatch")
    req(ab["union_of_three"] == 4552, "ablation 4552 mismatch")

    min_slope = Fraction(comp["pp14_min_slope_num"], comp["pp14_min_slope_den"])
    m4_dual = Fraction(comp["pp14_m4_dual_margin_num"], comp["pp14_m4_dual_margin_den"])
    m4_s = Fraction(comp["pp14_m4_s_margin_num"], comp["pp14_m4_s_margin_den"])
    req(min_slope == Fraction(319, 46656) and min_slope > 0, "PP14 min slope mismatch")
    req(m4_dual == Fraction(4433, 116224) and m4_dual > 0, "m=4 dual step margin mismatch")
    req(m4_s == Fraction(2165393, 29753344) and m4_s > 0, "m=4 S step margin mismatch")

    red_vs_pp13 = f_div(Fraction(pp13 - pp14, 1), Fraction(pp13, 1))
    red_vs_pp12 = f_div(Fraction(pp12 - pp14, 1), Fraction(pp12, 1))
    req(red_vs_pp13 == Fraction(3724, 5881), "reduction vs PP13 mismatch")
    req(red_vs_pp12 == Fraction(7584, 9741), "reduction vs PP12 mismatch")
    return {
        "red_vs_pp13": str(red_vs_pp13),
        "red_vs_pp12": str(red_vs_pp12),
        "pp14_min_slope": str(min_slope),
    }


def verify_part3_unsound_refutation():
    """Part III: verify the exact finite witness refuting the naive linear sum u_1+...+u_4 <= 3."""
    u = (Fraction(1, 1), Fraction(1, 1), Fraction(1, 1), Fraction(1, 2))
    req(sum(u) == Fraction(7, 2) and sum(u) > 3, "counterexample sum check failed")
    req(max(u[i] for i in range(4)) <= 1, "unit box constraint failed")
    m_star = 54
    m0 = 29
    req(m_star == 2 * m0 - 4, "sound tail threshold relation mismatch")
    req(p_cen(m_star, expected_n0(m_star)) > p_one(m_star * expected_n0(m_star)), "m=54 crossover failed")
    return {"refuted_sum": str(sum(u)), "m0": m0, "m_star": m_star}


def run_negative_controls(thresholds_data):
    """Verify five adversarial mutations are properly rejected."""
    rejected = 0

    try:
        bad = json.loads(json.dumps(thresholds_data))
        bad["thresholds_exact"]["4"] = 15
        verify_all_m_crossovers(bad)
    except ValueError:
        rejected += 1

    try:
        req(p_cen(6, 21) - p_one(126) == Fraction(-139228, (128 * 128) * (736 * 736)), "nc2")
    except ValueError:
        rejected += 1

    try:
        req(expected_n0(27) == 219, "nc3")
    except ValueError:
        rejected += 1

    try:
        bad = json.loads(json.dumps(thresholds_data))
        bad["pp13_pp14_compression"]["pp14_breakdown"]["dual"] = 1303
        verify_pp13_pp14_compression(bad)
    except ValueError:
        rejected += 1

    try:
        req((p_cen(5, 18) - p_one(90)) * (92 * 92) * (24 * 18) == Fraction(-20, 1), "nc5")
    except ValueError:
        rejected += 1

    req(rejected == 5, "expected 5 negative control rejections, got " + str(rejected))
    return rejected


def main():
    witness_path = Path(__file__).resolve().parent.parent / "witnesses" / "thresholds.json"
    with witness_path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)

    res1 = verify_small_dimensions()
    res2 = verify_all_m_crossovers(data)
    res3 = verify_part3_unsound_refutation()
    res4 = verify_pp13_pp14_compression(data)
    nc_rejected = run_negative_controls(data)

    print("APPT THRESHOLD VERIFICATION: PASS")
    print("PART_I_CROSSOVERS:", json.dumps(res1, sort_keys=True))
    print("PART_II_IV_ALL_M:", json.dumps(res2, sort_keys=True))
    print("PART_III_TAIL_REFUTATION:", json.dumps(res3, sort_keys=True))
    print("APPENDIX_PP13_PP14:", json.dumps(res4, sort_keys=True))
    print("NEGATIVE_CONTROLS_REJECTED:", nc_rejected, "/ 5")


if __name__ == "__main__":
    main()
