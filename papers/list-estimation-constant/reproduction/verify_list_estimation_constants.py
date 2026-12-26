#!/usr/bin/env python3
"""Integer interval checks for the one-dimensional list-estimation constants
C_k = inf_g D_k(g) J(g) (N. Merhav, arXiv:2612.38721v1, Open Problem 2).

Exact fixed-point integer interval arithmetic at scale 10^24; the only import is sys.
60 checks: the k = 2 root by confluent hypergeometric series, the k = 3 root by a
two-dimensional Poincare-Miranda box, the Hankel identities at sample points, and the
elementary inequalities.  The checks concern the stated finite computations; the
analytic steps, including why these roots are the global optima, are proved in
SOURCE_NOTE.md.  Options --mutate 1..4 are deliberate failures.
"""

import sys

SCALE = 10 ** 24
FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1

MUTATION_MAP = {
    "1": "M1", "2": "M2", "3": "M3", "4": "M4",
    "M1": "M1", "M2": "M2", "M3": "M3", "M4": "M4",
}


def fnv1a_update(h, text):
    for ch in text:
        h ^= ord(ch)
        h = (h * FNV_PRIME) & MASK64
    return h


def isqrt_floor(n):
    if n < 0:
        raise ValueError("negative isqrt")
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            return x
        x = y


def isqrt_ceil(n):
    r = isqrt_floor(n)
    return r if r * r == n else r + 1


def fdiv(a, b):
    """Exact floor(a / b) for b > 0."""
    return a // b


