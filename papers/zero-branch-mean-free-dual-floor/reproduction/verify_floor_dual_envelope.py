"""Exact rational verifier for the mean-free dual-floor width envelope
W_fl(d, v) = (1 + 4d)*(v - d^2) + 4*d^2*sqrt(v - d^2) across the entire
feasible trapezoid T_L = {(d, v): 0 < d <= 2LR, v_min(L, d) <= v <= d/2},
its exact slack-certificate identities on [-L, 0] and [0, R], its
three-way comparison against W_kc(L, d, v) and W_cs(L, d, v) (both raw
1,230-point and de-duplicated 1,150-point grids, separating strict winners
from ties at v = d^2), and the asymmetric tightening U_fl^tight when d >= R or d >= L.

Uses strictly fractions.Fraction, math.isqrt, and sys. Zero floating-point
literals, zero assert statements, zero disk writes.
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


def frac_sqrt_bounds(x, scale=10**14):
    """Return exact Fractions (lo, hi) with lo <= sqrt(x) <= hi."""
    if x == 0:
        return Fraction(0), Fraction(0)
    num = x.numerator * scale * scale
    den = x.denominator
    k = isqrt(num // den)
    lo = Fraction(k, scale)
    if k * k * den == num:
        return lo, lo
    return lo, Fraction(k + 1, scale)


def u_kc(L, d, v):
    R = Fraction(1) - L
    if v >= R * d / 4:
        return v * (2 * R - 2 * v / d)
    return R * (v + d * R / 8)


def w_kc(L, d, v):
    R = Fraction(1) - L
    return u_kc(L, d, v) + u_kc(R, d, v)


def u_fl_bounds(L, d, v, sign_bug=False):
    R = Fraction(1) - L
    dv = v - d * d
    lo, hi = frac_sqrt_bounds(dv)
    coeff = (R - 2 * d) if sign_bug else (R + 2 * d)
    return (coeff * dv + 2 * d * d * lo, coeff * dv + 2 * d * d * hi)


def w_fl_bounds(d, v, sign_bug=False):
    dv = v - d * d
    lo, hi = frac_sqrt_bounds(dv)
    coeff = (1 - 4 * d) if sign_bug else (1 + 4 * d)
    return (coeff * dv + 4 * d * d * lo, coeff * dv + 4 * d * d * hi)


def u_fl_tight_bounds(L, d, v, sign_bug=False):
    """Exact asymmetric tightening when d >= R (Case 1 interval [d, R] empty)."""
    R = Fraction(1) - L
    if d >= R:
        dv = v - d * d
        lo, hi = frac_sqrt_bounds(dv)
        return (2 * d * d * lo, 2 * d * d * hi)
    return u_fl_bounds(L, d, v, sign_bug=sign_bug)


def w_fl_tight_bounds(L, d, v, sign_bug=False):
    R = Fraction(1) - L
    u_l = u_fl_tight_bounds(L, d, v, sign_bug=sign_bug)
    u_r = u_fl_tight_bounds(R, d, v, sign_bug=sign_bug)
    return (u_l[0] + u_r[0], u_l[1] + u_r[1])


def w_cs_bounds(M, d, v):
    dv = v - d * d
    lo, hi = frac_sqrt_bounds(v * dv)
    return (2 * (M + d) * lo, 2 * (M + d) * hi)


def check_dual_slack(L, d, delta, sign_bug=False, tight=False):
    """Verify phi_delta(y) - y^3 >= 0 on sample points in [-L, 0] and [0, R],
    and verify exact algebraic identities on both half-intervals.
    When tight=True and d >= R, uses lambda = d^4 / delta (Remark 1(ii))."""
    R = Fraction(1) - L
    if tight and d >= R and not sign_bug:
        lam = d**4 / delta
    else:
        lam = (R - 2 * d if sign_bug else R + 2 * d) + d**4 / delta
    ok = (lam >= 0) and (delta > 0)
    pts_neg = [-L * Fraction(k, 8) for k in range(9)]
    if d <= L:
        pts_neg.append(-d)
    pts_pos = [R * Fraction(k, 8) for k in range(9)]
    if d <= R:
        pts_pos.append(d)
    for y in pts_neg:
        phi = d * d * y + lam * (-y - d) ** 2 + delta
        if phi - y**3 < 0:
            ok = False
        u = -y
        if u <= d:
            k = d - u
            rhs = k * (d - k) * (2 * d - k)
            bound = 2 * d * d * k - 2 * d * k * k
            if rhs > bound:
                ok = False
            if lam * k * k + delta - bound < 0:
                ok = False
    for y in pts_pos:
        phi = d * d * y + lam * (y - d) ** 2 + delta
        if phi - y**3 < 0:
            ok = False
        if y >= d and not (tight and d >= R and not sign_bug):
            h = y - d
            lhs = lam * h * h + delta - h * (2 * d * d + (R + 2 * d) * h)
            exact_sq = (d * d * h - delta) ** 2 / delta
            if (not sign_bug) and (lhs != exact_sq or lhs < 0):
                ok = False
    return ok


def moments(law):
    return tuple(
        sum(w * fn(x) for x, w in law)
        for fn in (lambda x: 1, lambda x: x, abs, lambda x: x * x, lambda x: x * x * x)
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

    total = 0
    slack_ok = 0
    add_ok = 0
    fl_lt_kc = 0
    fl_lt_cs = 0
    win_fl_strict = 0
    win_tie0 = 0
    win_cs = 0
    win_kc = 0
    ambig = 0

    seen = set()
    uniq_total = 0
    uniq_fl_lt_kc = 0
    uniq_fl_lt_cs = 0
    uniq_win_fl_strict = 0
    uniq_win_tie0 = 0
    uniq_win_cs = 0
    uniq_win_kc = 0

    tight_raw = 0
    tight_uniq = 0
    t_win_fl_strict = 0
    t_win_tie0 = 0
    t_win_cs = 0
    t_win_kc = 0
    ut_win_fl_strict = 0
    ut_win_tie0 = 0
    ut_win_cs = 0
    ut_win_kc = 0
    t_ambig = 0
    tight_slack_raw = 0
    tight_slack_uniq = 0

    for L in means:
        R = Fraction(1) - L
        M = max(L, R)
        for r in ratios:
            d = r * 2 * L * R
            vmin = v_feas_min(L, d)
            v2ptR = R * R * d / (2 * R - d)
            for j in range(41):
                v = vmin + Fraction(j, 40) * (v2ptR - vmin)
                key = (L, d, v)
                is_new = key not in seen
                seen.add(key)
                total += 1
                if is_new:
                    uniq_total += 1
                dv = v - d * d
                lo_s, hi_s = frac_sqrt_bounds(dv)
                delta = d * d * (hi_s if hi_s > 0 else Fraction(1, 1000))
                if check_dual_slack(L, d, delta, sign_bug=negative_mode) and check_dual_slack(R, d, delta, sign_bug=negative_mode):
                    slack_ok += 1
                u_l = u_fl_bounds(L, d, v, sign_bug=negative_mode)
                u_r = u_fl_bounds(R, d, v, sign_bug=negative_mode)
                w_f = w_fl_bounds(d, v, sign_bug=negative_mode)
                if u_l[0] + u_r[0] == w_f[0] and u_l[1] + u_r[1] == w_f[1]:
                    add_ok += 1
                wk = w_kc(L, d, v)
                wc = w_cs_bounds(M, d, v)
                if w_f[1] < wk:
                    fl_lt_kc += 1
                    if is_new:
                        uniq_fl_lt_kc += 1
                elif not (w_f[0] >= wk):
                    ambig += 1
                if w_f[1] < wc[0]:
                    fl_lt_cs += 1
                    if is_new:
                        uniq_fl_lt_cs += 1
                elif not (w_f[0] >= wc[1]):
                    ambig += 1
                if w_f[1] < wk and w_f[1] < wc[0]:
                    win_fl_strict += 1
                    if is_new:
                        uniq_win_fl_strict += 1
                elif wc[1] < wk and wc[1] < w_f[0]:
                    win_cs += 1
                    if is_new:
                        uniq_win_cs += 1
                elif wk < wc[0] and wk < w_f[0]:
                    win_kc += 1
                    if is_new:
                        uniq_win_kc += 1
                else:
                    if w_f == (0, 0) and wc == (0, 0) and wk > 0:
                        win_tie0 += 1
                        if is_new:
                            uniq_win_tie0 += 1
                    else:
                        ambig += 1

                # Tightened envelope W_fl^tight (d >= R or d >= L)
                if d >= R or d >= L:
                    tight_raw += 1
                    if is_new:
                        tight_uniq += 1
                    if check_dual_slack(L, d, delta, sign_bug=negative_mode, tight=True) and check_dual_slack(R, d, delta, sign_bug=negative_mode, tight=True):
                        tight_slack_raw += 1
                        if is_new:
                            tight_slack_uniq += 1
                w_ft = w_fl_tight_bounds(L, d, v, sign_bug=negative_mode)
                if w_ft[1] < wk and w_ft[1] < wc[0]:
                    t_win_fl_strict += 1
                    if is_new:
                        ut_win_fl_strict += 1
                elif wc[1] < wk and wc[1] < w_ft[0]:
                    t_win_cs += 1
                    if is_new:
                        ut_win_cs += 1
                elif wk < wc[0] and wk < w_ft[0]:
                    t_win_kc += 1
                    if is_new:
                        ut_win_kc += 1
                else:
                    if w_ft == (0, 0) and wc == (0, 0) and wk > 0:
                        t_win_tie0 += 1
                        if is_new:
                            ut_win_tie0 += 1
                    else:
                        t_ambig += 1

    check("grid_total_1230_uniq_1150", total == 1230 and uniq_total == 1150, f"got {total}/{uniq_total}")
    check("dual_slack_all_1230", slack_ok == 1230, f"got {slack_ok}/1230")
    check("mean_free_additivity_1230", add_ok == 1230, f"got {add_ok}/1230")
    check("zero_interval_ambiguity", ambig == 0, f"ambig={ambig}")
    check("fl_beats_kc_671_591", fl_lt_kc == 671 and uniq_fl_lt_kc == 591, f"got {fl_lt_kc}/{uniq_fl_lt_kc}")
    check("fl_beats_cs_701_661", fl_lt_cs == 701 and uniq_fl_lt_cs == 661, f"got {fl_lt_cs}/{uniq_fl_lt_cs}")
    check(
        "tri_winners_split",
        (win_fl_strict, win_tie0, win_cs, win_kc) == (474, 63, 172, 521)
        and (uniq_win_fl_strict, uniq_win_tie0, uniq_win_cs, uniq_win_kc) == (434, 23, 172, 521),
        f"raw={(win_fl_strict, win_tie0, win_cs, win_kc)} uniq={(uniq_win_fl_strict, uniq_win_tie0, uniq_win_cs, uniq_win_kc)}",
    )

    # Check 8: Exact floor collapse at v = d^2 for the 23 eligible (L, d) pairs with d <= min(L, R)
    floor_pairs = 0
    floor_zero = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            if d <= min(L, R):
                floor_pairs += 1
                if w_fl_bounds(d, d * d, sign_bug=negative_mode) == (0, 0):
                    floor_zero += 1
    check("floor_collapse_all_eligible_23", floor_pairs == 23 and floor_zero == floor_pairs,
          f"{floor_zero}/{floor_pairs}")

    # Check 9: Exact witness 1 (L=R=1/2, d=11/120, v=17/1440) -> W_fl < W_cs < W_kc
    wall = Fraction(1, 2)
    law1 = ((-Fraction(1, 12), Fraction(11, 20)), (Fraction(1, 12), Fraction(43, 100)), (wall, Fraction(1, 50)))
    m0, m1, d1, v1, m3_1 = moments(law1)
    w_true1 = 2 * m3_1
    wf1 = w_fl_bounds(d1, v1, sign_bug=negative_mode)
    wc1 = w_cs_bounds(wall, d1, v1)
    wk1 = w_kc(wall, d1, v1)
    check(
        "witness_11_120_17_1440_fl_strictly_best",
        (m0, m1, d1, v1, m3_1) == (1, 0, Fraction(11, 120), Fraction(17, 1440), Fraction(7, 2880))
        and w_true1 <= wf1[0] and wf1[1] < wc1[0] and wc1[1] < wk1,
        f"w_true={w_true1} wf={wf1} wc={wc1} wk={wk1}",
    )

    # Check 10: Exact witness 2 (L=R=1/2, d=2/9, v=7/108) -> true width >= 1/27 <= W_cs < W_fl < W_kc
    law2 = ((-Fraction(1, 6), Fraction(2, 3)), (Fraction(1, 6), Fraction(1, 6)), (wall, Fraction(1, 6)))
    m0, m1, d2, v2, m3_2 = moments(law2)
    w_true2 = 2 * m3_2
    wf2 = w_fl_bounds(d2, v2, sign_bug=negative_mode)
    wc2 = w_cs_bounds(wall, d2, v2)
    wk2 = w_kc(wall, d2, v2)
    check(
        "witness_2_9_7_108_cs_strictly_best",
        (m0, m1, d2, v2, m3_2) == (1, 0, Fraction(2, 9), Fraction(7, 108), Fraction(1, 54))
        and w_true2 <= wc2[0] and wc2[1] < wf2[0] and wf2[1] < wk2,
        f"w_true={w_true2} wc={wc2} wf={wf2} wk={wk2}",
    )

    # Check 11: Combined dual-collapse envelope W_tri vanishes on both v=d^2 (eligible) and v=d/2 (all 30 pairs)
    wall_zero = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            if w_kc(L, d, d / 2) == 0:
                wall_zero += 1
    check("combined_dual_collapse_wall_30", wall_zero == 30 and floor_zero == floor_pairs,
          f"wall={wall_zero}/30 floor={floor_zero}/{floor_pairs}")

    print(f"GRID_RAW={total} GRID_UNIQ={uniq_total} SLACK_OK={slack_ok}/1230 ADD_OK={add_ok}/1230 AMBIG={ambig}")
    print(f"FL_LT_KC={fl_lt_kc}/1230 ({uniq_fl_lt_kc}/1150) FL_LT_CS={fl_lt_cs}/1230 ({uniq_fl_lt_cs}/1150)")
    print(f"TRI_RAW FL_STRICT={win_fl_strict} TIE0={win_tie0} CS={win_cs} KC={win_kc}")
    print(f"TRI_UNIQ FL_STRICT={uniq_win_fl_strict} TIE0={uniq_win_tie0} CS={uniq_win_cs} KC={uniq_win_kc}")
    print(f"FLOOR_ZERO={floor_zero}/{floor_pairs} WALL_ZERO={wall_zero}/30")
    print(f"W1_TRUE={w_true1} W1_KC={wk1}")
    # Check 12: Asymmetric tightening (Open Question 1 settled)
    check(
        "tight_tri_winners_split",
        t_ambig == 0
        and tight_uniq == 289
        and (ut_win_fl_strict, ut_win_tie0, ut_win_cs, ut_win_kc) == (446, 23, 170, 511)
        and (t_win_fl_strict, t_win_tie0, t_win_cs, t_win_kc) == (486, 63, 170, 511),
        f"tight_raw={tight_raw} tight_uniq={tight_uniq} t_ambig={t_ambig} "
        f"raw={(t_win_fl_strict, t_win_tie0, t_win_cs, t_win_kc)} "
        f"uniq={(ut_win_fl_strict, ut_win_tie0, ut_win_cs, ut_win_kc)}",
    )

    # Check 13: Tight-mode dual slack certificate across all eligible tightened points
    check(
        "tight_dual_slack_all_289",
        tight_slack_uniq == 289 and tight_slack_raw == 369,
        f"tight_slack_raw={tight_slack_raw} tight_slack_uniq={tight_slack_uniq}",
    )
    print(f"TIGHT_POINTS RAW={tight_raw} UNIQ={tight_uniq} TIGHT_SLACK_OK={tight_slack_raw}/{tight_raw} ({tight_slack_uniq}/{tight_uniq}) T_AMBIG={t_ambig}")
    print(f"TRI_TIGHT_RAW FL_STRICT={t_win_fl_strict} TIE0={t_win_tie0} CS={t_win_cs} KC={t_win_kc}")
    print(f"TRI_TIGHT_UNIQ FL_STRICT={ut_win_fl_strict} TIE0={ut_win_tie0} CS={ut_win_cs} KC={ut_win_kc}")
    print(f"W2_TRUE={w_true2} W2_KC={wk2}")
    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(run_checks(negative_mode=False))
    if args == ["--negative"]:
        sys.exit(run_checks(negative_mode=True))
    print("Usage: python3 -I -S -B -W error verify_floor_dual_envelope.py [--negative]", file=sys.stderr)
    sys.exit(1)
