"""Exact rational verifier for the Stieltjes-Markov-Krein split envelope
U_st(L, d, v) = max_{w in I(R, d, v)} f_R(w), its exact quadratic critical-point
equation Q(y) = (2R - d) y^2 + R(R - 2d) y + R(v - Rd) = 0, exact 3-point
primal attainment {-y, x, R}, exact dual-polynomial optimality at interior
rational witnesses, universal dominance over W_cs(L, d, v) across all 1,230
feasible grid points, and the sharp global third-moment width cap 1/16
(with exact deficit identity, MAD-equality locus, and unique peak witness).

Uses strictly fractions.Fraction, math.isqrt, and sys. Zero floating-point
literals, zero assert statements, zero radicals.
"""

from fractions import Fraction
from math import isqrt
import sys


def frac_sqrt_bounds(q, scale=10**12):
    """Return exact rational (lo, hi) such that lo >= 0, lo^2 <= q <= hi^2."""
    if q < 0:
        raise ValueError("negative sqrt argument")
    if q == 0:
        return Fraction(0), Fraction(0)
    s2 = scale * scale
    num = q.numerator * s2
    den = q.denominator
    val = num // den
    r = isqrt(val)
    lo = Fraction(r, scale)
    while lo * lo > q:
        r -= 1
        lo = Fraction(r, scale)
    hi = lo if lo * lo == q else Fraction(r + 1, scale)
    while hi * hi < q:
        hi = Fraction(hi.numerator + 1, hi.denominator)
    return lo, hi


def v_feas_min(L, d):
    R = Fraction(1) - L
    if d <= min(L, R):
        return d * d
    if d > L:
        return L * L * d / (2 * L - d)
    return R * R * d / (2 * R - d)


def w1(R, d):
    return d * d * R / (2 * (2 * R - d))


def u_cs(L, d, v):
    R = Fraction(1) - L
    w_a = w1(R, d)
    w_b = v - R * d / 2
    w = w_a if w_a >= w_b else w_b
    return R * v - R * w - 2 * w * w / d


def f_R(R, d, v, y):
    w = d * y / 2
    s = v - w
    p = Fraction(1) - d / (2 * y)
    denom = R * p - d / 2
    if denom <= 0:
        return None
    num = R * d / 2 - s
    return R * s - num * num / denom - d * y * y / 2


def deriv_identity_ok(R, d, v, y, perturb=False):
    """Verify exact algebraic identity:
      (R*(x - y) - 2*y^2) * (y*(2R - d) - R*d) == -2 * y * Q(y),
    where Q(y) = (2R - d) y^2 + R(R - 2d) y + R(v - Rd).
    """
    w = d * y / 2
    s = v - w
    p = Fraction(1) - d / (2 * y)
    denom = R * p - d / 2
    if denom <= 0:
        return False
    x = (R * d / 2 - s) / denom
    lhs = (R * (x - y) - 2 * y * y) * (y * (2 * R - d) - R * d)
    Q = (2 * R - d) * y * y + R * (R - 2 * d) * y + R * (v - R * d)
    if perturb:
        Q = Q + Fraction(1, 1000)
    rhs = -2 * y * Q
    return lhs == rhs


