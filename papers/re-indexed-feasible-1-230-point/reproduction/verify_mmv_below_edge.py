"""Exact rational verifier for the re-indexed feasible 1,230-point sweep
and Stern-Brocot rational enclosing brackets on the interior two-point
branch of bounded-support mean-MAD-variance third-moment envelopes.

Uses strictly fractions.Fraction, math.isqrt, and sys. Zero floating-point
literals, zero assert statements, zero radicals.
"""

from fractions import Fraction
from math import isqrt
import sys


def v_feas_min(L, d):
    R = Fraction(1) - L
    if d <= min(L, R):
        return d * d, "CS"
    if d > L:
        return L * L * d / (2 * L - d), "V2L"
    return R * R * d / (2 * R - d), "V2R"


def is_exact_rational_square(x):
    if x < 0:
        return False
    if x == 0:
        return True
    rn = isqrt(x.numerator)
    rd = isqrt(x.denominator)
    return (rn * rn == x.numerator) and (rd * rd == x.denominator)


def decimal_sqrt_bracket(x, k):
    M = 10 ** k
    scaled = x * (M * M)
    n = isqrt(scaled.numerator // scaled.denominator)
    ell = Fraction(n, M)
    if ell * ell == x:
        return ell, ell
    return ell, Fraction(n + 1, M)


def sb_width_bracket(x, h):
    """Exact Stern-Brocot rational bracket [lo, hi] enclosing sqrt(x)
    with width hi - lo <= h, using pure integer arithmetic."""
    if is_exact_rational_square(x):
        r = Fraction(isqrt(x.numerator), isqrt(x.denominator))
        return r, r
    fl = isqrt(x.numerator // x.denominator)
    lo_n, lo_d = fl, 1
    hi_n, hi_d = fl + 1, 1
    while Fraction(hi_n, hi_d) - Fraction(lo_n, lo_d) > h:
        mn, md = lo_n + hi_n, lo_d + hi_d
        m = Fraction(mn, md)
        if m * m < x:
            lo_n, lo_d = mn, md
        else:
            hi_n, hi_d = mn, md
    return Fraction(lo_n, lo_d), Fraction(hi_n, hi_d)


def left_clipped_ok(L, d, v):
    R = Fraction(1) - L
    p1 = d / (2 * L)
    MR = Fraction(1) - p1
    m1R = d / 2
    m2R = v - d * L / 2
    alpha1 = R * MR - m1R
    alpha2 = R * R * MR - 2 * R * m1R + m2R
    y2 = R - alpha2 / alpha1
    p3 = (m2R - y2 * m1R) / (R * (R - y2))
    p2 = (R * m1R - m2R) / (y2 * (R - y2))
    c0 = R * y2 * y2
    c3 = R + 2 * y2
    Q_mL = -L * L - (c3 + L) * L + c0 / L
    return (
        p1 + p2 + p3 == 1
        and -L * p1 + y2 * p2 + R * p3 == 0
        and L * p1 + y2 * p2 + R * p3 == d
        and L * L * p1 + y2 * y2 * p2 + R * R * p3 == v
        and p1 > 0
        and p2 > 0
        and p3 >= 0
        and Fraction(0) < y2 < R
        and Q_mL >= 0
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
    h_target = Fraction(1, 1000)

    counts = {
        "BELOW_EDGE_INTERIOR_2PT": 0,
        "CERTIFIED_RIGHT_INTERIOR": 0,
        "EXACT_CAUCHY_SCHWARZ": 0,
        "EXACT_LEFT_2PT": 0,
        "EXACT_RIGHT_2PT": 0,
        "LEFT_CLIPPED_3PT": 0,
    }
    lc_ok = 0
    bei_sound = 0
    bei_sb_beats_dec = 0
    bei_sb_beats_dec_irrat = 0
    bei_irrat = 0
    bei_max_q_sum_dec = 0
    bei_max_q_sum_sb = 0
    bei_exact_sq = 0
    support_ok = 0
    support_tot = 0

    # Negative-control target: corrupt M3 factor 4 -> 3 when --negative is passed
    m3_factor = 3 if negative_mode else 4

    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            vmin, kind = v_feas_min(L, d)
            v2ptR = R * R * d / (2 * R - d)
            K = 4 * R * (2 * R - d)
            C0 = R**4 + 4 * R**3 * d
            S_L = R * (R - 2 * d) + 2 * L * (2 * R - d)
            B = d * (d * d + 4 * R * d - R * R)
            C = R * R * d**3
            for j in range(41):
                v = vmin + Fraction(j, 40) * (v2ptR - vmin)
                if v == vmin and kind == "CS":
                    tag = "EXACT_CAUCHY_SCHWARZ"
                elif v == v2ptR:
                    tag = "EXACT_RIGHT_2PT"
                elif v == vmin and kind == "V2L":
                    tag = "EXACT_LEFT_2PT"
                else:
                    D = C0 - K * v
                    if S_L <= 0 or D > S_L * S_L:
                        tag = "LEFT_CLIPPED_3PT"
                        if left_clipped_ok(L, d, v):
                            lc_ok += 1
                    else:
                        Pv = -4 * R * v * v + B * v + C
                        if Pv < 0:
                            tag = "CERTIFIED_RIGHT_INTERIOR"
                        else:
                            tag = "BELOW_EDGE_INTERIOR_2PT"
                            b_ok = (R >= v / d) and (R * R - 2 * v * R / d + v >= 0)
                            a_ok = (L >= v / d) or (L * L - 2 * v * L / d + v <= 0)
                            support_tot += 1
                            if a_ok and b_ok:
                                support_ok += 1

                            M3 = m3_factor * v * v * v * (v - d * d) / (d * d)
                            M3_true = 4 * v * v * v * (v - d * d) / (d * d)
                            is_sq = is_exact_rational_square(M3_true)
                            if is_sq:
                                bei_exact_sq += 1
                            else:
                                bei_irrat += 1
                            ed, ud = decimal_sqrt_bracket(M3, 3)
                            es, us = sb_width_bracket(M3, h_target)
                            sound_d = (ed * ed <= M3_true <= ud * ud) and (ud - ed <= h_target)
                            sound_s = (es * es <= M3_true <= us * us) and (us - es <= h_target)
                            if sound_d and sound_s:
                                bei_sound += 1
                            q_dec = ed.denominator + ud.denominator
                            q_sb = es.denominator + us.denominator
                            if q_sb < q_dec:
                                bei_sb_beats_dec += 1
                                if not is_sq:
                                    bei_sb_beats_dec_irrat += 1
                            if q_dec > bei_max_q_sum_dec:
                                bei_max_q_sum_dec = q_dec
                            if q_sb > bei_max_q_sum_sb:
                                bei_max_q_sum_sb = q_sb
                counts[tag] += 1

    total = sum(counts.values())
    check("grid_total_1230", total == 1230, f"got {total}")
    check(
        "exact_reindexed_counts",
        counts["BELOW_EDGE_INTERIOR_2PT"] == 305
        and counts["CERTIFIED_RIGHT_INTERIOR"] == 757
        and counts["EXACT_CAUCHY_SCHWARZ"] == 63
        and counts["EXACT_LEFT_2PT"] == 6
        and counts["EXACT_RIGHT_2PT"] == 69
        and counts["LEFT_CLIPPED_3PT"] == 30,
        f"counts={counts}",
    )
    check("all_30_pocket_certified", lc_ok == 30, f"lc_ok={lc_ok}/30")
    check("all_305_support_feasible", support_ok == 305 and support_tot == 305, f"{support_ok}/{support_tot}")
    check("all_305_brackets_sound", bei_sound == 305, f"sound={bei_sound}/305")
    check("exact_sq_count_19", bei_exact_sq == 19, f"exact_sq={bei_exact_sq}")

    # Exact rational square witness: (L, d, v) = (1/2, 1/4, 1/15) -> {-1/5, +1/3}, mu3 = 2/225
    d_sq, v_sq = Fraction(1, 4), Fraction(1, 15)
    M3_sq = m3_factor * v_sq * v_sq * v_sq * (v_sq - d_sq * d_sq) / (d_sq * d_sq)
    a_sq, b_sq = Fraction(1, 5), Fraction(1, 3)
    check(
        "exact_sq_witness_1_2_1_4_1_15",
        is_exact_rational_square(M3_sq)
        and M3_sq == Fraction(2, 225) * Fraction(2, 225)
        and a_sq * b_sq == v_sq
        and 2 * a_sq * b_sq / (a_sq + b_sq) == d_sq
        and v_sq * (b_sq - a_sq) == Fraction(2, 225),
        f"M3_sq={M3_sq}",
    )

    # Irrational Stern-Brocot witness: (L=3/10, r=2/3, j=3) -> [1/105, 1/104], qsum=209
    Lw, rw = Fraction(3, 10), Fraction(2, 3)
    Rw = Fraction(1) - Lw
    dw = rw * 2 * Lw * Rw
    vmw, _ = v_feas_min(Lw, dw)
    v2rw = Rw * Rw * dw / (2 * Rw - dw)
    vw = vmw + Fraction(3, 40) * (v2rw - vmw)
    M3w = m3_factor * vw * vw * vw * (vw - dw * dw) / (dw * dw)
    edw, udw = decimal_sqrt_bracket(M3w, 3)
    esw, usw = sb_width_bracket(M3w, h_target)
    check(
        "witness_sb_strict_saving",
        esw == Fraction(1, 105)
        and usw == Fraction(1, 104)
        and esw * esw <= M3w <= usw * usw
        and usw - esw <= h_target
        and (esw.denominator + usw.denominator) < (edw.denominator + udw.denominator),
        f"dec=[{edw},{udw}] sb=[{esw},{usw}]",
    )
    check(
        "sb_beats_dec_irrat_280",
        bei_irrat == 286 and bei_sb_beats_dec_irrat == 280 and bei_sb_beats_dec == 281,
        f"irrat={bei_sb_beats_dec_irrat}/{bei_irrat} total={bei_sb_beats_dec}/305",
    )

    print(f"GRID_TOTAL={total} COUNTS={counts}")
    print(f"LC_OK={lc_ok}/30 SUPPORT_OK={support_ok}/{support_tot} BEI_SOUND={bei_sound}/305 EXACT_SQ={bei_exact_sq}")
    print(f"SB_BEATS_DEC_IRRAT={bei_sb_beats_dec_irrat}/{bei_irrat} SB_BEATS_DEC_ALL={bei_sb_beats_dec}/305 MAX_Q_SUM_DEC={bei_max_q_sum_dec} MAX_Q_SUM_SB={bei_max_q_sum_sb}")
    print(f"WITNESS: dw={dw} vw={vw} dec=[{edw},{udw}] sb=[{esw},{usw}]")
    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    neg = ("--negative" in sys.argv)
    sys.exit(run_checks(negative_mode=neg))
