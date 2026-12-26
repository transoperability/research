from fractions import Fraction
import sys

ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)
TWO = Fraction(2, 1)
THREE = Fraction(3, 1)
FOUR = Fraction(4, 1)
EIGHT = Fraction(8, 1)


def fdiv(a, b):
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def isqrt_int(n):
    if n < 0:
        raise ValueError("negative integer in isqrt_int")
    if n < 2:
        return n
    lo = 0
    hi = 1
    while hi * hi <= n:
        hi = hi << 1
    while lo + 1 < hi:
        mid = (lo + hi) >> 1
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


def bracket_sqrt_fraction(x, scale_pow10):
    if x < ZERO:
        raise ValueError("negative Fraction in bracket_sqrt_fraction")
    if x == ZERO:
        return (ZERO, ZERO, True)
    S = 10 ** scale_pow10
    p = x.numerator
    q = x.denominator
    pq = p * q
    r_exact = isqrt_int(pq)
    if r_exact * r_exact == pq:
        val = Fraction(r_exact, q)
        return (val, val, True)
    rhs = p * S * S
    lo = 0
    hi = 1
    while hi * hi * q <= rhs:
        hi = hi << 1
    while lo + 1 < hi:
        mid = (lo + hi) >> 1
        if mid * mid * q <= rhs:
            lo = mid
        else:
            hi = mid
    s_lo = Fraction(lo, S)
    s_hi = Fraction(lo + 1, S)
    if not (s_lo * s_lo <= x and x <= s_hi * s_hi):
        raise ValueError("bracket_sqrt_fraction invariant failed")
    return (s_lo, s_hi, False)


def ceil_log10_gt(frac):
    num = frac.numerator
    den = frac.denominator
    k = 1
    p10 = 10
    while p10 * den <= num:
        k = k + 1
        p10 = p10 * 10
    return k


def p_edge(R, d, v):
    B = d * (d * d + FOUR * R * d - R * R)
    C = R * R * d * d * d
    return -FOUR * R * v * v + B * v + C


def v_kc_right(R, d):
    return fdiv(R * R * d, TWO * R - d)


def d_ir_of(R, d, v):
    return R * (R * R * R + FOUR * R * R * d - FOUR * (TWO * R - d) * v)


def certified_gaps(R, d, v):
    B = d * (d * d + FOUR * R * d - R * R)
    pe = -FOUR * R * v * v + B * v + R * R * d * d * d
    g_kc = fdiv(FOUR * (R * R * d - (TWO * R - d) * v), THREE * R)
    denom_edge = R * (EIGHT * R * v - B)
    g_edge = fdiv((TWO * R - d) * (-pe), denom_edge)
    return (pe, B, g_kc, g_edge)


def k_cert_ir(R, d, v):
    pe, B, g_kc, g_edge = certified_gaps(R, d, v)
    g_min = g_kc if g_kc < g_edge else g_edge
    k_kc = ceil_log10_gt(fdiv(ONE, g_kc))
    k_edge = ceil_log10_gt(fdiv(ONE, g_edge))
    k_min = ceil_log10_gt(fdiv(ONE, g_min))
    return (k_kc, k_edge, k_min, g_kc, g_edge, pe, B)


def ir_weights(R, d, t):
    p_m = fdiv(d, R * (t - ONE))
    p_p = fdiv(-TWO * R * t + TWO * R + d * t + d, R * (t - TWO) * (t - ONE) * (t + ONE))
    p_R = fdiv(R * t * t - R * t - d * t - d, R * (t - TWO) * (t + ONE))
    return (p_m, p_p, p_R)


def invert_ir_at_k(R, d, v, k):
    D = d_ir_of(R, d, v)
    s_lo, s_hi, exact = bracket_sqrt_fraction(D, k)
    denom = R * (TWO * R - d)
    num_base = R * (R + d)
    t_lo = fdiv(num_base + s_lo, denom)
    t_hi = fdiv(num_base + s_hi, denom)
    return (D, s_lo, s_hi, exact, t_lo, t_hi)


def all_certified(R, d, t_lo, t_hi):
    if not (ONE < t_lo and t_lo <= t_hi and t_hi < TWO):
        return False
    pm1, pp1, pr1 = ir_weights(R, d, t_lo)
    pm2, pp2, pr2 = ir_weights(R, d, t_hi)
    mono_ok = d * (t_hi + ONE) < R * (TWO * t_hi - ONE)
    return (
        pm1 > ZERO and pp1 > ZERO and pr1 > ZERO
        and pm2 > ZERO and pp2 > ZERO and pr2 > ZERO
        and mono_ok
    )