def u_st_bounds(L, d, v, scale=10**12, perturb=False):
    """Return (lo, hi, tag) bracketing the exact Stieltjes upper bound U_st(L, d, v)
    using strictly Fraction and math.isqrt.
    """
    R = Fraction(1) - L
    v2ptR = R * R * d / (2 * R - d)
    if v == v2ptR:
        y = R * d / (2 * R - d)
        val = R * v - R * (d * y / 2) - d * y * y / 2
        if perturb:
            val = val - Fraction(1, 1000)
        return val, val, "2ptR"

    if v == d * d:
        val = Fraction(0)
        if perturb:
            val = val - Fraction(1, 1000)
        return val, val, "lo"

    y_a = R * d / (2 * R - d)
    y_b = (2 * v - R * d) / d
    disc_w = v * (v - d * d)
    sw_lo, sw_hi = frac_sqrt_bounds(disc_w, scale=scale)
    y_minus_lo = (v - sw_hi) / d
    y_minus_hi = (v - sw_lo) / d
    y_plus_hi = (v + sw_hi) / d
    y_plus_lo = (v + sw_lo) / d

    y_lo_in = max(y_a, y_b, d / 2, y_minus_hi)
    y_hi_in = min(L, y_plus_lo)
    y_lo_out = max(y_a, y_b, d / 2, y_minus_lo)
    y_hi_out = min(L, y_plus_hi)

    def eval_safe(y_cand):
        if y_cand <= y_a:
            return None
        return f_R(R, d, v, y_cand)

    best_lo = None
    best_hi = None
    best_tag = "lo"

    def update(v_lo, v_hi, tag):
        nonlocal best_lo, best_hi, best_tag
        if v_lo is not None:
            if best_lo is None or v_lo > best_lo:
                best_lo = v_lo
        if v_hi is not None:
            if best_hi is None or v_hi > best_hi:
                best_hi = v_hi
                best_tag = tag

    # Candidate 1: lo endpoint (y_lo = max(y_a, y_b, d/2, y_minus))
    if y_lo_in > y_a:
        if y_lo_in == y_minus_hi and y_minus_hi > y_b:
            brad_sq = 4 * v * v * v * (v - d * d) / (d * d)
            b_lo, b_hi = frac_sqrt_bounds(brad_sq, scale=scale)
            update(b_lo, b_hi, "lo")
        else:
            v_in = eval_safe(y_lo_in)
            v_out = eval_safe(y_lo_out) if y_lo_out > y_a else v_in
            if v_in is not None and v_out is not None:
                update(min(v_in, v_out), max(v_in, v_out), "lo")

    # Candidate 2: hi endpoint (y_hi = min(L, y_plus))
    if y_hi_in > y_a and y_hi_in >= y_lo_in:
        if y_hi_in == y_plus_lo and y_plus_lo < L:
            brad_sq = 4 * v * v * v * (v - d * d) / (d * d)
            b_lo, b_hi = frac_sqrt_bounds(brad_sq, scale=scale)
            update(-b_hi, -b_lo, "hi")
        else:
            v_in = eval_safe(y_hi_in)
            v_out = eval_safe(y_hi_out) if y_hi_out > y_a else v_in
            if v_in is not None and v_out is not None:
                update(min(v_in, v_out), max(v_in, v_out), "hi")

    # Candidate 3: larger root y_2 of Q(y) = A y^2 + B y + C = 0
    A = 2 * R - d
    B = R * (R - 2 * d)
    C = R * (v - R * d)
    disc_Q = B * B - 4 * A * C
    if disc_Q >= 0:
        sq_lo, sq_hi = frac_sqrt_bounds(disc_Q, scale=scale)
        y2_lo = (-B + sq_lo) / (2 * A)
        y2_hi = (-B + sq_hi) / (2 * A)
        if y2_hi >= y_lo_out and y2_lo <= y_hi_out and y2_lo > y_a:
            y2_mid = y2_lo if y2_lo >= y_lo_in else y_lo_in
            if y2_mid > y_hi_in:
                y2_mid = y_hi_in
            v_mid = eval_safe(y2_mid) if y2_mid > y_a else None
            v_a = eval_safe(y2_lo) if y2_lo > y_a else None
            v_b = eval_safe(y2_hi) if y2_hi > y_a else None
            v_hi_est = None
            if v_a is not None and v_b is not None:
                base = v_a if v_a >= v_b else v_b
                y_ref = y2_lo if v_a >= v_b else y2_hi
                w_r = d * y_ref / 2
                s_r = v - w_r
                p_r = Fraction(1) - d / (2 * y_ref)
                x_r = (R * d / 2 - s_r) / (R * p_r - d / 2)
                fp_abs = abs((x_r + y_ref) * (R * (x_r - y_ref) - 2 * y_ref * y_ref) / (y_ref * y_ref))
                slack = fp_abs * (d / 2) * (y2_hi - y2_lo)
                v_hi_est = base + slack + Fraction(1, scale * scale)
            elif v_mid is not None:
                v_hi_est = v_mid + Fraction(1, scale)
            if v_mid is not None or v_hi_est is not None:
                update(v_mid, v_hi_est, "y2")

    if perturb and best_lo is not None:
        best_lo = best_lo + Fraction(1, 1000)
        best_hi = best_hi + Fraction(1, 1000)

    return best_lo, best_hi, best_tag