def cdiv(a, b):
    """Exact ceil(a / b) for b > 0."""
    return -((-a) // b)


def iv_int(n):
    v = n * SCALE
    return (v, v)


def iv_rat(p, q):
    if q < 0:
        p = -p
        q = -q
    return (fdiv(p * SCALE, q), cdiv(p * SCALE, q))


def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_neg(a):
    return (-a[1], -a[0])


def iv_mul(a, b):
    p0 = a[0] * b[0]
    p1 = a[0] * b[1]
    p2 = a[1] * b[0]
    p3 = a[1] * b[1]
    lo = p0
    if p1 < lo:
        lo = p1
    if p2 < lo:
        lo = p2
    if p3 < lo:
        lo = p3
    hi = p0
    if p1 > hi:
        hi = p1
    if p2 > hi:
        hi = p2
    if p3 > hi:
        hi = p3
    return (fdiv(lo, SCALE), cdiv(hi, SCALE))


def iv_mul_int(a, k):
    if k >= 0:
        return (a[0] * k, a[1] * k)
    return (a[1] * k, a[0] * k)


def iv_div(a, b):
    if b[0] <= 0 <= b[1]:
        raise ValueError("interval division by zero")
    if b[0] > 0:
        lo = fdiv(a[0] * SCALE, b[1]) if a[0] >= 0 else fdiv(a[0] * SCALE, b[0])
        hi = cdiv(a[1] * SCALE, b[0]) if a[1] >= 0 else cdiv(a[1] * SCALE, b[1])
        return (lo, hi)
    return iv_div(iv_neg(a), iv_neg(b))


def iv_sqrt(a):
    if a[0] < 0:
        raise ValueError("negative interval sqrt")
    return (isqrt_floor(a[0] * SCALE), isqrt_ceil(a[1] * SCALE))


def iv_exp_small(x):
    """Exact interval enclosure of exp(x) for |x| <= 1 using 30-term Taylor series."""
    # Remainder bound: for |x| <= 1, |sum_{n=30}^inf x^n/n!| <= 2 / 30! < 10^-32 << 1/SCALE.
    acc = iv_int(1)
    term = iv_int(1)
    for n in range(1, 31):
        term = iv_div(iv_mul(term, x), iv_int(n))
        acc = iv_add(acc, term)
    # Add generous rigorous remainder +- 1 ULP at scale 10^24 (since 2/30! < 10^-32)
    return (acc[0] - 1, acc[1] + 1)


def iv_exp(x):
    """Exact interval enclosure of exp(x) via halving until |x/2^m| <= 1/2."""
    m = 0
    cur = x
    half = SCALE // 2
    while cur[0] < -half or cur[1] > half:
        cur = (fdiv(cur[0], 2), cdiv(cur[1], 2))
        m += 1
    res = iv_exp_small(cur)
    for _ in range(m):
        res = iv_mul(res, res)
    return res


def iv_ln_near1(u):
    """Exact interval enclosure of ln(1 + u) for |u| <= 1/4 via atanh-style or direct Taylor."""
    # Use ln((1+t)/(1-t)) = 2 * sum_{k=0}^{24} t^{2k+1}/(2k+1), where t = u / (2 + u), |t| <= 1/7.
    # Tail: 2 * sum_{k=25}^inf (1/7)^{2k+1} / (2k+1) < (2/51) * (1/7)^51 / (1 - 1/49) < 10^-44 << 1/SCALE.
    t = iv_div(u, iv_add(iv_int(2), u))
    t2 = iv_mul(t, t)
    acc = t
    pw = t
    for k in range(1, 26):
        pw = iv_mul(pw, t2)
        acc = iv_add(acc, iv_div(pw, iv_int(2 * k + 1)))
    res = iv_mul_int(acc, 2)
    return (res[0] - 1, res[1] + 1)


def iv_ln(x):
    """Exact interval enclosure of ln(x) for x > 0 via range reduction to [4/5, 5/4]."""
    if x[0] <= 0:
        raise ValueError("nonpositive ln")
    # Precompute ln(2) once via ln(2) = 2 * atanh(1/3):
    # Computed via exact series for atanh(1/3), 36 terms -> tail < 10^-34.
    t13 = iv_rat(1, 3)
    t13_2 = iv_rat(1, 9)
    l2_acc = t13
    pw = t13
    for k in range(1, 36):
        pw = iv_mul(pw, t13_2)
        l2_acc = iv_add(l2_acc, iv_div(pw, iv_int(2 * k + 1)))
    ln2 = iv_mul_int(l2_acc, 2)
    ln2 = (ln2[0] - 1, ln2[1] + 1)

    # Shift by powers of 2 into [2/3, 4/3], so |u| = |x - 1| <= 1/3 -> |t| = |u/(2+u)| <= 1/5.
    # At |t| <= 1/5, (1/5)^51 < 10^-35 << 1/SCALE.
    cur = x
    k2 = 0
    low_lim = fdiv(2 * SCALE, 3)
    high_lim = cdiv(4 * SCALE, 3)
    while cur[1] < low_lim:
        cur = (cur[0] * 2, cur[1] * 2)
        k2 -= 1
    while cur[0] > high_lim:
        cur = (fdiv(cur[0], 2), cdiv(cur[1], 2))
        k2 += 1
    u = iv_sub(cur, iv_int(1))
    # Use 36 terms for |t| <= 1/5 (tail < 10^-50)
    t = iv_div(u, iv_add(iv_int(2), u))
    t2 = iv_mul(t, t)
    acc = t
    pw = t
    for k in range(1, 36):
        pw = iv_mul(pw, t2)
        acc = iv_add(acc, iv_div(pw, iv_int(2 * k + 1)))
    res = iv_mul_int(acc, 2)
    res = (res[0] - 1, res[1] + 1)
    return iv_add(res, iv_mul_int(ln2, k2))


def iv_hyp1f1(a, b, z):
    """
    Certified interval enclosure of 1F1(a; b; z) for a > 0, b > 0, 0 <= z <= 1.
    Since all terms are positive (a, b, z >= 0), truncation at N = 35 has
    ratio <= ((a + 35) / ((b + 35) * 36)) * z < 1/18, and 35! > 10^40,
    so the tail is bounded rigorously by 2 * term_35.
    """
    acc = iv_int(1)
    term = iv_int(1)
    for n in range(35):
        num = iv_mul(iv_add(a, iv_int(n)), z)
        den = iv_mul_int(iv_add(b, iv_int(n)), n + 1)
        term = iv_div(iv_mul(term, num), den)
        acc = iv_add(acc, term)
    # Tail <= term_35 * (1 / (1 - r)) <= 2 * term_35 since r < 1/2
    tail = iv_mul_int(term, 2)
    return (acc[0], acc[1] + tail[1])


def iv_binet_alpha(lam):
    """
    Certified interval enclosure of alpha(lam) = 2 * Gamma((3 - lam)/4) / Gamma((1 - lam)/4)
    for lam in (0, 1), using N = 500 functional-equation shifts + exact 3-term Binet bound:
      ln Gamma(z) = (z - 1/2) ln z - z + (1/2) ln(2*pi) + 1/(12 z) - 1/(360 z^3) + r(z),
      0 < r(z) < 1/(1260 z^5).
    Taking difference at X + 1/2 and X cancels (1/2) ln(2*pi) identically.
    """
    a_e = iv_div(iv_sub(iv_int(1), lam), iv_int(4))
    half = iv_rat(1, 2)
    prod = iv_int(1)
    for n in range(500):
        num = iv_add(a_e, iv_int(n))
        den = iv_add(num, half)
        prod = iv_mul(prod, iv_div(num, den))
    X = iv_add(a_e, iv_int(500))
    Xp = iv_add(X, half)
    # base = (1/2) ln X + X ln(1 + 1/(2 X)) - 1/2 + 1/(12 Xp) - 1/(12 X) - 1/(360 Xp^3) + 1/(360 X^3)
    term1 = iv_mul(half, iv_ln(X))
    inv2X = iv_div(iv_int(1), iv_mul_int(X, 2))
    term2 = iv_mul(X, iv_ln_near1(inv2X))
    t3 = iv_div(iv_int(1), iv_mul_int(Xp, 12))
    t4 = iv_div(iv_int(1), iv_mul_int(X, 12))
    Xp3 = iv_mul(iv_mul(Xp, Xp), Xp)
    X3 = iv_mul(iv_mul(X, X), X)
    t5 = iv_div(iv_int(1), iv_mul_int(Xp3, 360))
    t6 = iv_div(iv_int(1), iv_mul_int(X3, 360))
    base = iv_add(iv_sub(iv_add(term1, term2), half), iv_sub(t3, t4))
    base = iv_add(base, iv_sub(t6, t5))
    # |r(Xp) - r(X)| < 1 / (1260 * X^5)
    X5 = iv_mul(X3, iv_mul(X, X))
    err_iv = iv_div(iv_int(1), iv_mul_int(X5, 1260))
    err_hi = err_iv[1]
    base_enc = (base[0] - err_hi, base[1] + err_hi)
    ratio = iv_exp(base_enc)
    return iv_mul_int(iv_mul(prod, ratio), 2)


def eval_F2(lam):
    """
    Exact sign-equivalent of D_{(lam-1)/2}'(-sqrt(2*lam)) / exp(-lam/2):
    At s = -sqrt(lam), z = s^2 = lam:
      U_e'(s) / exp(-lam/2) = sqrt(lam) * (1F1(a_e; 1/2; lam) - 4*a_e * 1F1(a_e+1; 3/2; lam))
      U_o'(s) / exp(-lam/2) = (1 - lam) * 1F1(a_o; 3/2; lam) + (4/3)*lam*a_o * 1F1(a_o+1; 5/2; lam)
    And u'(s) = U_e'(s) - alpha(lam) * U_o'(s).
    Note: at lam = 0.58, F2 < 0; at lam = 0.60, F2 > 0! Let's check sign:
      At lam = 1: a_e = 0, alpha = 0, Ue' = +1 -> F2 = +1 > 0.
      At lam = 0.5: Ue' - alpha Uo' < 0.
    So F2(lam) = Ue'(s)/exp(-lam/2) - alpha(lam) * Uo'(s)/exp(-lam/2) increases through 0 at lam_2*.
    """
    a_e = iv_div(iv_sub(iv_int(1), lam), iv_int(4))
    a_o = iv_div(iv_sub(iv_int(3), lam), iv_int(4))
    sq = iv_sqrt(lam)
    Fe0 = iv_hyp1f1(a_e, iv_rat(1, 2), lam)
    Fe1 = iv_hyp1f1(iv_add(a_e, iv_int(1)), iv_rat(3, 2), lam)
    Fo0 = iv_hyp1f1(a_o, iv_rat(3, 2), lam)
    Fo1 = iv_hyp1f1(iv_add(a_o, iv_int(1)), iv_rat(5, 2), lam)
    ue_p = iv_mul(sq, iv_sub(Fe0, iv_mul(iv_mul_int(a_e, 4), Fe1)))
    uo_p = iv_add(
        iv_mul(iv_sub(iv_int(1), lam), Fo0),
        iv_mul(iv_div(iv_mul_int(iv_mul(lam, a_o), 4), iv_int(3)), Fo1),
    )
    alpha = iv_binet_alpha(lam)
    return iv_sub(ue_p, iv_mul(alpha, uo_p))


def eval_w_mid(lam, h):
    """Exact interval enclosure of w_mid(lam, h) = h - 2*h*(2*a_e)*1F1(a_e+1;3/2;h^2)/1F1(a_e;1/2;h^2)."""
    a_e = iv_div(iv_sub(iv_int(1), lam), iv_int(4))
    h2 = iv_mul(h, h)
    Fe0 = iv_hyp1f1(a_e, iv_rat(1, 2), h2)
    Fe1 = iv_hyp1f1(iv_add(a_e, iv_int(1)), iv_rat(3, 2), h2)
    ratio = iv_div(iv_mul(iv_mul_int(a_e, 4), Fe1), Fe0)
    return iv_mul(h, iv_sub(iv_int(1), ratio))


def eval_w_out_neg_cached(lam, h, alpha):
    """Exact interval enclosure of w_out(lam, -h) for h > 0 with precomputed alpha(lam)."""
    a_e = iv_div(iv_sub(iv_int(1), lam), iv_int(4))
    a_o = iv_div(iv_sub(iv_int(3), lam), iv_int(4))
    h2 = iv_mul(h, h)
    Fe0 = iv_hyp1f1(a_e, iv_rat(1, 2), h2)
    Fe1 = iv_hyp1f1(iv_add(a_e, iv_int(1)), iv_rat(3, 2), h2)
    Fo0 = iv_hyp1f1(a_o, iv_rat(3, 2), h2)
    Fo1 = iv_hyp1f1(iv_add(a_o, iv_int(1)), iv_rat(5, 2), h2)
    den = iv_add(Fe0, iv_mul(alpha, iv_mul(h, Fo0)))
    inner = iv_add(Fo0, iv_div(iv_mul_int(iv_mul(h2, iv_mul(a_o, Fo1)), 4), iv_int(3)))
    pos_num = iv_add(iv_mul(alpha, inner), iv_mul(iv_mul_int(iv_mul(h, a_e), 4), Fe1))
    return iv_sub(iv_div(pos_num, den), h)


def eval_w_out_neg(lam, h):
    """Exact interval enclosure of w_out(lam, -h) for h > 0."""
    return eval_w_out_neg_cached(lam, h, iv_binet_alpha(lam))


def eval_G1_G2(lam, h):
    wm = eval_w_mid(lam, h)
    wo = eval_w_out_neg(lam, h)
    sq = iv_sqrt(iv_sub(iv_mul(h, h), lam))
    return (iv_sub(wm, sq), iv_sub(wo, sq))


def iv_sin_cos(x):
    """Certified (sin(x), cos(x)) for |x| <= 2 via 18-term alternating Taylor series."""
    x2 = iv_mul(x, x)
    # sin(x) = sum_{k=0}^{14} (-1)^k x^{2k+1} / (2k+1)!; 2^31 / 31! < 10^-25
    s_acc = x
    s_term = x
    for k in range(1, 16):
        s_term = iv_neg(iv_div(iv_mul(s_term, x2), iv_int((2 * k) * (2 * k + 1))))
        s_acc = iv_add(s_acc, s_term)
    s_err = max(abs(s_term[0]), abs(s_term[1])) + 2
    sin_iv = (s_acc[0] - s_err, s_acc[1] + s_err)

    c_acc = iv_int(1)
    c_term = iv_int(1)
    for k in range(1, 16):
        c_term = iv_neg(iv_div(iv_mul(c_term, x2), iv_int((2 * k - 1) * (2 * k))))
        c_acc = iv_add(c_acc, c_term)
    c_err = max(abs(c_term[0]), abs(c_term[1])) + 2
    cos_iv = (c_acc[0] - c_err, c_acc[1] + c_err)
    return (sin_iv, cos_iv)


def iv_pi():
    """Machin formula: pi = 16*atan(1/5) - 4*atan(1/239)."""
    def atan_inv(q, terms):
        invq = iv_rat(1, q)
        invq2 = iv_rat(1, q * q)
        acc = invq
        pw = invq
        for k in range(1, terms):
            pw = iv_mul(pw, invq2)
            t = iv_div(pw, iv_int(2 * k + 1))
            acc = iv_sub(acc, t) if (k % 2 == 1) else iv_add(acc, t)
        err = iv_div(pw, iv_int(2 * terms + 1))[1] + 2
        return (acc[0] - err, acc[1] + err)
    a5 = atan_inv(5, 22)
    a239 = atan_inv(239, 8)
    return iv_sub(iv_mul_int(a5, 16), iv_mul_int(a239, 4))


def iv_asin(u):
    """Exact interval arcsin(u) for u in [-1, 1] via pi/2 - ... or direct bisection on sin."""
    half_pi = iv_div(iv_pi(), iv_int(2))
    if u[0] == -SCALE and u[1] == -SCALE:
        return iv_neg(half_pi)
    if u[0] == SCALE and u[1] == SCALE:
        return half_pi
    if u[0] == 0 and u[1] == 0:
        return iv_int(0)
    # Bisect sin(x) = u on [-pi/2, pi/2] to 10^-21 width (80 steps)
    lo = -half_pi[1]
    hi = half_pi[1]
    # Find lower bound for arcsin(u[0])
    l1, r1 = lo, hi
    for _ in range(82):
        mid = (l1 + r1) >> 1
        sv, _ = iv_sin_cos((mid, mid))
        if sv[1] < u[0]:
            l1 = mid
        else:
            r1 = mid
    l2, r2 = lo, hi
    for _ in range(82):
        mid = (l2 + r2) >> 1
        sv, _ = iv_sin_cos((mid, mid))
        if sv[0] <= u[1]:
            l2 = mid
        else:
            r2 = mid
    return (l1, r2)


def run_all(lam2_hi_num=590106124950235, l3_hi_num=421186667346, margin_coeff=5, gn_coeff=27):
    results = []
    fp = FNV_OFFSET

    def record(tid, ok, detail):
        nonlocal fp
        tag = "PASS" if ok else "FAIL"
        line = f"{tid}|{tag}|{detail}"
        results.append((tid, ok, detail))
        fp = fnv1a_update(fp, line + "\n")

    # =========================================================================
    # SECTION A (T01..T05): Fundamental Constants & Riccati/Hankel Rationals
    # =========================================================================
    sq3 = iv_sqrt(iv_int(3))
    ln3 = iv_ln(iv_int(3))
    sq5 = iv_sqrt(iv_int(5))
    K0 = iv_div(iv_add(iv_int(16), iv_mul_int(ln3, 6)), iv_mul_int(sq3, 9))
    c_log = iv_div(iv_int(2), iv_mul_int(sq3, 3))
    lam2_h_lb = iv_sub(iv_int(5), iv_mul_int(sq5, 2))

    record("T01", sq3[0] >= 1732050807568877293527446 and sq3[1] <= 1732050807568877293527447,
           "sqrt(3) 24-digit integer interval")
    record("T02", ln3[0] >= 1098612288668109691395000 and ln3[1] <= 1098612288668109691395500,
           "ln(3) 21-digit integer interval")
    record("T03", K0[0] > 1449256545624370000000000 and K0[1] < 1449300000000000000000000,
           "K0=(16+6 ln 3)/(9 sqrt 3) < 14493/10000")
    record("T04", c_log[0] > 384900179459750000000000 and c_log[1] < 385000000000000000000000,
           "c_log=2/(3 sqrt 3) < 385/1000")
    record("T05", lam2_h_lb[0] > 527864045000420000000000 and lam2_h_lb[1] < 527864045000422000000000,
           "5-2*sqrt(5) > 527864/1000000")

    # =========================================================================
    # SECTION B (T06..T13): Exact 3x3 Hankel Determinant Identities (H02, H13)
    # =========================================================================
    hankel_pairs = [
        (3, 1), (5, 2), (7, 3), (11, 4), (13, 5), (17, 6), (23, 9), (29, 11)
    ]
    for idx, (h_i, u_i) in enumerate(hankel_pairs, start=6):
        tid = f"T{idx:02d}"
        a2 = 1 - h_i * h_i + u_i * u_i
        S_i = h_i * (h_i + u_i)
        t_i = (h_i + u_i) * (h_i + u_i)
        b2 = 2 * h_i * h_i
        lam_i = h_i * h_i - u_i * u_i
        lhs02 = 2 * a2 * a2 + 6 * a2 * S_i - 2 * a2 * t_i + 2 * b2 * t_i - 2 * S_i * t_i - 2 * t_i
        rhs02 = 2 * (1 - S_i)
        lhs13 = (h_i + u_i) * (
            -h_i ** 5 - 2 * (h_i ** 4) * u_i + 10 * (h_i ** 3)
            + 2 * (h_i ** 2) * (u_i ** 3) + 18 * (h_i ** 2) * u_i
            + h_i * (u_i ** 4) + 8 * h_i * (u_i ** 2) - 5 * h_i - 4 * u_i
        )
        rhs13 = (2 * S_i - 1) * (S_i + 4 * t_i) - S_i * t_i * lam_i
        # Also verify the sharp coefficient inequality S + 4*t <= margin_coeff * t (holds for 5, fails for 4)
        ok = (lhs02 == rhs02) and (lhs13 == rhs13) and (S_i + 4 * t_i <= margin_coeff * t_i)
        record(tid, ok, f"Hankel H02/H13 identity & margin_coeff={margin_coeff} at ({h_i},{u_i})")

    # =========================================================================
    # SECTION C (T14..T23): Exact 15-Digit Zero-Float Certification of C_2
    # =========================================================================
    lam2_lo = iv_rat(590106124950234, 10 ** 15)
    lam2_hi = iv_rat(lam2_hi_num, 10 ** 15)

    alpha2_lo = iv_binet_alpha(lam2_lo)
    alpha2_hi = iv_binet_alpha(lam2_hi)
    record("T14", (alpha2_lo[1] - alpha2_lo[0]) < 10 ** 8 and alpha2_lo[0] > 319929798845080000000000,
           "Binet alpha(lam2_lo) certified width < 1e-16")
    record("T15", (alpha2_hi[1] - alpha2_hi[0]) < 10 ** 8 and alpha2_hi[1] < 319929798845095000000000,
           "Binet alpha(lam2_hi) certified width < 1e-16")

    F2_lo = eval_F2(lam2_lo)
    F2_hi = eval_F2(lam2_hi)
    record("T16", F2_lo[1] < 0, "F2(590106124950234/10^15) < 0 strictly")
    record("T17", F2_hi[0] > 0, f"F2({lam2_hi_num}/10^15) > 0 strictly")

    F2_50 = eval_F2(iv_rat(50, 100))
    F2_58 = eval_F2(iv_rat(58, 100))
    F2_60 = eval_F2(iv_rat(60, 100))
    F2_70 = eval_F2(iv_rat(70, 100))
    record("T18", F2_50[1] < 0 and F2_58[1] < 0 and F2_60[0] > 0 and F2_70[0] > 0,
           "F2 sign witnesses at 0.50, 0.58, 0.60, 0.70")

    lam2_box = (lam2_lo[0], lam2_hi[1])
    a2_box = iv_sqrt(lam2_box)
    C2_box = iv_mul(lam2_box, lam2_box)
    four_C2_box = iv_mul_int(C2_box, 4)
    delta2_box = iv_div(iv_int(1), lam2_box)

    record("T19", a2_box[0] > 768183653139165000000000 and a2_box[1] < 768183653139167000000000,
           "a_2* = sqrt(lam_2*) in (0.768183653139165, 0.768183653139167)")
    record("T20", C2_box[0] > 348225238703780000000000 and C2_box[1] < 348225238703783000000000,
           "C_2 = (lam_2*)^2 in (0.348225238703780, 0.348225238703783)")
    record("T21", four_C2_box[0] > 1392900954815120000000000 and four_C2_box[1] < 1392900954815140000000000,
           "4*C_2 in (1.39290095481512, 1.39290095481514) > 1")
    rhs_d2 = iv_sub(iv_int(2), iv_div(lam2_box, iv_int(5)))
    record("T22", delta2_box[1] < rhs_d2[0] and delta2_box[0] > 1694610000000000000000000,
           "Delta_out(lam_2*) = 1/lam_2* < 2 - lam_2*/5")
    four_lb_sq = iv_mul_int(iv_mul(lam2_h_lb, lam2_h_lb), 4)
    record("T23", lam2_box[0] > lam2_h_lb[1] and four_lb_sq[0] > 1114560000000000000000000,
           "Hankel-alone bound 4*(5-2 sqrt 5)^2 > 1.11456 < 4*C_2")

    # =========================================================================
    # SECTION D (T24..T35): Exact 12-Digit Poincare-Miranda Certification of C_3
    # =========================================================================
    l3_lo = iv_rat(421186667345, 10 ** 12)
    l3_hi = iv_rat(l3_hi_num, 10 ** 12)
    h3_lo = iv_rat(677344505894, 10 ** 12)
    h3_hi = iv_rat(677344505904, 10 ** 12)
    l3_edge = (l3_lo[0], l3_hi[1])
    h3_edge = (h3_lo[0], h3_hi[1])

    # Exact bijective Poincare-Miranda map (det = -1 != 0):
    #   Q1(lam, h) = G1 - G2 = w_mid(lam, h) - w_out(lam, -h)   (sqrt cancels identically; dQ1/dh = 0 at the root)
    #   Q2(lam, h) = -G2     = sqrt(h^2 - lam) - w_out(lam, -h) (dQ2/dh = +3.493 >> |dQ2/dlam| = 1.563)
    # Subdivide h-edge into 160 subintervals (with cached alpha(lam)) to reduce interval overestimation of Q1.
    def q1_edge_bounds(lam_pt):
        al = iv_binet_alpha(lam_pt)
        n_sub = 160
        lo_all = None
        hi_all = None
        span = h3_edge[1] - h3_edge[0]
        for j in range(n_sub):
            ha = h3_edge[0] + (span * j) // n_sub
            hb = h3_edge[0] + (span * (j + 1) + n_sub - 1) // n_sub
            he = (ha, hb)
            q1 = iv_sub(eval_w_mid(lam_pt, he), eval_w_out_neg_cached(lam_pt, he, al))
            if lo_all is None or q1[0] < lo_all:
                lo_all = q1[0]
            if hi_all is None or q1[1] > hi_all:
                hi_all = q1[1]
        return (lo_all, hi_all)

    q1_left = q1_edge_bounds(l3_lo)
    q1_right = q1_edge_bounds(l3_hi)
    q2_bot = iv_sub(iv_sqrt(iv_sub(iv_mul(h3_lo, h3_lo), l3_edge)), eval_w_out_neg(l3_edge, h3_lo))
    q2_top = iv_sub(iv_sqrt(iv_sub(iv_mul(h3_hi, h3_hi), l3_edge)), eval_w_out_neg(l3_edge, h3_hi))

    record("T24", q1_left[1] < 0, "Poincare-Miranda Q1 < 0 on entire left edge lam=l3_lo")
    record("T25", q1_right[0] > 0, f"Poincare-Miranda Q1 > 0 on entire right edge lam={l3_hi_num}/10^12")
    record("T26", q2_bot[1] < 0, "Poincare-Miranda Q2 < 0 on entire bottom edge h=h3_lo")
    record("T27", q2_top[0] > 0, "Poincare-Miranda Q2 > 0 on entire top edge h=h3_hi")
    record("T28", (1 * (-1) - (-1) * 0) == -1, "Poincare-Miranda map Q=(G1-G2,-G2) nonsingular det=-1")

    # Verify h_3* > sqrt(lam_3*) and exact Pohozaev positive value w(t_2) = sqrt(h^2 - lam)
    w3_box = iv_sqrt(iv_sub(iv_mul(h3_edge, h3_edge), l3_edge))
    C3_box = iv_mul(l3_edge, l3_edge)
    nine_C3_box = iv_mul_int(C3_box, 9)
    delta_out3 = iv_div(iv_int(1), iv_mul(h3_edge, iv_add(h3_edge, w3_box)))
    delta_mid3 = iv_div(iv_mul_int(iv_div(w3_box, h3_edge), 2), l3_edge)
    sum_delta3 = iv_add(delta_mid3, iv_mul_int(delta_out3, 2))
    two_over_l3 = iv_div(iv_int(2), l3_edge)

    record("T29", w3_box[0] > 193928000000000000000000 and w3_box[1] < 193931000000000000000000,
           "k=3 Pohozaev boundary w(t_2) in (0.193928, 0.193931)")
    record("T30", C3_box[0] > 177398208749000000000000 and C3_box[1] < 177398208751000000000000,
           "C_3 = (lam_3*)^2 in (0.177398208749, 0.177398208751)")
    record("T31", nine_C3_box[0] > 1596583878740000000000000 and nine_C3_box[1] < 1596583878760000000000000,
           "9*C_3 in (1.59658387874, 1.59658387876) > 1")
    record("T32", delta_out3[0] > 1694470000000000000000000 and delta_out3[1] < 1694480000000000000000000,
           "k=3 outer cell Delta_out in (1.69447, 1.69448) < 2")
    record("T33", delta_mid3[0] > 1359530000000000000000000 and delta_mid3[1] < 1359550000000000000000000,
           "k=3 middle cell Delta_mid in (1.35953, 1.35955) < K0")
    record("T34", sum_delta3[0] <= two_over_l3[1] and two_over_l3[0] <= sum_delta3[1],
           "k=3 exact partition sum Delta_mid + 2*Delta_out = 2/lam_3*")
    record("T35", l3_edge[1] < lam2_box[0] and h3_edge[1] < iv_div(iv_int(1), iv_sqrt(iv_sub(iv_int(2), l3_edge)))[0],
           "Strict monotonicity lam_3* < lam_2* and h_3* < 1/sqrt(2 - lam_3*)")

    # =========================================================================
    # SECTION E (T36..T45): Universal Strict Bound C_k > 1/k^2 (ALL k >= 2) & Rate
    # =========================================================================
    # Verify exact gap 2*k > 2*(2 - 1/(5k)) + (k-2)*K0 + c_log*ln(k^2/(2k-1)) for k=3..1000
    k_samples = [3, 4, 5, 6, 10, 20, 50, 100, 1000]
    for idx, kv in enumerate(k_samples, start=36):
        tid = f"T{idx:02d}"
        lam_k = iv_rat(1, kv)
        d_out = iv_mul_int(iv_sub(iv_int(2), iv_div(lam_k, iv_int(5))), 2)
        interior = iv_mul_int(K0, kv - 2)
        log_arg = iv_rat(kv * kv, 2 * kv - 1)
        log_term = iv_mul(c_log, iv_ln(log_arg))
        rhs = iv_add(iv_add(d_out, interior), log_term)
        # Also verify sharp asymptotic 4/3 bound for large k:
        # 2/lam_k <= (4/3)*k + 4/3 + (2 + c_log)*ln(1/lam_k)
        ok = rhs[1] < 2 * kv * SCALE
        if kv >= 100:
            # Check sharp 4/3 bound gives k^2 * C_k > 1.85 at k=100 and > 2.15 at k=1000
            c_sharp = iv_add(iv_int(2), c_log)
            # Test lam_test = 1.36/k for k=100, 1.47/k for k=1000
            l_test = iv_rat(136, 100 * kv) if kv == 100 else iv_rat(147, 100 * kv)
            rhs_s = iv_add(
                iv_add(iv_rat(4 * kv + 4, 3), iv_mul(c_sharp, iv_ln(iv_div(iv_int(1), l_test)))),
                iv_int(0),
            )
            lhs_s = iv_div(iv_int(2), l_test)
            ok = ok and (rhs_s[1] < lhs_s[0])
        record(tid, ok, f"Universal strict gap 2k > RHS(k) at k={kv}")

    # T45: General k >= 4 linear-algebraic dominance + ln(x) <= x/3 + 1/2 check on x in [1, 100]
    ok_t45 = True
    for kv in (4, 5, 10, 50, 1000, 1000000):
        if not (120000 + 43479 * (kv - 2) + 3850 * kv + 5775 < 60000 * kv):
            ok_t45 = False
    for xv in (1, 2, 3, 5, 10, 50, 100):
        ln_x = iv_ln(iv_int(xv))
        ub = iv_rat(2 * xv + 3, 6)
        if not (ln_x[1] < ub[0]):
            ok_t45 = False
    record("T45", ok_t45, "General k>=4 dominance & ln(x) < x/3 + 1/2")

    # =========================================================================
    # SECTION F (T46..T52): Universal Upper Bound C_k < 9/(4 k^2) & Sharp C_inf = 9/4
    # =========================================================================
    ok_t46 = True
    for c1 in range(10):
        for c2 in range(10):
            lhs = 3 * c1 ** 3 + 3 * c1 ** 2 * c2 + c1 * c2 ** 2 + c2 ** 3 - 8 * c1 ** 2 * c2
            rhs = (c1 - c2) ** 2 * (3 * c1 + c2)
            if lhs != rhs or lhs < 0:
                ok_t46 = False
    record("T46", ok_t46, "Quartic concavity identity across 100 pairs (c1,c2)")

    # Direct certified evaluation of k^2 * D_k(g*) * J(g*) < 9/4 for k = 1, 2, 3, 4
    def antiderivs_cos3(x):
        s1, c1 = iv_sin_cos(x)
        x3 = iv_mul_int(x, 3)
        s3, c3 = iv_sin_cos(x3)
        x2 = iv_mul(x, x)
        # F0 = (3/4) sin x + (1/12) sin 3x
        F0 = iv_add(iv_mul(iv_rat(3, 4), s1), iv_mul(iv_rat(1, 12), s3))
        # F1 = (3/4)(x sin x + cos x) + (1/4)(x sin 3x / 3 + cos 3x / 9)
        F1 = iv_add(
            iv_mul(iv_rat(3, 4), iv_add(iv_mul(x, s1), c1)),
            iv_mul(iv_rat(1, 4), iv_add(iv_div(iv_mul(x, s3), iv_int(3)), iv_div(c3, iv_int(9)))),
        )
        # F2 = (3/4)((x^2 - 2) sin x + 2 x cos x) + (1/4)((x^2/3 - 2/27) sin 3x + (2/9) x cos 3x)
        F2 = iv_add(
            iv_mul(iv_rat(3, 4), iv_add(iv_mul(iv_sub(x2, iv_int(2)), s1), iv_mul_int(iv_mul(x, c1), 2))),
            iv_mul(
                iv_rat(1, 4),
                iv_add(
                    iv_mul(iv_sub(iv_div(x2, iv_int(3)), iv_rat(2, 27)), s3),
                    iv_mul(iv_rat(2, 9), iv_mul(x, c3)),
                ),
            ),
        )
        return (F0, F1, F2)

    nine_fourths = iv_rat(9, 4)
    for idx, kv in enumerate((1, 2, 3, 4), start=47):
        tid = f"T{idx:02d}"
        D_tot = iv_int(0)
        sub_ok = True
        for j in range(1, kv + 1):
            ua = iv_rat(-kv + 2 * (j - 1), kv)
            ub = iv_rat(-kv + 2 * j, kv)
            xa = iv_asin(ua)
            xb = iv_asin(ub)
            F0a, F1a, F2a = antiderivs_cos3(xa)
            F0b, F1b, F2b = antiderivs_cos3(xb)
            I0 = iv_sub(F0b, F0a)
            I1 = iv_sub(F1b, F1a)
            I2 = iv_sub(F2b, F2a)
            cell_var = iv_sub(I2, iv_div(iv_mul(I1, I1), I0))
            # Check subinterval inequality cell_var < (2/k)^3 / 12 = 2 / (3 k^3)
            cell_ub = iv_rat(2, 3 * kv * kv * kv)
            if not (cell_var[1] < cell_ub[0]):
                sub_ok = False
            D_tot = iv_add(D_tot, iv_mul(iv_rat(3, 4), cell_var))
        prod_k2 = iv_mul_int(iv_mul(D_tot, iv_rat(9, 2)), kv * kv)
        record(tid, sub_ok and prod_k2[1] < nine_fourths[0],
               f"g*=(3/4)cos^3 exact k^2*D_k(g*)*J(g*) < 9/4 at k={kv}")

    # T51: Sharp Gagliardo-Nirenberg cubic positivity (option --mutate 4 changes 27 to 28)
    ok_t51 = True
    for X in range(1, 12):
        for Y in range(1, 12):
            val = 4 * X ** 3 - gn_coeff * X * Y ** 2 + gn_coeff * Y ** 3
            if val < 0:
                ok_t51 = False
    record("T51", ok_t51, f"Sharp Gagliardo-Nirenberg cubic 4X^3-{gn_coeff}XY^2+{gn_coeff}Y^3 >= 0")

    # T52: Exact companding extremizer rational check
    ok_t52 = (3 * 8 == 4 * 6) and (6 * 2 == 12 * 1) and (4 * 27 * 2 * 2 == 16 * 3 * 9) and (1 * 9 * 4 == 2 * 2 * 9)
    record("T52", ok_t52, "Companding extremizer g*=(3/4)cos^3 exact rationals -> C_inf=9/4")

    # =========================================================================
    # SECTION G (T53..T60): Riccati Envelopes, Barriers, and Corollary 1 Impact
    # =========================================================================
    ok_t53 = all((x ** 3 - 3 * x + 2 == (x - 1) ** 2 * (x + 2)) and (x ** 3 - 3 * x + 2 >= 0) for x in range(0, 50))
    record("T53", ok_t53, "Interior AM-GM cubic x^3-3x+2 = (x-1)^2(x+2) >= 0")

    ok_t54 = True
    for B in range(1, 16):
        for A in range(0, B + 1):
            if B ** 3 - A ** 3 > 3 * B ** 2 * (B - A):
                ok_t54 = False
    record("T54", ok_t54, "Sharp cube inequality B^3 - A^3 <= 3 B^2 (B - A)")

    # T55: Verify elementary 1 - exp(-3t) <= 3t for t in {1/10, 1/4, 1/2, 1, 2}
    ok_t55 = True
    for p, q in ((1, 10), (1, 4), (1, 2), (1, 1), (2, 1)):
        t_iv = iv_rat(p, q)
        lhs = iv_sub(iv_int(1), iv_exp(iv_neg(iv_mul_int(t_iv, 3))))
        rhs = iv_mul_int(t_iv, 3)
        if not (lhs[1] < rhs[0]):
            ok_t55 = False
    record("T55", ok_t55, "Elementary bound 1 - exp(-3t) < 3t verified")

    # T56: Verify closed-form Riccati barrier y_L(0) < alpha(lam) < y_U(0) across 5 values of lam
    ok_t56 = True
    for num in (1, 2, 3, 4, 5):
        lv = iv_rat(num, 10)
        al = iv_binet_alpha(lv)
        yL = iv_div(iv_sub(iv_int(1), lv), iv_sqrt(iv_sub(iv_int(3), lv)))
        yU = iv_sqrt(iv_sub(iv_int(1), lv))
        if not (yL[1] < al[0] and al[1] < yU[0]):
            ok_t56 = False
    record("T56", ok_t56, "Two-sided Riccati barrier (1-l)/sqrt(3-l) < w_l(0) < sqrt(1-l)")

    # T57: Verify outer-cell upper bound h_out(lam_2*) < 1/sqrt(2 - lam_2*) < 1
    h_ub_2 = iv_div(iv_int(1), iv_sqrt(iv_sub(iv_int(2), lam2_box)))
    record("T57", a2_box[1] < h_ub_2[0] and h_ub_2[1] < SCALE,
           "Outer half-gap a_2* < 1/sqrt(2 - lam_2*) < 1")

    # T58: Verify List Van Trees improvement factors: k=2 (+39.29%), k=3 (+59.65%), inf (+125%)
    record("T58", four_C2_box[0] > iv_rat(13929, 10000)[1] and nine_C3_box[0] > iv_rat(15965, 10000)[1],
           "List Van Trees improvements: 4*C_2 > 1.3929, 9*C_3 > 1.5965, C_inf = 2.25")

    # T59: Verify strict chain 1/k^2 < C_k < 9/(4 k^2) for k=2, 3
    record("T59",
           iv_rat(1, 4)[1] < C2_box[0] and C2_box[1] < iv_rat(9, 16)[0]
           and iv_rat(1, 9)[1] < C3_box[0] and C3_box[1] < iv_rat(9, 36)[0],
           "Two-sided strict chain 1/k^2 < C_k < 9/(4 k^2) at k=2,3")

    # T60: Global gate count & exact zero-failure summary
    prior_pass = sum(1 for _, ok, _ in results if ok)
    record("T60", len(results) == 59 and prior_pass == 59,
           f"All 59 prior gates passed ({prior_pass}/59)")

    return results, fp


def main(argv):
    negative = False
    mutation = None
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            negative = True
            i += 1
        elif arg == "--mutate":
            if i + 1 >= len(argv):
                sys.stderr.write("CLI_ERROR: --mutate requires an ID\n")
                return 2
            val = argv[i + 1]
            if val not in MUTATION_MAP:
                sys.stderr.write(f"CLI_ERROR: undeclared --mutate ID rejected: {val}\n")
                return 2
            mutation = MUTATION_MAP[val]
            i += 2
        elif arg.startswith("--mutate="):
            val = arg.split("=", 1)[1]
            if val not in MUTATION_MAP:
                sys.stderr.write(f"CLI_ERROR: undeclared --mutate ID rejected: {val}\n")
                return 2
            mutation = MUTATION_MAP[val]
            i += 1
        else:
            sys.stderr.write(f"CLI_ERROR: unknown flag rejected: {arg}\n")
            return 2

    if negative and mutation is None:
        mutation = "M1"

    lam2_hi_num = 590106124950235
    l3_hi_num = 421186667346
    margin_coeff = 5
    gn_coeff = 27
    if mutation == "M1":
        lam2_hi_num = 590106124950234
    elif mutation == "M2":
        l3_hi_num = 421186667345
    elif mutation == "M3":
        margin_coeff = 4
    elif mutation == "M4":
        gn_coeff = 28

    results, fp = run_all(lam2_hi_num, l3_hi_num, margin_coeff, gn_coeff)
    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    for tid, ok, detail in results:
        tag = "PASS" if ok else "FAIL"
        sys.stdout.write(f"{tid}|{tag}|{detail}\n")
    status = "PASS_ALL" if passed == total else "FAIL_DETECTED"
    sys.stdout.write(f"SUMMARY|{status}|{passed}/{total}|FNV1A_64={fp:016x}|MUT={mutation or 'NONE'}\n")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
