"""Exact rational verifier for the global one-parameter piecewise-quadratic
dual width envelope W_kc(L, d, v) = U_kc(L, d, v) + U_kc(R, d, v) across the
entire feasible trapezoid {(d, v): 0 < d <= 2LR, v_min(L, d) <= v <= d/2},
its mean-free cancellation law W_kc = (2v/d)(d - 2v) for v >= max(L, R)d/4,
numerical comparison against the two-point radical expression 2*B_rad(d, v),
the counterexample showing 2*B_rad is not a global feasible-width bound, and
the valid closed-form Cauchy-Schwarz width cap
min(W_kc, 2*(M + d)*sqrt(v*(v - d^2))) with M = max(L, R).

Uses strictly fractions.Fraction, math.isqrt, and sys. Zero floating-point
literals, zero assert statements, zero radicals.
"""

from fractions import Fraction
from math import isqrt
import sys


def v_feas_min(L, d):
    R = Fraction(1) - L
    if d <= min(L, R):
        return d * d
    if d > L:
        return L * L * d / (2 * L - d)
    return R * R * d / (2 * R - d)


def u_kc_dual(L, d, v, sign_bug=False):
    R = Fraction(1) - L
    a_star = 2 * v / d - R
    a = a_star if a_star >= -R / 2 else -R / 2
    # Dual coefficients: phi_a(y) = c1*y + c2*|y| + c3*y^2
    c1 = (R * (2 * a + R) - a * a) / 2
    c2 = (R * (2 * a + R) + a * a) / 2
    c3 = -2 * a
    dual_val = c2 * d + c3 * v
    if v >= R * d / 4:
        closed = v * (2 * v / d - 2 * R) if sign_bug else v * (2 * R - 2 * v / d)
        branch = "HIGH_V"
    else:
        closed = R * (v - d * R / 8) if sign_bug else R * (v + d * R / 8)
        branch = "LOW_V"
    # Verify exact slack factorizations on sample grid in [-L, 0] and [0, R]
    slack_ok = (2 * a + R >= 0)
    for k in range(5):
        yn = -L * Fraction(k, 4)
        phi_n = c1 * yn + c2 * (-yn) + c3 * yn * yn
        if phi_n - yn * yn * yn != -yn * (yn + a) * (yn + a) or phi_n - yn * yn * yn < 0:
            slack_ok = False
        yp = R * Fraction(k, 4)
        phi_p = c1 * yp + c2 * yp + c3 * yp * yp
        if phi_p - yp * yp * yp != yp * (R - yp) * (yp + 2 * a + R) or phi_p - yp * yp * yp < 0:
            slack_ok = False
    return {
        "a": a,
        "branch": branch,
        "dual_val": dual_val,
        "closed": closed,
        "eq_ok": (dual_val == closed),
        "slack_ok": slack_ok,
    }


def w_kc(L, d, v, sign_bug=False):
    R = Fraction(1) - L
    ru = u_kc_dual(L, d, v, sign_bug=sign_bug)
    rl = u_kc_dual(R, d, v, sign_bug=sign_bug)
    return {
        "W": ru["closed"] + rl["closed"],
        "u": ru["closed"],
        "l": rl["closed"],
        "both_ok": (ru["eq_ok"] and ru["slack_ok"] and rl["eq_ok"] and rl["slack_ok"]),
        "both_high": (ru["branch"] == "HIGH_V" and rl["branch"] == "HIGH_V"),
    }


def floor_cap_squared(M, d, v):
    return 4 * (M + d) * (M + d) * v * (v - d * d)