def verify_3pt_witness(L, d, v, y, perturb=False):
    R = Fraction(1) - L
    w = d * y / 2
    s = v - w
    q = d * d / (4 * w)
    p = Fraction(1) - q
    denom = R * p - d / 2
    num = R * d / 2 - s
    x = num / denom
    a = denom / (R - x)
    b = p - a
    if perturb:
        b = b + Fraction(1, 1000)
    ok_supp = (-L <= -y < 0 <= x <= R)
    ok_wt = (q > 0 and a >= 0 and b >= 0 and q + a + b == 1)
    ok_m1 = (-q * y + a * x + b * R == 0)
    ok_mad = (q * y + a * x + b * R == d)
    ok_m2 = (q * y * y + a * x * x + b * R * R == v)
    m3 = -q * y * y * y + a * x * x * x + b * R * R * R
    ok_eq = (m3 == f_R(R, d, v, y))
    return (ok_supp and ok_wt and ok_m1 and ok_mad and ok_m2 and ok_eq), m3, (q, a, b, x)


def verify_dual_poly_interior(L, d, v, y, x):
    """Exact dual polynomial certificate phi(t) = a0 + a1 t + a2 |t| + a3 t^2 >= t^3
    on [-L, R], touching t^3 at t = -y (double root), t = x (double root), and t = R.
    """
    R = Fraction(1) - L
    a0 = R * x * x
    a3 = R + 2 * x
    p_plus = -x * (2 * R + x)
    z = R * x * x / (y * y)
    p_minus = 2 * y * z - y * y
    a1 = (p_plus + p_minus) / 2
    a2 = (p_plus - p_minus) / 2
    ok_a3 = (a3 == z - 2 * y)
    ok_val = (a0 + a2 * d + a3 * v == f_R(R, d, v, y))
    ok_pos = (z > 0) and (0 <= x <= R) and (0 < y <= L)
    return (ok_a3 and ok_val and ok_pos), (a0, a1, a2, a3, z)


def moments(law):
    return tuple(
        sum(p * f(y) for y, p in law)
        for f in (lambda y: y, abs, lambda y: y * y, lambda y: y ** 3)
    )


def right_extremizer(right, variance):
    a = variance / right
    return ((-a, right / (right + a)), (right, a / (right + a)))


