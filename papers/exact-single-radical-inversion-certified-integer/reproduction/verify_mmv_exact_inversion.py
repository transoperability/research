from fractions import Fraction
import sys

ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)
TWO = Fraction(2, 1)
THREE = Fraction(3, 1)
FOUR = Fraction(4, 1)
SIX = Fraction(6, 1)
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
    # Exact check: p * q is a perfect square iff sqrt(p/q) is rational
    pq = p * q
    r_exact = isqrt_int(pq)
    if r_exact * r_exact == pq:
        val = Fraction(r_exact, q)
        return (val, val, True)
    # Integer square root bracket for floor(sqrt(p * S^2 / q))
    # Avoid // by binary search for m such that m^2 * q <= p * S^2 < (m+1)^2 * q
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


def p_edge(R, d, v):
    return -FOUR * R * v * v + d * (d * d + FOUR * R * d - R * R) * v + R * R * d * d * d


def v_kc_right(R, d):
    return fdiv(R * R * d, TWO * R - d)


def invert_2pt(d, v, scale_pow10):
    D = v * (v - d * d)
    s_lo, s_hi, exact = bracket_sqrt_fraction(D, scale_pow10)
    a_lo = fdiv(v - s_hi, d)
    a_hi = fdiv(v - s_lo, d)
    b_lo = fdiv(v + s_lo, d)
    b_hi = fdiv(v + s_hi, d)
    m3_lo = fdiv(TWO * v * s_lo, d)
    m3_hi = fdiv(TWO * v * s_hi, d)
    return (D, s_lo, s_hi, exact, a_lo, a_hi, b_lo, b_hi, m3_lo, m3_hi)


def mu3_ir_of_t(R, d, t):
    t2 = t * t
    t3 = t2 * t
    t4 = t3 * t
    num = (
        -TWO * R * t4
        + FOUR * R * t3
        - SIX * R * t2
        + FOUR * R * t
        + d * t4
        + FOUR * d * t
        + THREE * d
    )
    return fdiv(R * R * num, EIGHT)


def q_ir(R, d, v, t):
    return R * (TWO * R - d) * t * t - TWO * R * (R + d) * t + (FOUR * v - R * d)


def ir_weights(R, d, t):
    a = fdiv(R * (t - ONE), TWO)
    b = t * a
    p_m = fdiv(d, R * (t - ONE))
    denom_p = R * (t - TWO) * (t - ONE) * (t + ONE)
    p_p = fdiv(-TWO * R * t + TWO * R + d * t + d, denom_p)
    p_R = fdiv(R * t * t - R * t - d * t - d, R * (t - TWO) * (t + ONE))
    return (a, b, p_m, p_p, p_R)