def run_all():
    ok = 0
    total = 0

    def check(label, cond, msg=""):
        nonlocal ok, total
        total = total + 1
        if not cond:
            raise RuntimeError("FAIL " + label + " " + msg)
        ok = ok + 1
        print("PASS " + label + (" | " + msg if msg else ""))

    cases = [
        ("WIR_1", Fraction(2, 5), Fraction(39, 200), Fraction(153, 3200)),
        ("WIR_2", Fraction(1, 5), Fraction(23, 180), Fraction(47, 1600)),
        ("WIR_3", Fraction(1, 2), Fraction(31, 240), Fraction(23, 1000)),
        ("WIR_IRR", Fraction(2, 5), Fraction(1, 5), Fraction(1, 20)),
        ("NEAR_EDGE_1", Fraction(2, 5), Fraction(1, 5), Fraction(43, 1000)),
        ("NEAR_EDGE_2", Fraction(2, 5), Fraction(1, 5), Fraction(428, 10000)),
        ("NEAR_KC_1", Fraction(2, 5), Fraction(1, 5), Fraction(71, 1000)),
        ("NEAR_KC_TIGHT", Fraction(2, 5), Fraction(1, 5), Fraction(7199, 100000)),
    ]

    for name, mu, d, v in cases:
        R = ONE - mu
        vkc = v_kc_right(R, d)
        k_kc, k_edge, k_min, g_kc, g_edge, pe, B = k_cert_ir(R, d, v)
        D, s_lo, s_hi, exact, t_lo, t_hi = invert_ir_at_k(R, d, v, k_min)
        disc_upper_ok = D < FOUR * R * R * R * R
        denom_pos_ok = EIGHT * R * v - B > ZERO
        gap_pos_ok = g_kc > ZERO and g_edge > ZERO
        cert_ok = all_certified(R, d, t_lo, t_hi)
        inv_width_ok = Fraction(1, 10 ** k_min) < (g_kc if g_kc < g_edge else g_edge)
        # Check exact rational relationship: 4*R*(2R-d)*(v_kc - v) == D - R^4
        disc_diff_ok = FOUR * R * (TWO * R - d) * (vkc - v) == D - R * R * R * R
        check(
            name,
            d < fdiv(TWO * R, THREE)
            and d * d < v < vkc
            and pe < ZERO
            and disc_upper_ok
            and denom_pos_ok
            and gap_pos_ok
            and inv_width_ok
            and disc_diff_ok
            and cert_ok,
            "k_kc=" + str(k_kc)
            + " k_edge=" + str(k_edge)
            + " k_cert=" + str(k_min)
            + " exact=" + str(exact)
            + " g_kc=" + str(g_kc)
            + " g_edge=" + str(g_edge),
        )

    # Negative control 1: NEAR_EDGE_2 at k=1 fails certification (p_R(t_hi) < 0), passes at k_cert
    mu_e, d_e, v_e = Fraction(2, 5), Fraction(1, 5), Fraction(428, 10000)
    R_e = ONE - mu_e
    _, _, k_min_e, _, _, _, _ = k_cert_ir(R_e, d_e, v_e)
    _, _, _, _, tlo_bad, thi_bad = invert_ir_at_k(R_e, d_e, v_e, 1)
    _, _, pr_bad = ir_weights(R_e, d_e, thi_bad)
    _, _, _, _, tlo_ok, thi_ok = invert_ir_at_k(R_e, d_e, v_e, k_min_e)
    check(
        "NEG_CTRL_EDGE_K1",
        (not all_certified(R_e, d_e, tlo_bad, thi_bad))
        and pr_bad < ZERO
        and all_certified(R_e, d_e, tlo_ok, thi_ok),
        "k=1 p_R(t_hi)=" + str(pr_bad) + " < 0; k_cert=" + str(k_min_e) + " PASS",
    )

    # Negative control 2: NEAR_KC_TIGHT at k=2 fails certification (p_+(t_lo) < 0), passes at k_cert
    mu_k, d_k, v_k = Fraction(2, 5), Fraction(1, 5), Fraction(7199, 100000)
    R_k = ONE - mu_k
    _, _, k_min_k, _, _, _, _ = k_cert_ir(R_k, d_k, v_k)
    _, _, _, _, tlo_kbad, thi_kbad = invert_ir_at_k(R_k, d_k, v_k, 1)
    _, pp_kbad, _ = ir_weights(R_k, d_k, tlo_kbad)
    _, _, _, _, tlo_kok, thi_kok = invert_ir_at_k(R_k, d_k, v_k, k_min_k)
    check(
        "NEG_CTRL_KC_K1",
        (not all_certified(R_k, d_k, tlo_kbad, thi_kbad))
        and pp_kbad < ZERO
        and all_certified(R_k, d_k, tlo_kok, thi_kok),
        "k=1 p_+(t_lo)=" + str(pp_kbad) + " < 0; k_cert=" + str(k_min_k) + " PASS",
    )

    # Global algebraic identity test: at d = 2R/3, g_kc == 0 and g_edge == 0 at v = v_kc
    R_j = Fraction(3, 5)
    d_j = fdiv(TWO * R_j, THREE)
    v_j = v_kc_right(R_j, d_j)
    pe_j, _, g_kc_j, g_edge_j = certified_gaps(R_j, d_j, v_j)
    check(
        "CRIT_JOIN_ZERO_GAPS",
        pe_j == ZERO and g_kc_j == ZERO and g_edge_j == ZERO,
        "d=2R/3=" + str(d_j) + " v_kc=" + str(v_j) + " g_kc=0 g_edge=0",
    )

    print("SUMMARY: " + str(ok) + "/" + str(total) + " ALL_CHECKS_PASSED")


if __name__ == "__main__":
    run_all()