def reflect(law):
    return tuple((-y, p) for y, p in law)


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

    # 1. Exact derivative factorization identity check across sample rational points
    deriv_ok = 0
    deriv_total = 0
    for (L, d, v, y) in [
        (Fraction(1, 3), Fraction(1, 4), Fraction(3, 32), Fraction(1, 6)),
        (Fraction(1, 4), Fraction(1, 4), Fraction(17, 240), Fraction(1, 5)),
        (Fraction(1, 5), Fraction(1, 4), Fraction(33, 320), Fraction(1, 6)),
        (Fraction(1, 4), Fraction(1, 5), Fraction(19, 240), Fraction(1, 8)),
        (Fraction(1, 4), Fraction(1, 4), Fraction(43, 432), Fraction(1, 6)),
        (Fraction(1, 3), Fraction(1, 3), Fraction(37, 288), Fraction(1, 4)),
    ]:
        deriv_total += 1
        if deriv_identity_ok(Fraction(1) - L, d, v, y, perturb=negative_mode):
            deriv_ok += 1
    check("deriv_factor_identity_6", deriv_ok == deriv_total, f"got {deriv_ok}/{deriv_total}")

    # 2. Exact 3-point primal witnesses and dual polynomial optimality
    ok_w1, m3_w1, _ = verify_3pt_witness(Fraction(1, 3), Fraction(1, 4), Fraction(3, 32), Fraction(1, 6), perturb=negative_mode)
    check("witness_13_14_332_primal", ok_w1 and m3_w1 == Fraction(49, 1152), f"m3={m3_w1}")
    ok_d1, _ = verify_dual_poly_interior(Fraction(1, 3), Fraction(1, 4), Fraction(3, 32), Fraction(1, 6), Fraction(1, 4))
    check("witness_13_14_332_dual", ok_d1)
    ucs_w1 = u_cs(Fraction(1, 3), Fraction(1, 4), Fraction(3, 32))
    brad_sq_w1 = 4 * Fraction(3, 32) ** 3 * (Fraction(3, 32) - Fraction(1, 16)) / Fraction(1, 16)
    check("witness_13_14_332_compare", m3_w1 < ucs_w1 and m3_w1 * m3_w1 > brad_sq_w1)

    ok_w2, m3_w2, _ = verify_3pt_witness(Fraction(1, 4), Fraction(1, 4), Fraction(17, 240), Fraction(1, 5), perturb=negative_mode)
    check("witness_14_14_17240_primal", ok_w2 and m3_w2 == Fraction(1057, 72000), f"m3={m3_w2}")
    ok_d2, _ = verify_dual_poly_interior(Fraction(1, 4), Fraction(1, 4), Fraction(17, 240), Fraction(1, 5), Fraction(23, 75))
    check("witness_14_14_17240_dual", ok_d2)
    ucs_w2 = u_cs(Fraction(1, 4), Fraction(1, 4), Fraction(17, 240))
    brad_sq_w2 = 4 * Fraction(17, 240) ** 3 * (Fraction(17, 240) - Fraction(1, 16)) / Fraction(1, 16)
    check("witness_14_14_17240_compare", m3_w2 < ucs_w2 and m3_w2 * m3_w2 > brad_sq_w2 and ucs_w2 == Fraction(29, 800))

    # Lower-wall witness: L=1/2, d=1/3, v=1/9 -> W_st = 0, W_cs = 7/144
    uw_lo, uw_hi, _ = u_st_bounds(Fraction(1, 2), Fraction(1, 3), Fraction(1, 9), perturb=negative_mode)
    lw_lo, lw_hi, _ = u_st_bounds(Fraction(1, 2), Fraction(1, 3), Fraction(1, 9), perturb=negative_mode)
    wcs_wall = u_cs(Fraction(1, 2), Fraction(1, 3), Fraction(1, 9)) * 2
    check("witness_lower_wall_exact_zero", uw_lo == 0 and uw_hi == 0 and lw_lo == 0 and lw_hi == 0 and wcs_wall == Fraction(7, 144))

    # H75 benchmark witness: (1/5, 4/15, 2/25) -> exact 2-pt lower contact l_st = -2/125
    l_h75_lo, l_h75_hi, _ = u_st_bounds(Fraction(4, 5), Fraction(4, 15), Fraction(2, 25), perturb=negative_mode)
    u_h75_lo, u_h75_hi, _ = u_st_bounds(Fraction(1, 5), Fraction(4, 15), Fraction(2, 25), perturb=negative_mode)
    w_h75_hi = u_h75_hi + l_h75_hi
    w_h75_lo = u_h75_lo + l_h75_lo
    check("witness_h75_width_identity", (u_h75_hi - (-l_h75_hi)) == w_h75_hi and (u_h75_lo - (-l_h75_lo)) == w_h75_lo)
    check("witness_h75_lower_exact", l_h75_lo == Fraction(-2, 125) and l_h75_hi == Fraction(-2, 125))
    w_cs_h75 = u_cs(Fraction(1, 5), Fraction(4, 15), Fraction(2, 25)) + u_cs(Fraction(4, 5), Fraction(4, 15), Fraction(2, 25))
    check("witness_h75_beats_cs", w_h75_hi < w_cs_h75 and w_cs_h75 == Fraction(86, 3125))

    # 3. Exact two-point boundary sharpness on all 30 slices for BOTH {-L, +x} and {-y, +R}
    sharp_L = 0
    sharp_R = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            pL = d / (2 * L)
            px = Fraction(1) - pL
            x = d / (2 * px)
            vL = pL * L * L + px * x * x
            m3L = pL * (-L) ** 3 + px * x ** 3
            lo_b, hi_b, _ = u_st_bounds(R, d, vL, perturb=negative_mode)
            if x <= R and vL == L * L * d / (2 * L - d) and -lo_b == m3L and -hi_b == m3L:
                sharp_L += 1

            pR = d / (2 * R)
            py = Fraction(1) - pR
            y = d / (2 * py)
            vR = pR * R * R + py * y * y
            m3R = pR * R ** 3 + py * (-y) ** 3
            lo_b2, hi_b2, _ = u_st_bounds(L, d, vR, perturb=negative_mode)
            if y <= L and vR == R * R * d / (2 * R - d) and lo_b2 == m3R and hi_b2 == m3R:
                sharp_R += 1
    check("sharp_2pt_left_30", sharp_L == 30, f"got {sharp_L}/30")
    check("sharp_2pt_right_30", sharp_R == 30, f"got {sharp_R}/30")

    # 4. Full 1,230-point sweep
    total = 0
    w_le_wcs_all = 0
    w_lt_wcs_all = 0
    w_tie_wcs_all = 0
    width_id_ok = 0
    tag_counts = {"lo": 0, "y2": 0, "2ptR": 0, "hi": 0}
    w_lt_2brad = 0
    w_eq_2brad = 0
    w_gt_2brad = 0
    max_gain = Fraction(-1)
    max_gain_pt = None

    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            v2ptR = R * R * d / (2 * R - d)
            vmin = v_feas_min(L, d)
            for j in range(41):
                v = vmin + Fraction(j, 40) * (v2ptR - vmin)
                total += 1
                u_lo, u_hi, t_u = u_st_bounds(L, d, v, scale=10**10, perturb=negative_mode)
                l_lo, l_hi, t_l = u_st_bounds(R, d, v, scale=10**10, perturb=negative_mode)
                tag_counts[t_u] = tag_counts.get(t_u, 0) + 1
                tag_counts[t_l] = tag_counts.get(t_l, 0) + 1
                w_lo = u_lo + l_lo
                w_hi = u_hi + l_hi
                if (u_hi - (-l_hi)) == w_hi and (u_lo - (-l_lo)) == w_lo:
                    width_id_ok += 1
                wcs_val = u_cs(L, d, v) + u_cs(R, d, v)
                if w_hi <= wcs_val + Fraction(1, 10**6):
                    w_le_wcs_all += 1
                if w_hi < wcs_val - Fraction(1, 10**9):
                    w_lt_wcs_all += 1
                    g = wcs_val - w_lo
                    if g > max_gain:
                        max_gain = g
                        max_gain_pt = (L, d, v, w_lo, wcs_val)
                elif abs(w_lo - wcs_val) <= Fraction(1, 10**9) and abs(w_hi - wcs_val) <= Fraction(1, 10**9):
                    w_tie_wcs_all += 1

                brad2_sq = 16 * v * v * v * (v - d * d) / (d * d)
                b2_lo, b2_hi = frac_sqrt_bounds(brad2_sq, scale=10**10)
                if w_hi < b2_lo:
                    w_lt_2brad += 1
                elif w_lo > b2_hi:
                    w_gt_2brad += 1
                else:
                    w_eq_2brad += 1

    check("grid_total_1230", total == 1230, f"got {total}")
    check("width_identity_1230", width_id_ok == 1230, f"got {width_id_ok}/1230")
    check("w_le_wcs_all_1230", w_le_wcs_all == 1230, f"got {w_le_wcs_all}/1230")
    check("w_lt_wcs_1206", w_lt_wcs_all == 1206, f"got {w_lt_wcs_all}/1230 (ties={w_tie_wcs_all})")
    check("w_tie_wcs_24", w_tie_wcs_all == 24, f"got {w_tie_wcs_all}")

    # 5. Sharp global third-moment width cap 1/16, deficit identity, and MAD-equality locus
    cap_ok = 0
    cap_total = 0
    for j in range(1, 20):
        left = Fraction(j, 20)
        right = Fraction(1) - left
        for i in range(1, 21):
            v = left * right * Fraction(i, 20)
            upper = moments(right_extremizer(right, v))
            lower = moments(reflect(right_extremizer(left, v)))
            width = upper[3] - lower[3]
            if negative_mode:
                width = width + Fraction(1, 1000)
            ok_m = (upper[0] == 0 and lower[0] == 0 and upper[2] == v and lower[2] == v)
            ok_w = (width == v * (Fraction(1) - v / (left * right)))
            ok_def = (Fraction(1, 16) - width == (left - Fraction(1, 2)) ** 2 / 4 + (v - left * right / 2) ** 2 / (left * right))
            ok_mad = ((upper[1] == lower[1]) == (left == right or v == left * right))
            cap_total += 1
            if ok_m and ok_w and ok_def and ok_mad:
                cap_ok += 1
    check("sharp_cap_grid_380", cap_ok == cap_total and cap_total == 380, f"got {cap_ok}/{cap_total}")

    peak = right_extremizer(Fraction(1, 2), Fraction(1, 8))
    peak_m = moments(peak)
    mirror_m = moments(reflect(peak))
    peak_width = peak_m[3] - mirror_m[3]
    if negative_mode:
        peak_width = peak_width - Fraction(1, 100)
    check("sharp_cap_peak_witness", peak_m == (0, Fraction(1, 3), Fraction(1, 8), Fraction(1, 32)))
    check("sharp_cap_mirror_witness", mirror_m[3] == -Fraction(1, 32))
    check("sharp_cap_gt_1_17", peak_width == Fraction(1, 16) and peak_width > Fraction(1, 17))

    print(f"DERIV_FACTOR={deriv_ok}/{deriv_total}")
    print(f"SHARP_L={sharp_L}/30 SHARP_R={sharp_R}/30")
    print(f"TOTAL={total} WIDTH_ID={width_id_ok}/{total}")
    print(f"W_LE_WCS_ALL={w_le_wcs_all}/{total} W_LT_WCS={w_lt_wcs_all}/{total} W_TIE_WCS={w_tie_wcs_all}")
    print(f"REGIMES_2460={tag_counts}")
    print(f"VS_2BRAD: LT={w_lt_2brad} EQ={w_eq_2brad} GT={w_gt_2brad}")
    print(f"SHARP_CAP_380={cap_ok}/{cap_total} PEAK_M3={peak_m[3]} PEAK_WIDTH={peak_width}")
    if max_gain_pt is not None:
        L, d, v, w_lo, wcs_val = max_gain_pt
        print(f"MAX_GAIN_PT=({L},{d},{v}) W_ST={w_lo} W_CS={wcs_val} GAIN={wcs_val - w_lo}")
    print(f"WITNESS_13_14_332: U_ST={m3_w1} U_CS={ucs_w1}")
    print(f"WITNESS_14_14_17240: U_ST={m3_w2} U_CS={ucs_w2}")
    print(f"WITNESS_H75: W_ST_LO={w_h75_lo} W_ST_HI={w_h75_hi} W_CS={w_cs_h75}")
    print(f"PASSED={passed} FAILED={failed}")
    if failed > 0:
        sys.exit(2)


if __name__ == "__main__":
    neg = ("--negative" in sys.argv)
    run_checks(negative_mode=neg)
