"""Exact rational verifier for the Cauchy-Schwarz split envelope U_cs(L, d, v)
with w_min(R, d, v) = max(d^2 R / (2(2R - d)), v - R d / 2), its exact switch
to the H73 high-variance bound at v = v_2pt,R = R^2 d / (2R - d) with strict
downward derivative jump, its exact boundary sharpness across [v_2pt,R, h],
its universal dominance over W_kc(L, d, v) across all 1,230 feasible grid
points, the post-release review counterexample refuting min(W_cs, 2*B_rad)
as a global width bound, and the exact gate C = 2a^2/(b-a) >= R for strictly
interior two-point upper extremizers.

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


def u_kc(L, d, v):
    R = Fraction(1) - L
    if v >= R * d / 4:
        return v * (2 * R - 2 * v / d)
    return R * (v + d * R / 8)


def w1(R, d):
    return d * d * R / (2 * (2 * R - d))


def u_cs_aff(L, d, v, perturb=False):
    R = Fraction(1) - L
    w = w1(R, d)
    if perturb:
        w = w + Fraction(1, 500)
    return R * v - R * w - 2 * w * w / d


def u_cs(L, d, v, perturb=False):
    R = Fraction(1) - L
    w_a = w1(R, d)
    w_b = v - R * d / 2
    w = w_a if w_a >= w_b else w_b
    if perturb:
        w = w + Fraction(1, 500)
    return R * v - R * w - 2 * w * w / d


def w_cs(L, d, v, perturb=False):
    R = Fraction(1) - L
    return u_cs(L, d, v, perturb=perturb) + u_cs(R, d, v, perturb=perturb)


def m3_2pt_sq(d, v):
    return 4 * v * v * v * (v - d * d) / (d * d)


def moments(law):
    return tuple(
        sum(p * f(y) for y, p in law)
        for f in (lambda y: 1, lambda y: y, abs, lambda y: y * y, lambda y: y * y * y)
    )


def verify_two_point_gate(a, b, wall, step):
    h = a * b / (a + b)
    v = a * b
    c = 2 * a * a / (b - a)
    k = c * b * b / (a * a)
    coeff_ok = (c * b * b == k * a * a) and (k - 2 * a == c + 2 * b)
    two = ((-a, h / a), (b, h / b))
    x = a + step
    p = h / x
    s = Fraction(1) - p
    z = (v - h * x - wall * h) / (h - wall * s)
    r = (h - z * s) / (wall - z)
    three = ((-x, p), (z, s - r), (wall, r))
    feas_ok = all(-wall <= y <= wall and wt > 0 for y, wt in three)
    old_m = moments(two)
    new_m = moments(three)
    mom_ok = (old_m[:4] == new_m[:4] == (1, 0, 2 * h, v))
    sep_ok = (new_m[4] < old_m[4]) if c > wall else (new_m[4] > old_m[4])
    return coeff_ok and feas_ok and mom_ok and sep_ok, c, old_m[4], new_m[4]


def upper_3pt_law(L, d, v):
    R = Fraction(1) - L
    h = d / 2
    a = v / h - R
    p_a = h / a
    p_R = h / R
    p_0 = Fraction(1) - p_a - p_R
    return ((-a, p_a), (Fraction(0), p_0), (R, p_R))


def lower_3pt_law(L, d, v):
    R = Fraction(1) - L
    h = d / 2
    b = v / h - L
    q_L = h / L
    q_b = h / b
    q_0 = Fraction(1) - q_L - q_b
    return ((-L, q_L), (Fraction(0), q_0), (b, q_b))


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

    # 1-2. Exact two-point boundary sharpness on all 30 slices for BOTH {-L, +x} and {-y, +R}
    sharp_L = 0
    sharp_R = 0
    jump_R_ok = 0
    jump_L_ok = 0
    range_3pt_ok = 0
    range_3pt_total = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            h = d / 2
            pL = d / (2 * L)
            px = Fraction(1) - pL
            x = d / (2 * px)
            vL = pL * L * L + px * x * x
            m3L = pL * (-L) * (-L) * (-L) + px * x * x * x
            l_cs = -u_cs(R, d, vL, perturb=negative_mode)
            if x <= R and vL == L * L * d / (2 * L - d) and l_cs == m3L:
                sharp_L += 1

            pR = d / (2 * R)
            py = Fraction(1) - pR
            y = d / (2 * py)
            vR = pR * R * R + py * y * y
            m3R = pR * R * R * R + py * (-y) * (-y) * (-y)
            u_c = u_cs(L, d, vR, perturb=negative_mode)
            if y <= L and vR == R * R * d / (2 * R - d) and u_c == m3R:
                sharp_R += 1

            # Derivative jump checks at R-wall and L-wall
            ld_R = R
            rd_R = 2 * R - 4 * vR / d
            expected_jump_R = R * (2 * R + d) / (2 * R - d)
            if (ld_R - rd_R) == (4 * vR / d - R) == expected_jump_R and expected_jump_R > 0:
                jump_R_ok += 1

            ld_L = L
            rd_L = 2 * L - 4 * vL / d
            expected_jump_L = L * (2 * L + d) / (2 * L - d)
            if (ld_L - rd_L) == (4 * vL / d - L) == expected_jump_L and expected_jump_L > 0:
                jump_L_ok += 1

            # Equality-range 3-point attaining laws across [v_2pt,R, h] and [max(v_L, v_R), h]
            for j in range(5):
                v_t = vR + Fraction(j, 4) * (h - vR)
                ulaw = upper_3pt_law(L, d, v_t)
                um = moments(ulaw)
                u_ok = (
                    all(-L <= pt <= R and wt >= 0 for pt, wt in ulaw)
                    and um[:4] == (1, 0, d, v_t)
                    and um[4] == u_cs(L, d, v_t, perturb=negative_mode)
                )
                range_3pt_total += 1
                if u_ok:
                    range_3pt_ok += 1

    check("sharp_2pt_left_30", sharp_L == 30, f"got {sharp_L}/30")
    check("sharp_2pt_right_30", sharp_R == 30, f"got {sharp_R}/30")

    # 3-8. Full 1,230-point sweep
    total = 0
    high_v = 0
    low_v = 0
    u_factor_ok = 0
    u_factor_total = 0
    u_le_ukc_all = 0
    w_le_wkc_all = 0
    w_lt_wkc_hv = 0
    w_affine_branch_ok = 0
    w_affine_branch_total = 0
    w_switch_branch_ok = 0
    w_switch_branch_total = 0
    rad_wins_hyb = 0
    cs_wins_hyb = 0
    ties_hyb = 0
    max_gain = Fraction(-1)
    max_gain_pt = None
    max_hyb_sq = Fraction(-1)
    max_hyb_pt = None

    for L in means:
        R = Fraction(1) - L
        maxLR = max(L, R)
        for r in ratios:
            d = r * 2 * L * R
            v2ptR = R * R * d / (2 * R - d)
            v2ptL = L * L * d / (2 * L - d)
            vmin = v_feas_min(L, d)
            w1R = w1(R, d)
            w1L = w1(L, d)
            C_ld = (R * w1R + 2 * w1R * w1R / d) + (L * w1L + 2 * w1L * w1L / d)
            for j in range(41):
                v = vmin + Fraction(j, 40) * (v2ptR - vmin)
                total += 1
                ukc_u = u_kc(L, d, v)
                ukc_l = u_kc(R, d, v)
                ucs_u = u_cs(L, d, v, perturb=negative_mode)
                ucs_l = u_cs(R, d, v, perturb=negative_mode)
                Wkc = ukc_u + ukc_l
                Wcs = ucs_u + ucs_l
                rad_sq = 4 * m3_2pt_sq(d, v)

                if ucs_u <= ukc_u:
                    u_le_ukc_all += 1
                if Wcs <= Wkc:
                    w_le_wkc_all += 1

                if v >= R * d / 4:
                    u_factor_total += 1
                    diff_u = ukc_u - ucs_u
                    expected_u = (v2ptR - v) * (2 * (w1R + v) / d)
                    if diff_u == expected_u:
                        u_factor_ok += 1

                if v <= min(v2ptL, v2ptR):
                    w_affine_branch_total += 1
                    if Wcs == v - C_ld:
                        w_affine_branch_ok += 1
                else:
                    w_switch_branch_total += 1
                    expected_sw = u_cs_aff(L, d, v, perturb=negative_mode) + v * (2 * L - 2 * v / d)
                    if Wcs == expected_sw:
                        w_switch_branch_ok += 1

                if v >= maxLR * d / 4:
                    high_v += 1
                    if Wcs < Wkc:
                        w_lt_wkc_hv += 1
                    gain = Wkc - Wcs
                    if gain > max_gain:
                        max_gain = gain
                        max_gain_pt = (L, d, v, Wkc, Wcs)
                else:
                    low_v += 1

                if rad_sq < Wcs * Wcs:
                    rad_wins_hyb += 1
                    hyb_sq = rad_sq
                elif rad_sq > Wcs * Wcs:
                    cs_wins_hyb += 1
                    hyb_sq = Wcs * Wcs
                else:
                    ties_hyb += 1
                    hyb_sq = Wcs * Wcs

                if hyb_sq > max_hyb_sq:
                    max_hyb_sq = hyb_sq
                    max_hyb_pt = (L, d, v)

    check("grid_total_1230", total == 1230, f"got {total}")
    check("u_cs_le_u_kc_1230", u_le_ukc_all == 1230, f"got {u_le_ukc_all}/1230")
    check("w_cs_le_w_kc_1230", w_le_wkc_all == 1230, f"got {w_le_wkc_all}/1230")
    check("u_factor_all_high_L", u_factor_ok == u_factor_total, f"got {u_factor_ok}/{u_factor_total}")
    check("w_affine_branch_ok", w_affine_branch_ok == w_affine_branch_total, f"got {w_affine_branch_ok}/{w_affine_branch_total}")
    check("w_switch_branch_ok", w_switch_branch_ok == w_switch_branch_total, f"got {w_switch_branch_ok}/{w_switch_branch_total}")

    # 9-10. Explicit showcase witness (L=1/5, R=4/5, d=4/15, v=2/25)
    L_w, d_w, v_w = Fraction(1, 5), Fraction(4, 15), Fraction(2, 25)
    R_w = Fraction(1) - L_w
    u_w = u_cs(L_w, d_w, v_w, perturb=negative_mode)
    l_w = -u_cs(R_w, d_w, v_w, perturb=negative_mode)
    Wcs_w = u_w - l_w
    Wkc_w = u_kc(L_w, d_w, v_w) + u_kc(R_w, d_w, v_w)
    check(
        "witness_max_gain",
        Wcs_w == Fraction(86, 3125)
        and Wkc_w == Fraction(8, 125)
        and Wkc_w - Wcs_w == Fraction(114, 3125)
        and u_w - l_w == Wcs_w,
        f"u={u_w}, l={l_w}, Wcs={Wcs_w}, Wkc={Wkc_w}",
    )

    pL = d_w / (2 * L_w)
    m0 = Fraction(1) - pL
    m1 = d_w / 2
    m2 = v_w - L_w * d_w / 2
    x_pt = (R_w * m1 - m2) / (R_w * m0 - m1)
    px = (R_w * m0 - m1) / (R_w - x_pt)
    pR = m0 - px
    m3_pt = pL * (-L_w) ** 3 + px * x_pt ** 3 + pR * R_w ** 3
    check(
        "witness_3pt_valid",
        pL + px + pR == 1
        and pL >= 0 and px >= 0 and pR >= 0
        and pL * (-L_w) + px * x_pt + pR * R_w == 0
        and pL * L_w + px * x_pt + pR * R_w == d_w
        and pL * L_w * L_w + px * x_pt * x_pt + pR * R_w * R_w == v_w
        and l_w <= m3_pt <= u_w,
        f"m3={m3_pt}, l={l_w}, u={u_w}",
    )

    # 11. Numerical comparison range check (values only; not a valid width bound)
    scale = 1000000
    max_hyb_scaled = isqrt((max_hyb_sq.numerator * scale * scale) // max_hyb_sq.denominator)
    check("max_num_cmp_le_1_16", max_hyb_sq <= Fraction(1, 256), f"got {max_hyb_sq}")

    # 12. Inherited post-release review counterexample showing min(W_cs, 2*B_rad) fails as a width bound
    wall = Fraction(1, 2)
    ce_law = ((-Fraction(1, 6), Fraction(2, 3)), (Fraction(1, 6), Fraction(1, 6)), (wall, Fraction(1, 6)))
    ce_mass, ce_mean, ce_d, ce_v, ce_skew = moments(ce_law)
    ce_ok = (
        (ce_mass, ce_mean, ce_d, ce_v, ce_skew) == (1, 0, Fraction(2, 9), Fraction(7, 108), Fraction(1, 54))
        and (2 * ce_skew) ** 2 > 4 * m3_2pt_sq(ce_d, ce_v)
        and 2 * ce_skew <= w_cs(wall, ce_d, ce_v, perturb=negative_mode)
    )
    check("counterexample_hybrid_not_bound", ce_ok, f"ce_skew={ce_skew}")

    # 13. Exact interior two-point upper-extremizer gate: both C > R and C < R sides
    g_hi_ok, c_hi, old_hi, new_hi = verify_two_point_gate(Fraction(1, 5), Fraction(1, 4), wall, Fraction(1, 1000))
    g_lo_ok, c_lo, old_lo, new_lo = verify_two_point_gate(Fraction(1, 10), Fraction(1, 4), wall, Fraction(1, 1000))
    check("exact_two_point_gate_both_sides", g_hi_ok and g_lo_ok and c_hi > wall and c_lo < wall,
          f"hi=({g_hi_ok},{c_hi}) lo=({g_lo_ok},{c_lo})")

    # 14. Asymmetric equality-range witness (L=2/5, R=3/5, d=1/5, v=9/100) + 150-point [v_2pt,R, h] sweep
    La, da, va = Fraction(2, 5), Fraction(1, 5), Fraction(9, 100)
    Ra = Fraction(1) - La
    ulaw_a = upper_3pt_law(La, da, va)
    llaw_a = lower_3pt_law(La, da, va)
    um_a = moments(ulaw_a)
    lm_a = moments(llaw_a)
    asym_ok = (
        ulaw_a == ((-Fraction(3, 10), Fraction(1, 3)), (Fraction(0), Fraction(1, 2)), (Fraction(3, 5), Fraction(1, 6)))
        and llaw_a == ((-Fraction(2, 5), Fraction(1, 4)), (Fraction(0), Fraction(11, 20)), (Fraction(1, 2), Fraction(1, 5)))
        and um_a == (1, 0, da, va, Fraction(27, 1000))
        and lm_a == (1, 0, da, va, Fraction(9, 1000))
        and um_a[4] == u_cs(La, da, va, perturb=negative_mode)
        and lm_a[4] == -u_cs(Ra, da, va, perturb=negative_mode)
        and (um_a[4] - lm_a[4]) == Fraction(9, 500) == w_cs(La, da, va, perturb=negative_mode)
        and range_3pt_ok == range_3pt_total
    )
    check("asymmetric_equality_range_witness", asym_ok, f"u={um_a[4]}, l={lm_a[4]}, range={range_3pt_ok}/{range_3pt_total}")

    # 15. Strict downward derivative jump at both R-wall and L-wall across all 30 slices
    check("wall_derivative_jumps_60", jump_R_ok == 30 and jump_L_ok == 30, f"R={jump_R_ok}/30 L={jump_L_ok}/30")

    print(f"GRID_TOTAL={total}")
    print(f"HIGH_V={high_v}")
    print(f"LOW_V={low_v}")
    print(f"SHARP_L={sharp_L}")
    print(f"SHARP_R={sharp_R}")
    print(f"RANGE_3PT={range_3pt_ok}/{range_3pt_total}")
    print(f"WALL_JUMPS_R={jump_R_ok}/30")
    print(f"WALL_JUMPS_L={jump_L_ok}/30")
    print(f"U_FACTOR={u_factor_ok}/{u_factor_total}")
    print(f"U_LE_UKC={u_le_ukc_all}")
    print(f"W_LE_WKC_ALL={w_le_wkc_all}")
    print(f"W_LT_WKC_HV={w_lt_wkc_hv}")
    print(f"AFFINE_BRANCH={w_affine_branch_ok}/{w_affine_branch_total}")
    print(f"SWITCH_BRANCH={w_switch_branch_ok}/{w_switch_branch_total}")
    print(f"NUM_CMP_RAD_LT_CS={rad_wins_hyb}")
    print(f"NUM_CMP_CS_LT_RAD={cs_wins_hyb}")
    print(f"NUM_CMP_TIES={ties_hyb}")
    print(f"MAX_GAIN={max_gain} AT=L:{max_gain_pt[0]},d:{max_gain_pt[1]},v:{max_gain_pt[2]},Wkc:{max_gain_pt[3]},Wcs:{max_gain_pt[4]}")
    print(f"MAX_NUM_CMP_SQ={max_hyb_sq} FLOOR_1E6={max_hyb_scaled} AT=L:{max_hyb_pt[0]},d:{max_hyb_pt[1]},v:{max_hyb_pt[2]}")
    print(f"WITNESS_U={u_w},WITNESS_L={l_w},WITNESS_WCS={Wcs_w},WITNESS_WKC={Wkc_w}")
    print(f"WITNESS_3PT_X={x_pt},PL={pL},PX={px},PR={pR},M3={m3_pt}")
    print(f"ASYM_WITNESS U={um_a[4]} L={lm_a[4]} WIDTH={um_a[4]-lm_a[4]}")
    print(f"GATE_HI C={c_hi} M3_OLD={old_hi} M3_NEW={new_hi}")
    print(f"GATE_LO C={c_lo} M3_OLD={old_lo} M3_NEW={new_lo}")
    print(f"PASSED={passed} FAILED={failed}")

    if failed > 0:
        return 2 if negative_mode else 1
    return 0


if __name__ == "__main__":
    neg = ("--negative" in sys.argv)
    sys.exit(run_checks(negative_mode=neg))