def invert_ir(R, d, v, scale_pow10, use_minus=False):
    D = R * (R * R * R + FOUR * R * R * d - FOUR * (TWO * R - d) * v)
    s_lo, s_hi, exact = bracket_sqrt_fraction(D, scale_pow10)
    denom = R * (TWO * R - d)
    num_base = R * (R + d)
    if not use_minus:
        t_lo = fdiv(num_base + s_lo, denom)
        t_hi = fdiv(num_base + s_hi, denom)
    else:
        t_lo = fdiv(num_base - s_hi, denom)
        t_hi = fdiv(num_base - s_lo, denom)
    # mu3 is strictly decreasing in t on INT_RIGHT
    m3_lo = mu3_ir_of_t(R, d, t_hi)
    m3_hi = mu3_ir_of_t(R, d, t_lo)
    return (D, s_lo, s_hi, exact, t_lo, t_hi, m3_lo, m3_hi)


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

    # 1. Exact INT_RIGHT witnesses (rational square discriminants)
    wirs = [
        ("WIR_1", Fraction(2, 5), Fraction(39, 200), Fraction(153, 3200), Fraction(3, 2), Fraction(1539, 128000)),
        ("WIR_2", Fraction(1, 5), Fraction(23, 180), Fraction(47, 1600), Fraction(5, 4), Fraction(911, 64000)),
        ("WIR_3", Fraction(1, 2), Fraction(31, 240), Fraction(23, 1000), Fraction(7, 5), Fraction(271, 50000)),
    ]
    for name, mu, d, v, t_exp, m3_exp in wirs:
        R = ONE - mu
        pe = p_edge(R, d, v)
        vkc = v_kc_right(R, d)
        D, s_lo, s_hi, exact, t_lo, t_hi, m3_lo, m3_hi = invert_ir(R, d, v, 12)
        t_vert = fdiv(R + d, TWO * R - d)
        a, b, pm, pp, pr = ir_weights(R, d, t_lo)
        cond = (
            d < R
            and d * d < v < vkc
            and pe < ZERO
            and exact
            and t_lo == t_hi == t_exp
            and m3_lo == m3_hi == m3_exp
            and t_lo > t_vert
            and D > R * R * R * R
            and q_ir(R, d, v, t_lo) == ZERO
            and pm > ZERO and pp > ZERO and pr > ZERO
            and pm + pp + pr == ONE
            and -a * pm + b * pp + R * pr == ZERO
            and a * pm + b * pp + R * pr == d
            and a * a * pm + b * b * pp + R * R * pr == v
        )
        check(
            name,
            cond,
            "t=" + str(t_lo) + " D=" + str(D) + " s=" + str(s_lo) + " m3=" + str(m3_lo),
        )

    # 2. Exact INT_2PT witness
    w2pts = [
        ("W2PT_1", Fraction(2, 5), Fraction(6, 25), Fraction(3, 50), Fraction(1, 5), Fraction(3, 10), Fraction(3, 500)),
        ("W2PT_EDGE", Fraction(2, 5), Fraction(9, 50), Fraction(27, 800), Fraction(3, 20), Fraction(9, 40), Fraction(81, 32000)),
    ]
    for name, mu, d, v, a_exp, b_exp, m3_exp in w2pts:
        R = ONE - mu
        pe = p_edge(R, d, v)
        D, s_lo, s_hi, exact, a_lo, a_hi, b_lo, b_hi, m3_lo, m3_hi = invert_2pt(d, v, 12)
        cond = (
            pe >= ZERO
            and exact
            and a_lo == a_hi == a_exp
            and b_lo == b_hi == b_exp
            and m3_lo == m3_hi == m3_exp
            and a_lo + b_lo == fdiv(TWO * v, d)
            and a_lo * b_lo == v
        )
        check(
            name,
            cond,
            "a=" + str(a_lo) + " b=" + str(b_lo) + " D=" + str(D) + " m3=" + str(m3_lo),
        )

    # 3. Irrational INT_RIGHT witness with certified 10^-12 isqrt bracketing
    mu_ir = Fraction(2, 5)
    R_ir = ONE - mu_ir
    d_ir = Fraction(1, 5)
    v_ir = Fraction(1, 20)
    pe_ir = p_edge(R_ir, d_ir, v_ir)
    vkc_ir = v_kc_right(R_ir, d_ir)
    D_ir, sl, sh, ex_ir, tl, th, ml, mh = invert_ir(R_ir, d_ir, v_ir, 12)
    t_vert_ir = fdiv(R_ir + d_ir, TWO * R_ir - d_ir)
    q_lo = q_ir(R_ir, d_ir, v_ir, tl)
    q_hi = q_ir(R_ir, d_ir, v_ir, th)
    # Check weights at both bracket endpoints stay strictly positive
    _, _, pm1, pp1, pr1 = ir_weights(R_ir, d_ir, tl)
    _, _, pm2, pp2, pr2 = ir_weights(R_ir, d_ir, th)
    # Check monotonicity certificate: d(t+1) - R(2t-1) < 0 at th
    mono_ok = d_ir * (th + ONE) < R_ir * (TWO * th - ONE)
    check(
        "WIR_IRR_12",
        d_ir < R_ir
        and d_ir * d_ir < v_ir < vkc_ir
        and pe_ir < ZERO
        and (not ex_ir)
        and (sh - sl == Fraction(1, 10 ** 12))
        and q_lo < ZERO and q_hi > ZERO
        and tl > t_vert_ir
        and D_ir > R_ir * R_ir * R_ir * R_ir
        and mono_ok
        and pm1 > ZERO and pp1 > ZERO and pr1 > ZERO
        and pm2 > ZERO and pp2 > ZERO and pr2 > ZERO
        and ml < mh
        and (mh - ml) < Fraction(1, 10 ** 12),
        "t_width=" + str(th - tl) + " m3_width=" + str(mh - ml) + " D=" + str(D_ir),
    )

    # 4. Irrational INT_2PT witness with certified 10^-12 isqrt bracketing
    mu_2i = Fraction(2, 5)
    R_2i = ONE - mu_2i
    d_2i = Fraction(1, 5)
    v_2i = Fraction(2, 49)
    pe_2i = p_edge(R_2i, d_2i, v_2i)
    D_2i, s2l, s2h, ex_2i, a2l, a2h, b2l, b2h, m2l, m2h = invert_2pt(d_2i, v_2i, 12)
    rplus_check = fdiv(TWO * a2l * a2l, b2h - a2l) >= R_2i
    check(
        "W2PT_IRR_12",
        pe_2i > ZERO
        and (not ex_2i)
        and (s2h - s2l == Fraction(1, 10 ** 12))
        and a2l > ZERO and a2h < b2l and b2h <= R_2i
        and rplus_check
        and m2l < m2h
        and (m2h - m2l) < Fraction(1, 10 ** 12),
        "a_width=" + str(a2h - a2l) + " m3_width=" + str(m2h - m2l) + " D=" + str(D_2i),
    )

    # 5. Certified scaling test for WIR_IRR_12 at k = 6, 12, 24
    widths_ok = True
    w_info = []
    for k in (6, 12, 24):
        _, slk, shk, exk, tlk, thk, mlk, mhk = invert_ir(R_ir, d_ir, v_ir, k)
        if exk or (shk - slk) != Fraction(1, 10 ** k) or not (mlk < mhk):
            widths_ok = False
        w_info.append("k" + str(k) + ":" + str((mhk - mlk) < Fraction(1, 10 ** k)))
    check("BRACKET_SCALING_IR", widths_ok, " ".join(w_info))

    # 6. Vertex separation certificate check at WIR_1, WIR_2, WIR_3
    # Theorem: t - t_vert > R / (2R - d) > 1/2
    vsep_ok = True
    for name, mu, d, v, t_exp, m3_exp in wirs:
        R = ONE - mu
        t_vert = fdiv(R + d, TWO * R - d)
        lhs = t_exp - t_vert
        rhs = fdiv(R, TWO * R - d)
        if not (lhs > rhs and rhs > Fraction(1, 2)):
            vsep_ok = False
    check("VERTEX_SEP_LOWER_BOUND", vsep_ok, "t - t_vert > R/(2R-d) > 1/2")

    # 7. Negative control: choosing the minus root in INT_RIGHT violates t > 1
    mu_n, d_n, v_n = Fraction(2, 5), Fraction(39, 200), Fraction(153, 3200)
    R_n = ONE - mu_n
    _, _, _, _, tm_lo, tm_hi, _, _ = invert_ir(R_n, d_n, v_n, 12, use_minus=True)
    check(
        "NEG_CTRL_MINUS_ROOT",
        tm_lo == tm_hi and tm_lo < ONE and q_ir(R_n, d_n, v_n, tm_lo) == ZERO,
        "t_minus=" + str(tm_lo) + " < 1 (inadmissible)",
    )

    # 8. Discriminant floor check at kink contact v = v_kc
    R_kc = Fraction(3, 5)
    d_kc = Fraction(1, 5)
    v_kc = v_kc_right(R_kc, d_kc)
    D_kc = R_kc * (R_kc * R_kc * R_kc + FOUR * R_kc * R_kc * d_kc - FOUR * (TWO * R_kc - d_kc) * v_kc)
    t_kc_exp = fdiv(TWO * R_kc + d_kc, TWO * R_kc - d_kc)
    _, s_kc_l, s_kc_h, ex_kc, t_kc_l, t_kc_h, _, _ = invert_ir(R_kc, d_kc, v_kc, 12)
    check(
        "DISC_FLOOR_KC",
        ex_kc and D_kc == R_kc * R_kc * R_kc * R_kc and t_kc_l == t_kc_h == t_kc_exp,
        "D_kc=R^4=" + str(D_kc) + " t_kc=" + str(t_kc_l),
    )

    print("SUMMARY: " + str(ok) + "/" + str(total) + " ALL_CHECKS_PASSED")


if __name__ == "__main__":
    run_all()
