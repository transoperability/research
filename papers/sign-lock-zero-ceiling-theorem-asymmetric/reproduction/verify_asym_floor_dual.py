"""Exact rational interval verifier for the Sign-Lock Zero-Ceiling Theorem
and Asymmetric Dual-Floor Envelope for bounded third central moments.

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


def u_fl_sym_bounds(L, d, v):
    R = Fraction(1) - L
    dv = v - d * d
    lo, hi = frac_sqrt_bounds(dv)
    return ((R + 2 * d) * dv + 2 * d * d * lo, (R + 2 * d) * dv + 2 * d * d * hi)


def w_fl_sym_bounds(d, v):
    dv = v - d * d
    lo, hi = frac_sqrt_bounds(dv)
    return ((1 + 4 * d) * dv + 4 * d * d * lo, (1 + 4 * d) * dv + 4 * d * d * hi)


def u_fl_sl_bounds(L, d, v, sign_bug=False):
    """Certified interval (lo, hi) for the sign-locked upper bound U_fl^sl(L, d, v).
    When d >= R, Theorem 1 (Sign-Lock Zero-Ceiling) yields mu_3 <= 0 identically.
    When d < R, falls back to the dual-floor bound U_fl(L, d, v).
    """
    R = Fraction(1) - L
    if d >= R and (not sign_bug):
        return (Fraction(0), Fraction(0))
    if sign_bug and d >= R:
        # Deliberate perturbation for --negative self-test
        return (-Fraction(1, 100), -Fraction(1, 100))
    return u_fl_sym_bounds(L, d, v)


def w_fl_sl_bounds(L, d, v, sign_bug=False):
    R = Fraction(1) - L
    ul = u_fl_sl_bounds(L, d, v, sign_bug=sign_bug)
    ur = u_fl_sl_bounds(R, d, v, sign_bug=sign_bug)
    return (ul[0] + ur[0], ul[1] + ur[1])


def w_cs_bounds(M, d, v):
    dv = v - d * d
    lo, hi = frac_sqrt_bounds(v * dv)
    return (2 * (M + d) * lo, 2 * (M + d) * hi)


def check_dual_slack_active(L, d, delta):
    """Verify exact dual-floor slack on a 9-point sample per side of [-L, R] when d < R."""
    R = Fraction(1) - L
    lam = R + 2 * d + d**4 / delta
    ok = (lam >= 0) and (delta > 0)
    for j in range(9):
        y = R * Fraction(j, 8)
        if d * d * y + lam * (y - d) ** 2 + delta - y**3 < 0:
            ok = False
        y_neg = -L * Fraction(j, 8)
        if d * d * y_neg + lam * (-y_neg - d) ** 2 + delta - y_neg**3 < 0:
            ok = False
    return ok


def check_sign_lock_ineq(R, d, p_num, p_den):
    """Verify exact Jensen chain step: for p <= 1 - d/(2R) <= 1/2,
    d^3 / (8 p^2) >= d^3 / 2 >= R^2 d / 2.
    """
    p = Fraction(p_num, p_den)
    if p <= 0 or p > Fraction(1) - d / (2 * R):
        return True
    lhs = d**3 / (8 * p * p)
    mid = d**3 / 2
    rhs = R * R * d / 2
    return lhs >= mid >= rhs


def check_odd_moment_chain(R, d, p_num, p_den, k):
    """Verify exact Jensen chain step for odd moments 2k+1 (k >= 1):
    d^(2k+1) / (2^(2k+1) p^(2k)) >= d^(2k+1) / 2 >= R^(2k) d / 2.
    """
    p = Fraction(p_num, p_den)
    if p <= 0 or p > Fraction(1) - d / (2 * R):
        return True
    lhs = (d ** (2 * k + 1)) / ((2 ** (2 * k + 1)) * (p ** (2 * k)))
    mid = (d ** (2 * k + 1)) / 2
    rhs = (R ** (2 * k)) * d / 2
    return lhs >= mid >= rhs


def moments(law):
    return tuple(
        sum(w * fn(x) for x, w in law)
        for fn in (lambda x: 1, lambda x: x, abs, lambda x: x * x, lambda x: x * x * x)
    )


def evaluate_points(points, sign_bug=False):
    counts = {
        "n": len(points),
        "sl_elig": 0,
        "jensen_cnt": 0,
        "jensen_ok": 0,
        "odd_cnt": 0,
        "odd_ok": 0,
        "slack_ok": 0,
        "strict_gain": 0,
        "elig_no_gain": 0,
        "max_gain": Fraction(0),
        "sym_lt_kc": 0,
        "sym_lt_cs": 0,
        "sym_win_fl": 0,
        "sym_tie0": 0,
        "sym_win_kc": 0,
        "sym_win_cs": 0,
        "sl_lt_kc": 0,
        "sl_lt_cs": 0,
        "sl_win_fl": 0,
        "sl_tie0": 0,
        "sl_win_kc": 0,
        "sl_win_cs": 0,
        "ambig": 0,
    }
    for L, d, v in points:
        R = Fraction(1) - L
        M = max(L, R)
        dv = v - d * d
        lo_s, hi_s = frac_sqrt_bounds(dv)
        delta = d * d * (hi_s if hi_s > 0 else Fraction(1, 1000))
        if d >= min(L, R):
            counts["sl_elig"] += 1
            small_side = min(L, R)
            for pn in range(1, 10):
                counts["jensen_cnt"] += 1
                if check_sign_lock_ineq(small_side, d, pn, 20):
                    counts["jensen_ok"] += 1
                for k in (1, 2, 3):
                    counts["odd_cnt"] += 1
                    if check_odd_moment_chain(small_side, d, pn, 20, k):
                        counts["odd_ok"] += 1
        side_ok = True
        if d < R:
            side_ok = side_ok and check_dual_slack_active(L, d, delta)
        if d < L:
            side_ok = side_ok and check_dual_slack_active(R, d, delta)
        if side_ok:
            counts["slack_ok"] += 1

        wsl = w_fl_sl_bounds(L, d, v, sign_bug=sign_bug)
        wsym = w_fl_sym_bounds(d, v)
        wk = w_kc(L, d, v)
        wc = w_cs_bounds(M, d, v)

        if d >= min(L, R):
            if wsl[1] < wsym[0] and wsym[1] > 0:
                counts["strict_gain"] += 1
                g = (wsym[0] - wsl[1]) / wsym[1]
                if g > counts["max_gain"]:
                    counts["max_gain"] = g
            else:
                counts["elig_no_gain"] += 1

        if wsym[1] < wk:
            counts["sym_lt_kc"] += 1
        if wsym[1] < wc[0]:
            counts["sym_lt_cs"] += 1
        if wsym[1] < wk and wsym[1] < wc[0]:
            counts["sym_win_fl"] += 1
        elif wc[1] < wk and wc[1] < wsym[0]:
            counts["sym_win_cs"] += 1
        elif wk < wc[0] and wk < wsym[0]:
            counts["sym_win_kc"] += 1
        elif wsym == (0, 0) and wc == (0, 0) and wk > 0:
            counts["sym_tie0"] += 1
        else:
            counts["ambig"] += 1

        if wsl[1] < wk:
            counts["sl_lt_kc"] += 1
        elif not (wsl[0] >= wk):
            counts["ambig"] += 1
        if wsl[1] < wc[0]:
            counts["sl_lt_cs"] += 1
        elif not (wsl[0] >= wc[1]):
            counts["ambig"] += 1
        if wsl[1] < wk and wsl[1] < wc[0]:
            counts["sl_win_fl"] += 1
        elif wc[1] < wk and wc[1] < wsl[0]:
            counts["sl_win_cs"] += 1
        elif wk < wc[0] and wk < wsl[0]:
            counts["sl_win_kc"] += 1
        elif wsl == (0, 0) and wc == (0, 0) and wk > 0:
            counts["sl_tie0"] += 1
        else:
            counts["ambig"] += 1
    return counts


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

    raw_points = []
    distinct_points = []
    seen = set()
    collapsed_slices = 0

    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            vmin = v_feas_min(L, d)
            v2ptR = R * R * d / (2 * R - d)
            if vmin == v2ptR:
                collapsed_slices += 1
            for j in range(41):
                v = vmin + Fraction(j, 40) * (v2ptR - vmin)
                pt = (L, d, v)
                raw_points.append(pt)
                if pt not in seen:
                    seen.add(pt)
                    distinct_points.append(pt)

    dis = evaluate_points(distinct_points, sign_bug=negative_mode)
    raw = evaluate_points(raw_points, sign_bug=negative_mode)

    check("grid_raw_1230_and_distinct_1150", raw["n"] == 1230 and dis["n"] == 1150 and collapsed_slices == 2,
          f"raw={raw['n']} dis={dis['n']} collapsed={collapsed_slices}")
    check("distinct_sign_lock_eligible_289", dis["sl_elig"] == 289, f"got {dis['sl_elig']}")
    check("jensen_chain_and_odd_moments_ok",
          dis["jensen_cnt"] > 0 and dis["jensen_ok"] == dis["jensen_cnt"]
          and dis["odd_cnt"] > 0 and dis["odd_ok"] == dis["odd_cnt"],
          f"jensen={dis['jensen_ok']}/{dis['jensen_cnt']} odd={dis['odd_ok']}/{dis['odd_cnt']}")
    check("sample_dual_slack_all_1150", dis["slack_ok"] == 1150, f"got {dis['slack_ok']}/1150")
    check("zero_interval_ambiguity", dis["ambig"] == 0 and raw["ambig"] == 0, f"ambig={dis['ambig']}")
    check("distinct_strict_gain_287_no_gain_2", dis["strict_gain"] == 287 and dis["elig_no_gain"] == 2,
          f"gain={dis['strict_gain']} no_gain={dis['elig_no_gain']}")
    check("distinct_sl_beats_kc_640", dis["sl_lt_kc"] == 640, f"got {dis['sl_lt_kc']}")
    check("distinct_sl_beats_cs_832", dis["sl_lt_cs"] == 832, f"got {dis['sl_lt_cs']}")
    check("distinct_sym_winners_434_t23_172_521",
          (dis["sym_win_fl"], dis["sym_tie0"], dis["sym_win_cs"], dis["sym_win_kc"]) == (434, 23, 172, 521),
          f"got {(dis['sym_win_fl'], dis['sym_tie0'], dis['sym_win_cs'], dis['sym_win_kc'])}")
    check("distinct_sl_winners_484_t23_170_473",
          (dis["sl_win_fl"], dis["sl_tie0"], dis["sl_win_cs"], dis["sl_win_kc"]) == (484, 23, 170, 473),
          f"got {(dis['sl_win_fl'], dis['sl_tie0'], dis['sl_win_cs'], dis['sl_win_kc'])}")

    half = Fraction(1, 2)
    law_eq = ((-half, half), (half, half))
    m0e, m1e, de, ve, m3e = moments(law_eq)
    check(
        "equality_witness_half_half",
        (m0e, m1e, de, ve, m3e) == (1, 0, half, Fraction(1, 4), 0)
        and w_fl_sl_bounds(half, de, ve, sign_bug=negative_mode) == (0, 0),
        f"moments={(m0e, m1e, de, ve, m3e)}",
    )

    L_p = Fraction(4, 5)
    R_p = Fraction(1, 5)
    law_neg = ((-Fraction(2, 5), Fraction(1, 3)), (Fraction(1, 5), Fraction(2, 3)))
    m0n, m1n, dn, vn, m3n = moments(law_neg)
    u_sl_n = u_fl_sl_bounds(L_p, dn, vn, sign_bug=negative_mode)
    u_kc_n = u_kc(L_p, dn, vn)
    check(
        "strict_sign_lock_witness_4_5_1_5",
        (m0n, m1n, dn, vn, m3n) == (1, 0, Fraction(4, 15), Fraction(2, 25), Fraction(-2, 125))
        and dn > R_p and m3n < 0 and u_sl_n == (0, 0) and u_kc_n == m3n,
        f"m3={m3n} u_sl={u_sl_n} u_kc={u_kc_n}",
    )

    check("max_gain_exceeds_49pct", dis["max_gain"] > Fraction(49, 100), f"max_gain={dis['max_gain']}")
    check(
        "dual_side_lock_corner",
        w_fl_sl_bounds(half, half, Fraction(1, 4), sign_bug=negative_mode) == (0, 0),
        "corner not zero",
    )

    print(
        f"GRID_DISTINCT={dis['n']} GRID_RAW={raw['n']} DUPLICATES={raw['n'] - dis['n']} "
        f"COLLAPSED_SLICES={collapsed_slices}"
    )
    print(
        f"DISTINCT SL_ELIG={dis['sl_elig']} STRICT_GAIN={dis['strict_gain']} NO_GAIN={dis['elig_no_gain']} "
        f"MAX_GAIN_LB_NUM={dis['max_gain'].numerator} MAX_GAIN_LB_DEN={dis['max_gain'].denominator} "
        f"SYM_LT_KC={dis['sym_lt_kc']} SYM_LT_CS={dis['sym_lt_cs']} "
        f"SYM_TRI_FL_STRICT={dis['sym_win_fl']} SYM_TIE0={dis['sym_tie0']} "
        f"SYM_TRI_CS={dis['sym_win_cs']} SYM_TRI_KC={dis['sym_win_kc']} "
        f"FL_LT_KC={dis['sl_lt_kc']} FL_LT_CS={dis['sl_lt_cs']} "
        f"TRI_FL_STRICT={dis['sl_win_fl']} TRI_TIE0={dis['sl_tie0']} "
        f"TRI_CS={dis['sl_win_cs']} TRI_KC={dis['sl_win_kc']} AMBIG={dis['ambig']}"
    )
    print(
        f"RAW SL_ELIG={raw['sl_elig']} STRICT_GAIN={raw['strict_gain']} "
        f"FL_LT_KC={raw['sl_lt_kc']} FL_LT_CS={raw['sl_lt_cs']} "
        f"TRI_FL_STRICT={raw['sl_win_fl']} TRI_TIE0={raw['sl_tie0']} "
        f"TRI_CS={raw['sl_win_cs']} TRI_KC={raw['sl_win_kc']} AMBIG={raw['ambig']}"
    )
    print(f"WITNESS_NEG m3={m3n} u_sl={u_sl_n[1]} u_kc={u_kc_n}")
    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 0:
        sys.exit(run_checks(negative_mode=False))
    elif args == ["--negative"]:
        sys.exit(run_checks(negative_mode=True))
    else:
        print(f"Unknown argument(s): {' '.join(args)}", file=sys.stderr)
        print("Usage: verify_asym_floor_dual.py [--negative]", file=sys.stderr)
        sys.exit(1)