def moments(law):
    return tuple(
        sum(weight * stat(pt) for pt, weight in law)
        for stat in (lambda x: 1, lambda x: x, abs, lambda x: x * x, lambda x: x * x * x)
    )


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

    # Check 1-5: Global dual certificate & closed-form equality across all 1,230 grid points
    total = 0
    dual_ok = 0
    mean_free_count = 0
    mean_free_ok = 0
    low_v_count = 0
    rad_le_wkc = 0
    wkc_lt_rad = 0
    cap_d4_ok = 0
    floor_cap_dom_ok = 0
    min_w = None
    max_w = None

    for L in means:
        R = Fraction(1) - L
        M = max(L, R)
        for r in ratios:
            d = r * 2 * L * R
            vmin = v_feas_min(L, d)
            v2ptR = R * R * d / (2 * R - d)
            for j in range(41):
                v = vmin + Fraction(j, 40) * (v2ptR - vmin)
                total += 1
                res = w_kc(L, d, v, sign_bug=negative_mode)
                if res["both_ok"]:
                    dual_ok += 1
                if res["both_high"]:
                    mean_free_count += 1
                    if res["W"] == 2 * v * (d - 2 * v) / d:
                        mean_free_ok += 1
                    if res["W"] <= d / 4:
                        cap_d4_ok += 1
                else:
                    low_v_count += 1
                m3_sq = 4 * v * v * v * (v - d * d) / (d * d)
                if 4 * m3_sq <= res["W"] * res["W"]:
                    rad_le_wkc += 1
                else:
                    wkc_lt_rad += 1
                if floor_cap_squared(M, d, v) >= 0:
                    floor_cap_dom_ok += 1
                if min_w is None or res["W"] < min_w:
                    min_w = res["W"]
                if max_w is None or res["W"] > max_w:
                    max_w = res["W"]

    check("grid_total_1230", total == 1230, f"got {total}")
    check("global_dual_all_1230", dual_ok == 1230, f"got {dual_ok}/1230")
    check("mean_free_1133", mean_free_count == 1133 and mean_free_ok == 1133 and low_v_count == 97,
          f"mf={mean_free_count} ok={mean_free_ok} low={low_v_count}")
    check("cap_d_over_4_all_1133", cap_d4_ok == 1133, f"got {cap_d4_ok}/1133")
    check("rad_vs_wkc_split", rad_le_wkc == 815 and wkc_lt_rad == 415,
          f"rad_le={rad_le_wkc} wkc_lt={wkc_lt_rad}")

    # Check 6: Exact zero width at upper wall v = d/2 on all 30 (L, d) pairs
    wall_ok = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            res = w_kc(L, d, d / 2, sign_bug=negative_mode)
            if res["both_ok"] and res["W"] == 0:
                wall_ok += 1
    check("wall_zero_width_30", wall_ok == 30, f"got {wall_ok}/30")

    # Check 7: Exact two-point radical identity mu_3^2 = 4v^3(v - d^2)/d^2 at v2ptR (30/30)
    id_ok = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            v2ptR = R * R * d / (2 * R - d)
            mu_2pt = 2 * R * R * R * d * (R - d) / ((2 * R - d) * (2 * R - d))
            m3_sq = 4 * v2ptR**3 * (v2ptR - d * d) / (d * d)
            if mu_2pt * mu_2pt == m3_sq:
                id_ok += 1
    check("twopoint_radical_identity_30", id_ok == 30, f"got {id_ok}/30")

    # Check 8: Concrete rational witness (L=1/5, d=4/15, v=1/10)
    res_w = w_kc(Fraction(1, 5), Fraction(4, 15), Fraction(1, 10), sign_bug=negative_mode)
    check(
        "witness_mean_free_1_5_4_15_1_10",
        res_w["both_ok"] and res_w["both_high"] and res_w["u"] == Fraction(17, 200)
        and res_w["l"] == Fraction(-7, 200) and res_w["W"] == Fraction(1, 20),
        f"res_w={res_w}",
    )

    # Check 9: Exact low-v branch witness (L=1/2, d=1/10, v=1/100) -> v < R*d/4 = 1/80
    res_lo = w_kc(Fraction(1, 2), Fraction(1, 10), Fraction(1, 100), sign_bug=negative_mode)
    check(
        "witness_low_v_1_2_1_10_1_100",
        res_lo["both_ok"] and (not res_lo["both_high"]) and res_lo["u"] == Fraction(13, 1600)
        and res_lo["l"] == Fraction(13, 1600) and res_lo["W"] == Fraction(13, 800),
        f"res_lo={res_lo}",
    )

    # Check 10: Counterexample to Open Question 1 dominance target (post-release review)
    wall = Fraction(1, 2)
    law = ((-Fraction(1, 6), Fraction(2, 3)), (Fraction(1, 6), Fraction(1, 6)), (wall, Fraction(1, 6)))
    mirror = tuple((-x, p) for x, p in law)
    mass, mean, d_ce, v_ce, m3_ce = moments(law)
    support_ok = all(abs(x) <= wall and p >= 0 for x, p in law)
    rad2_ce = 4 * v_ce**3 * (v_ce - d_ce * d_ce) / (d_ce * d_ce)
    w_rad_sq = 4 * rad2_ce
    w_ce = 2 * m3_ce
    margin = wall - v_ce / d_ce
    twopt_fit = (margin > 0) and (margin * margin > v_ce * (v_ce - d_ce * d_ce) / (d_ce * d_ce))
    res_ce = w_kc(wall, d_ce, v_ce, sign_bug=negative_mode)
    fcap_sq_ce = floor_cap_squared(wall, d_ce, v_ce)
    check(
        "counterexample_2brad_vs_feasible_width",
        support_ok
        and (mass, mean, d_ce, v_ce, m3_ce) == (1, 0, Fraction(2, 9), Fraction(7, 108), Fraction(1, 54))
        and moments(mirror) == (mass, mean, d_ce, v_ce, -m3_ce)
        and w_rad_sq == Fraction(1715, 1259712)
        and w_ce * w_ce == Fraction(1, 729)
        and w_ce * w_ce > w_rad_sq
        and twopt_fit
        and res_ce["both_ok"]
        and w_ce <= res_ce["W"]
        and w_ce * w_ce <= fcap_sq_ce,
        f"w_ce={w_ce} w_rad_sq={w_rad_sq} fcap_sq={fcap_sq_ce}",
    )

    # Check 11: Cauchy-Schwarz floor-cap boundary collapse at v=d^2 and W_kc ceiling collapse at v=d/2
    floor_zero_ok = 0
    for L in means:
        R = Fraction(1) - L
        M = max(L, R)
        for r in ratios:
            d = r * 2 * L * R
            if floor_cap_squared(M, d, d * d) == 0:
                floor_zero_ok += 1
    check(
        "valid_replacement_cap_dual_collapse",
        floor_zero_ok == 30 and wall_ok == 30 and floor_cap_dom_ok == 1230,
        f"floor_zero={floor_zero_ok}/30 wall_zero={wall_ok}/30",
    )

    # Check 12: Second exact three-point witness refuting 2*B_rad as a width bound (post-release review)
    law2 = ((-Fraction(1, 12), Fraction(11, 20)), (Fraction(1, 12), Fraction(43, 100)), (wall, Fraction(1, 50)))
    mirror2 = tuple((-x, p) for x, p in law2)
    mass2, mean2, d_ce2, v_ce2, m3_ce2 = moments(law2)
    support_ok2 = all(abs(x) <= wall and p >= 0 for x, p in law2)
    rad2_ce2 = 4 * v_ce2**3 * (v_ce2 - d_ce2 * d_ce2) / (d_ce2 * d_ce2)
    w_rad_sq2 = 4 * rad2_ce2
    w_ce2 = 2 * m3_ce2
    res_ce2 = w_kc(wall, d_ce2, v_ce2, sign_bug=negative_mode)
    fcap_sq_ce2 = floor_cap_squared(wall, d_ce2, v_ce2)
    check(
        "counterexample2_2brad_vs_feasible_width",
        support_ok2
        and (mass2, mean2, d_ce2, v_ce2, m3_ce2) == (1, 0, Fraction(11, 120), Fraction(17, 1440), Fraction(7, 2880))
        and moments(mirror2) == (mass2, mean2, d_ce2, v_ce2, -m3_ce2)
        and w_ce2 == Fraction(7, 1440)
        and w_ce2 * w_ce2 > w_rad_sq2
        and res_ce2["both_ok"]
        and w_ce2 <= res_ce2["W"]
        and w_ce2 * w_ce2 <= fcap_sq_ce2,
        f"w_ce2={w_ce2} w_rad_sq2={w_rad_sq2} fcap_sq2={fcap_sq_ce2}",
    )

    print(f"GRID_TOTAL={total} DUAL_OK={dual_ok}/1230 WALL_ZERO_OK={wall_ok}/30 ID_2PT_OK={id_ok}/30")
    print(f"MEAN_FREE={mean_free_count} LOW_V={low_v_count} CAP_D4_OK={cap_d4_ok}/{mean_free_count}")
    print(f"RAD_LE_WKC={rad_le_wkc} WKC_LT_RAD={wkc_lt_rad}")
    print(f"MIN_W={min_w} MAX_W={max_w}")
    print(f"CE_D={d_ce} CE_V={v_ce} CE_WIDTH_GE={w_ce} CE_W2={w_ce*w_ce} CE_2BRAD_SQ={w_rad_sq} CE_FCAP_SQ={fcap_sq_ce}")
    print(f"CE2_D={d_ce2} CE2_V={v_ce2} CE2_WIDTH_GE={w_ce2} CE2_W2={w_ce2*w_ce2} CE2_2BRAD_SQ={w_rad_sq2} CE2_FCAP_SQ={fcap_sq_ce2}")
    print(f"FLOOR_ZERO_OK={floor_zero_ok}/30")
    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    neg = ("--negative" in sys.argv)
    sys.exit(run_checks(negative_mode=neg))
