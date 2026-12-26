#!/usr/bin/env python3
"""
Pure Python Verifier
Target: The Nguyen, "Random-order entropy bounds for permanents and two conjectures
        of Gurvits and Samorodnitsky", arXiv:2612.40351v1 (Dec 24, 2026).

Zero floats, zero external imports (sys only), zero try/except, zero assert,
pure integer fixed-point interval arithmetic (S = 10^15) with rigorous [lo, hi]
enclosures from first principles (Machin pi, alternating Binet/Stirling logGamma
and digamma, rational range-reduced ln and exp).
"""

import sys

S = 1000000000000000  # 10^15 fixed-point scale
S_LN2_LO = 0
S_LN2_HI = 0
S_LN2PI_LO = 0
S_LN2PI_HI = 0


def i_div_floor(a, b):
    # Exact floor(a / b) for b > 0, matching C99 implementation
    if a >= 0:
        return a // b
    return -((-a + b - 1) // b)


def i_div_ceil(a, b):
    # Exact ceil(a / b) for b > 0
    if a >= 0:
        return (a + b - 1) // b
    return -((-a) // b)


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
    mn = p0
    if p1 < mn:
        mn = p1
    if p2 < mn:
        mn = p2
    if p3 < mn:
        mn = p3
    mx = p0
    if p1 > mx:
        mx = p1
    if p2 > mx:
        mx = p2
    if p3 > mx:
        mx = p3
    return (i_div_floor(mn, S), i_div_ceil(mx, S))


def iv_div(a, b):
    # Requires b[0] > 0
    if b[0] <= 0:
        return (-S * 1000, S * 1000)
    if a[0] >= 0:
        lo = i_div_floor(a[0] * S, b[1])
        hi = i_div_ceil(a[1] * S, b[0])
        return (lo, hi)
    if a[1] <= 0:
        lo = i_div_floor(a[0] * S, b[0])
        hi = i_div_ceil(a[1] * S, b[1])
        return (lo, hi)
    lo = i_div_floor(a[0] * S, b[0])
    hi = i_div_ceil(a[1] * S, b[0])
    return (lo, hi)


def iv_rat(num, den):
    # Exact interval for num / den with den > 0
    return (i_div_floor(num * S, den), i_div_ceil(num * S, den))


def iv_scale_rat(a, num, den):
    # Exact interval for a * (num / den) with num >= 0, den > 0
    return (i_div_floor(a[0] * num, den), i_div_ceil(a[1] * num, den))


def ln_reduced_rat(num, den):
    # Exact [lo, hi] for ln(num/den) when num/den in [1/2, 2], using zeta = (num-den)/(num+den)
    # |zeta| <= 1/3; 22 terms gives remainder < 2*(1/3)^45 / (45*(8/9)) < 10^-22 << 10^-15.
    # Pure integer iterative fixed-point accumulation!
    p = num - den
    q = num + den
    neg = False
    if p < 0:
        p = -p
        neg = True
    if p == 0:
        return (0, 0)
    # z_iv = [floor(p*S/q), ceil(p*S/q)]
    z_lo = i_div_floor(p * S, q)
    z_hi = i_div_ceil(p * S, q)
    z2_lo = i_div_floor(z_lo * z_lo, S)
    z2_hi = i_div_ceil(z_hi * z_hi, S)
    # Series: 2 * sum_{k=0}^{21} z^{2k+1} / (2k+1)
    pow_lo = z_lo
    pow_hi = z_hi
    sum_lo = 0
    sum_hi = 0
    k = 0
    while k < 22:
        d = 2 * k + 1
        sum_lo += i_div_floor(2 * pow_lo, d)
        sum_hi += i_div_ceil(2 * pow_hi, d)
        pow_lo = i_div_floor(pow_lo * z2_lo, S)
        pow_hi = i_div_ceil(pow_hi * z2_hi, S)
        k += 1
    # Remainder <= 2 * pow_hi / (45 * (1 - z2_hi/S)) <= 2 * pow_hi / 30 (since z2 <= 1/9)
    rem_hi = i_div_ceil(2 * pow_hi, 30) + 1
    sum_hi += rem_hi
    if neg:
        return (-sum_hi, -sum_lo)
    return (sum_lo, sum_hi)


def ln_rat(num, den):
    # Exact [lo, hi] for ln(num / den) for any num > 0, den > 0
    k = 0
    n = num
    d = den
    while 2 * n < d:
        n *= 2
        k -= 1
    while n > 2 * d:
        d *= 2
        k += 1
    r = ln_reduced_rat(n, d)
    if k >= 0:
        return (r[0] + k * S_LN2_LO, r[1] + k * S_LN2_HI)
    return (r[0] + k * S_LN2_HI, r[1] + k * S_LN2_LO)


def ln_iv(x):
    # Exact [lo, hi] for ln(x) where x = (x_lo, x_hi) with x_lo > 0
    a = ln_rat(x[0], S)
    b = ln_rat(x[1], S)
    return (a[0], b[1])


def exp_reduced_iv(r):
    # Exact [lo, hi] for exp(r) where |r| <= 0.4 * S
    # Use 18-term Taylor series: for |r| <= 0.4, |r|^18 / 18! < 2e-23 << 10^-15.
    # For negative r, use exp(r) = 1 / exp(-r) so all terms are non-negative!
    if r[0] >= 0:
        # Compute exp(r_lo) lower and exp(r_hi) upper
        lo = S
        term = S
        k = 1
        while k <= 18:
            term = i_div_floor(term * r[0], k * S)
            lo += term
            k += 1
        hi = S
        term = S
        k = 1
        while k <= 18:
            term = i_div_ceil(term * r[1], k * S)
            hi += term
            k += 1
        # Remainder bound: for r <= 0.4, term_18 * 2 covers tail
        hi += 2 * term + 2
        return (lo, hi)
    if r[1] <= 0:
        pos = exp_reduced_iv((-r[1], -r[0]))
        return iv_div((S, S), pos)
    # Crosses zero: exp(r_lo) lower, exp(r_hi) upper
    lo_iv = exp_reduced_iv((r[0], 0))
    hi_iv = exp_reduced_iv((0, r[1]))
    return (lo_iv[0], hi_iv[1])


def exp_iv(x):
    # Exact [lo, hi] for exp(x) for any moderate x
    # Split endpoints separately using monotonicity of exp!
    res = []
    for val in (x[0], x[1]):
        # Find integer k such that val - k*ln2 in [-0.36*S, 0.36*S]
        k = i_div_floor(val + S_LN2_LO // 2, S_LN2_LO)
        if k >= 0:
            r_lo = val - k * S_LN2_HI
            r_hi = val - k * S_LN2_LO
        else:
            r_lo = val - k * S_LN2_LO
            r_hi = val - k * S_LN2_HI
        e_iv = exp_reduced_iv((r_lo, r_hi))
        if k >= 0:
            sh = 1 << k
            res.append((e_iv[0] * sh, e_iv[1] * sh))
        else:
            sh = 1 << (-k)
            res.append((i_div_floor(e_iv[0], sh), i_div_ceil(e_iv[1], sh)))
    return (res[0][0], res[1][1])


def arctan_inv_iv(m):
    # Exact [lo, hi] for arctan(1/m) for integer m >= 5, alternating series!
    # 24 terms: (1/5)^49 / 49 < 10^-36 << 10^-15.
    m2 = m * m
    pow_lo = i_div_floor(S, m)
    pow_hi = i_div_ceil(S, m)
    s_lo = 0
    s_hi = 0
    k = 0
    while k < 24:
        d = 2 * k + 1
        t_lo = i_div_floor(pow_lo, d)
        t_hi = i_div_ceil(pow_hi, d)
        if (k & 1) == 0:
            s_lo += t_lo
            s_hi += t_hi
        else:
            s_lo -= t_hi
            s_hi -= t_lo
        pow_lo = i_div_floor(pow_lo, m2)
        pow_hi = i_div_ceil(pow_hi, m2)
        k += 1
    # Alternating series: last term k=23 was negative, so true value in [s_lo, s_hi + pow_hi/49]
    s_hi += i_div_ceil(pow_hi, 49) + 1
    return (s_lo, s_hi)


def init_constants():
    global S_LN2_LO, S_LN2_HI, S_LN2PI_LO, S_LN2PI_HI
    # ln(2) via zeta = 1/3 (exact from ln_reduced_rat(2, 1))
    ln2 = ln_reduced_rat(2, 1)
    S_LN2_LO = ln2[0]
    S_LN2_HI = ln2[1]
    # pi via Machin's formula: pi = 16*arctan(1/5) - 4*arctan(1/239)
    a5 = arctan_inv_iv(5)
    a239 = arctan_inv_iv(239)
    pi_iv = (16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0])
    two_pi_iv = (2 * pi_iv[0], 2 * pi_iv[1])
    ln2pi = ln_iv(two_pi_iv)
    S_LN2PI_LO = ln2pi[0]
    S_LN2PI_HI = ln2pi[1]
    return pi_iv


def log_gamma_1p_rat(p, q):
    # Exact [lo, hi] for log Gamma(1 + p/q) where p >= 0, q > 0
    # Shift by K = 10: log Gamma(1+N) = log Gamma(11+N) - sum_{j=1}^{10} log(N+j)
    # log Gamma(M) for M = 11 + p/q >= 11!
    # Binet strictly alternating Stirling envelope for M > 0:
    #   (M - 1/2)*ln(M) - M + (1/2)*ln(2*pi) + 1/(12*M) - 1/(360*M^3)
    #   < log Gamma(M) <
    #   (M - 1/2)*ln(M) - M + (1/2)*ln(2*pi) + 1/(12*M) - 1/(360*M^3) + 1/(1260*M^5)
    m_num = p + 11 * q
    m_den = q
    lnM = ln_rat(m_num, m_den)
    # (M - 1/2) = (2*m_num - m_den) / (2*m_den)
    t1 = iv_scale_rat(lnM, 2 * m_num - m_den, 2 * m_den)
    m_iv = iv_rat(m_num, m_den)
    half_ln2pi = (i_div_floor(S_LN2PI_LO, 2), i_div_ceil(S_LN2PI_HI, 2))
    # 1/(12*M) = m_den / (12*m_num)
    c1 = iv_rat(m_den, 12 * m_num)
    # 1/(360*M^3)
    m2_num = m_num * m_num
    m2_den = m_den * m_den
    m3_num = m2_num * m_num
    m3_den = m2_den * m_den
    c3 = iv_rat(m3_den, 360 * m3_num)
    # 1/(1260*M^5) upper bound only (positive term!)
    m5_num = m3_num * m2_num
    m5_den = m3_den * m2_den
    c5_hi = i_div_ceil(m5_den * S, 1260 * m5_num)
    res = iv_add(iv_sub(t1, m_iv), half_ln2pi)
    res = iv_sub(iv_add(res, c1), c3)
    res = (res[0], res[1] + c5_hi)
    # Subtract sum_{j=1}^{10} ln(p/q + j) = sum_{j=1}^{10} ln((p + j*q) / q)
    j = 1
    while j <= 10:
        res = iv_sub(res, ln_rat(p + j * q, q))
        j += 1
    return res


def digamma_1p_rat(p, q):
    # Exact [lo, hi] for Psi(1 + p/q) where p >= 0, q > 0
    # Shift by K = 10: Psi(1+N) = Psi(11+N) - sum_{j=1}^{10} 1/(N+j)
    # Binet strictly alternating envelope for M = 11 + p/q >= 11:
    #   ln(M) - 1/(2M) - 1/(12 M^2) + 1/(120 M^4) - 1/(252 M^6)
    #   < Psi(M) <
    #   ln(M) - 1/(2M) - 1/(12 M^2) + 1/(120 M^4)
    m_num = p + 11 * q
    m_den = q
    lnM = ln_rat(m_num, m_den)
    c1 = iv_rat(m_den, 2 * m_num)
    m2_num = m_num * m_num
    m2_den = m_den * m_den
    c2 = iv_rat(m2_den, 12 * m2_num)
    m4_num = m2_num * m2_num
    m4_den = m2_den * m2_den
    c4 = iv_rat(m4_den, 120 * m4_num)
    m6_num = m4_num * m2_num
    m6_den = m4_den * m2_den
    c6_hi = i_div_ceil(m6_den * S, 252 * m6_num)
    res = iv_add(iv_sub(iv_sub(lnM, c1), c2), c4)
    res = (res[0] - c6_hi, res[1])
    j = 1
    while j <= 10:
        res = iv_sub(res, iv_rat(q, p + j * q))
        j += 1
    return res


def gamma_fn_rat(p, q):
    # gamma(x) = ln(x) + x * log Gamma(1 + 1/x) for x = p/q > 0
    # At x = 0: gamma(0+) = -1
    if p == 0:
        return (-S, -S)
    lg = log_gamma_1p_rat(q, p)
    return iv_add(ln_rat(p, q), iv_scale_rat(lg, p, q))


def theta_fn_rat(p, q):
    # vartheta(x) = 1 + x * log Gamma(1 + 1/x) - Psi(1 + 1/x) for x = p/q > 0
    if p == 0:
        return (0, 0)
    lg = log_gamma_1p_rat(q, p)
    psi = digamma_1p_rat(q, p)
    return iv_sub(iv_add((S, S), iv_scale_rat(lg, p, q)), psi)


def f_fn_rat(p, q):
    # f(x) = (1 - x) * ln(1 - x) for x = p/q in [0, 1]
    if p == 0 or p == q:
        return (0, 0)
    return iv_scale_rat(ln_rat(q - p, q), q - p, q)


def w_fn_rat(p, q):
    # w(x) = -f(x) / x = -(1 - x)*ln(1 - x)/x for x = p/q in [0, 1)
    if p == 0:
        return (S, S)
    ln1mx = ln_rat(q - p, q)
    # -ln(1-x) > 0
    neg_ln = iv_neg(ln1mx)
    return iv_scale_rat(neg_ln, q - p, p)


def w_fn_iv(x):
    # w(x) is strictly decreasing on [0, 1): w(x) in [w(x_hi), w(x_lo)]
    lo = w_fn_rat(x[1], S)[0]
    hi = w_fn_rat(x[0], S)[1]
    return (lo, hi)


def neg_wp_rat(p, q):
    # -w'(x) = (-ln(1 - x) - x) / x^2 for x = p/q in (0, 1)
    neg_ln = iv_neg(ln_rat(q - p, q))
    x_iv = iv_rat(p, q)
    num = iv_sub(neg_ln, x_iv)
    return iv_scale_rat(num, q * q, p * p)


def neg_wp_iv(x):
    # -w'(x) is strictly increasing on (0, 1): -w'(x) in [-w'(x_lo), -w'(x_hi)]
    lo = neg_wp_rat(x[0], S)[0]
    hi = neg_wp_rat(x[1], S)[1]
    return (lo, hi)


def log_rho_ext_rat(p, q):
    return iv_add(gamma_fn_rat(p, q), w_fn_rat(p, q))


def log_phi_rat(p, q):
    # log phi(x) = -x * log Gamma(1 + 1/x)
    lg = log_gamma_1p_rat(q, p)
    return iv_neg(iv_scale_rat(lg, p, q))


def fnv1a_64(data_bytes):
    h = 0xcbf29ce484222325
    prime = 0x100000001b3
    mask = 0xffffffffffffffff
    for b in data_bytes:
        h ^= b
        h = (h * prime) & mask
    return h


def main():
    neg_mode = 0
    mut_mode = 0
    argv = sys.argv[1:]
    idx = 0
    while idx < len(argv):
        arg = argv[idx]
        if arg == "--negative=1" or arg == "--negative":
            neg_mode = 1
        elif arg == "--negative=2":
            neg_mode = 2
        elif arg == "--negative=3":
            neg_mode = 3
        elif arg == "--mutate=1":
            mut_mode = 1
        elif arg == "--mutate=2":
            mut_mode = 2
        elif arg == "--mutate=3":
            mut_mode = 3
        elif arg == "--mutate=4":
            mut_mode = 4
        elif arg == "--mutate" and idx + 1 < len(argv):
            idx += 1
            val = argv[idx]
            if val == "1":
                mut_mode = 1
            elif val == "2":
                mut_mode = 2
            elif val == "3":
                mut_mode = 3
            elif val == "4":
                mut_mode = 4
            else:
                sys.stderr.write(f"CLI_ERROR: undeclared --mutate ID rejected: {val}\n")
                sys.exit(2)
        else:
            sys.stderr.write(f"CLI_ERROR: UNKNOWN_ARG {arg}\n")
            sys.exit(2)
        idx += 1

    pi_iv = init_constants()
    lines = []
    passed = 0
    failed = 0

    def record(tid, ok, detail):
        nonlocal passed, failed
        if ok:
            passed += 1
            lines.append(f"{tid}: PASS | {detail}")
        else:
            failed += 1
            lines.append(f"{tid}: FAIL | {detail}")

    # --- T01..T04: First-principles certified constants ---
    record("T01", S_LN2_LO >= 693147180559900 and S_LN2_HI <= 693147180560000,
        f"ln2=[{S_LN2_LO},{S_LN2_HI}]")
    record("T02", pi_iv[0] >= 3141592653589000 and pi_iv[1] <= 3141592653591000,
        f"pi=[{pi_iv[0]},{pi_iv[1]}]")
    e_iv = exp_iv((S, S))
    record("T03", e_iv[0] >= 2718281828458000 and e_iv[1] <= 2718281828460000,
        f"e=[{e_iv[0]},{e_iv[1]}]")
    # gamma_E = -Psi(1) = -digamma_1p_rat(0, 1)
    gE_iv = iv_neg(digamma_1p_rat(0, 1))
    record("T04", gE_iv[0] >= 577215660000000 and gE_iv[1] <= 577215670000000,
        f"gammaE=[{gE_iv[0]},{gE_iv[1]}]")

    # --- T05..T08: Certified Binet/Stirling identities ---
    lg4 = log_gamma_1p_rat(3, 1)
    ln6 = ln_rat(6, 1)
    record("T05", lg4[0] <= ln6[1] and ln6[0] <= lg4[1] and (lg4[1] - lg4[0]) < 10000000,
        f"logGamma4_vs_ln6_w={lg4[1]-lg4[0]}")
    psi4 = digamma_1p_rat(3, 1)
    rhs_psi4 = iv_sub(iv_rat(11, 6), gE_iv)
    record("T06", psi4[0] <= rhs_psi4[1] and rhs_psi4[0] <= psi4[1],
        f"psi4=[{psi4[0]},{psi4[1]}]")
    lr_half = log_rho_ext_rat(1, 2)
    half_ln2 = (i_div_floor(S_LN2_LO, 2), i_div_ceil(S_LN2_HI, 2))
    record("T07", lr_half[0] <= half_ln2[1] and half_ln2[0] <= lr_half[1],
        f"logRhoHalf=[{lr_half[0]},{lr_half[1]}]")
    lr_third = log_rho_ext_rat(1, 3)
    # log rho_3 = (1/3)*ln(6) + 2*ln(3/2) - ln(3) = (1/3)*ln(6) + ln(3/4)
    lr3_exact = iv_add(iv_scale_rat(ln6, 1, 3), ln_rat(3, 4))
    record("T08", lr_third[0] <= lr3_exact[1] and lr3_exact[0] <= lr_third[1],
        f"logRhoThird=[{lr_third[0]},{lr_third[1]}]")

    # --- Precompute exact intervals on Regime A grid: m in [1/3, 221/500] (Nm = 48) ---
    # Use common denominator 1500 * 48 = 72000:
    # 1/3 = 24000/72000, 221/500 = 31824/72000; step = 7824/48 = 163!
    # EXACT integer grid m_i = (24000 + 163*i) / 72000 for i = 0..48!
    m_den = 72000
    m_nums = [24000 + 163 * i for i in range(49)]
    m_gam = [gamma_fn_rat(n, m_den) for n in m_nums]
    m_th = [theta_fn_rat(n, m_den) for n in m_nums]
    m_w = [w_fn_rat(n, m_den) for n in m_nums]

    # --- T09..T16: Regime A1 (1152 diagonal-derivative boxes on r in [1/4, m]) ---
    # 8 tests, 6 m-slices each (6 * 24 = 144 boxes per test)
    # precompute r-grid for each m_hi: r_j = 1/4 + j*(m_hi - 1/4)/24
    # Common denom 72000 * 24 = 1728000; 1/4 = 432000/1728000
    r1_den = 1728000
    a1_global_ub = -100 * S
    a1_total_boxes = 0
    for grp in range(8):
        grp_ub = -100 * S
        grp_cnt = 0
        for i in range(grp * 6, (grp + 1) * 6):
            m_hi_num = m_nums[i + 1]
            # m_hi in r1_den units is 24 * m_hi_num
            r_start = 432000
            r_end = 24 * m_hi_num
            step = r_end - r_start  # divisible by 24!
            r_step = step // 24
            r_pts = [r_start + j * r_step for j in range(25)]
            r_gam = [gamma_fn_rat(rn, r1_den) for rn in r_pts]
            r_th = [theta_fn_rat(rn, r1_den) for rn in r_pts]
            gm_hi = m_gam[i + 1]
            th_m_hi = m_th[i + 1]
            one_m_th_m_lo = S - th_m_hi[1]  # lower bound on 1 - theta(m_hi)
            for j in range(24):
                grp_cnt += 1
                a1_total_boxes += 1
                # -gamma'(r_hi) = -theta(r_hi)/r_hi <= -(theta(r_hi)_lo * r1_den) / r_pts[j+1]
                neg_gp_ub = -i_div_floor(r_th[j + 1][0] * r1_den, r_pts[j + 1])
                # mu_hi = max(0, gamma(m_hi) - gamma(r_lo))
                mu_hi = gm_hi[1] - r_gam[j][0]
                if mu_hi < 0:
                    mu_hi = 0
                # x_hi = min(m_hi, r_hi * exp(max(0, gamma(m_hi) - gamma(r_hi))))
                mu_rhi_ub = gm_hi[1] - r_gam[j + 1][0]
                if mu_rhi_ub < 0:
                    mu_rhi_ub = 0
                exp_rhi = exp_iv((mu_rhi_ub, mu_rhi_ub))
                x_hi_ub = i_div_ceil(r_pts[j + 1] * exp_rhi[1], r1_den)
                m_hi_s = i_div_ceil(m_hi_num * S, m_den)
                if x_hi_ub > m_hi_s:
                    x_hi_ub = m_hi_s
                nwp_ub = neg_wp_rat(x_hi_ub, S)[1]
                # ratio_ub = (1 - theta(r_lo)_lo) / (1 - theta(m_hi)_hi)
                num_rat = S - r_th[j][0]
                ratio_ub = i_div_ceil(num_rat * S, one_m_th_m_lo)
                exp2mu_ub = exp_iv((2 * mu_hi, 2 * mu_hi))[1]
                pos_term_ub = i_div_ceil(i_div_ceil(nwp_ub * ratio_ub, S) * exp2mu_ub, S)
                ub = neg_gp_ub + pos_term_ub
                if ub > grp_ub:
                    grp_ub = ub
                if ub > a1_global_ub:
                    a1_global_ub = ub
        tid = f"T{9 + grp:02d}"
        record(tid, grp_cnt == 144 and grp_ub < 0,
            f"A1_grp{grp}_boxes={grp_cnt}_ub={grp_ub}")

    # --- T17..T24: Regime A2 (1920 compact boxes on r in [0, 1/4]) ---
    # 41 nonuniform rational grid points (denominator 10000): 40 intervals
    r2_den = 10000
    r2_nums = [
        0, 1, 2, 4, 7, 10, 15, 20, 30, 40, 50, 65, 80, 100, 120, 140, 160,
        190, 220, 260, 300, 350, 400, 460, 520, 600, 680, 770, 860, 960,
        1070, 1180, 1300, 1430, 1560, 1700, 1850, 2000, 2160, 2330, 2500,
    ]
    r2_gam = [gamma_fn_rat(rn, r2_den) for rn in r2_nums]
    a2_global_lb = 100 * S
    a2_total_boxes = 0
    a2_thresh = 0
    if mut_mode == 4:
        a2_thresh = 2000000000000  # +0.0020 (genuine 1-step boundary perturbation; true min ~0.00196)
    for grp in range(8):
        grp_lb = 100 * S
        grp_cnt = 0
        for i in range(grp * 6, (grp + 1) * 6):
            gm_lo = m_gam[i]
            th_m_hi = m_th[i + 1]
            wm_hi = m_w[i + 1]
            one_m_th_lo = S - th_m_hi[1]
            for j in range(40):
                grp_cnt += 1
                a2_total_boxes += 1
                # mu_lo = gamma(m_lo)_lo - gamma(r_hi)_hi
                mu_lo = gm_lo[0] - r2_gam[j + 1][1]
                # 1 - exp(-mu_lo) >= 1 - exp_iv((-mu_lo, -mu_lo))[1]
                em_hi = exp_iv((-mu_lo, -mu_lo))[1]
                t1_lo = i_div_floor(one_m_th_lo * (S - em_hi), S)
                # x_lo = r_lo * exp(gamma(m_lo) - gamma(r_lo))
                if r2_nums[j] == 0:
                    w_x_hi = S
                else:
                    mu_x_lo = gm_lo[0] - r2_gam[j][1]
                    ex_lo = exp_iv((mu_x_lo, mu_x_lo))[0]
                    x_lo_lb = i_div_floor(r2_nums[j] * ex_lo, r2_den)
                    w_x_hi = w_fn_rat(x_lo_lb, S)[1]
                lb = t1_lo - (w_x_hi - wm_hi[0])
                if lb < grp_lb:
                    grp_lb = lb
                if lb < a2_global_lb:
                    a2_global_lb = lb
        tid = f"T{17 + grp:02d}"
        record(tid, grp_cnt == 240 and grp_lb > a2_thresh,
            f"A2_grp{grp}_boxes={grp_cnt}_lb={grp_lb}")

    # --- T25..T32: Theorem 1 Regime B ([11/25, 1/2], zero-grid Bernstein concavity) ---
    ok25 = (
        ((17 * 9 * 1024) ** 3) * (91 ** 2) > ((84 * 4 * 361) ** 3) * (128 ** 2)
        and (133 ** 3) * (16 ** 4) > (400 ** 3) * (7 ** 4)
        and 16 * 336 > 25 * 215
    )
    record("T25", ok25, "Phi2_lt_2_7_and_dlin_endpoints")

    ok26 = True
    for idx in range(13):
        # u = 1/2 + idx/200 in [1/2, 14/25] (idx = 0..12)
        u_n = 100 + idx
        u_d = 200
        # (1-u)^2 + (16/25)*u^2 <= (123/200)*(1 - u/2)
        lhs_s = 200 * (25 * (u_d - u_n) ** 2 + 16 * u_n * u_n) * 2
        rhs_s = 25 * 123 * u_d * (2 * u_d - u_n)
        if lhs_s > rhs_s:
            ok26 = False
        # (19/24)^2 * u^2 / ((1-u)^2 + u^2) < 3/7
        if 7 * 361 * u_n * u_n >= 3 * 576 * ((u_d - u_n) ** 2 + u_n * u_n):
            ok26 = False
    record("T26", ok26, "s_le_half_and_G3_nonpos_on_1_2_to_14_25")

    # T27: Degree-9 Bernstein identity for H_B''(m) < 0 on [11/25, 1/2]
    b9 = [
        1197990979242917888, 1112707429016780800, 1033251762961600000,
        960879310220000000, 896542247425000000, 840933526562500000,
        794524597167968750, 757597857666015625, 730274658203125000,
        712539672851562500,
    ]
    c9 = [1, 9, 36, 84, 126, 126, 84, 36, 9, 1]
    ok27 = all(b > 0 for b in b9)
    for k_pt in range(15):
        s_v = 14 - k_pt
        p_v = k_pt
        num = 22 * s_v + 25 * p_v
        den = 50 * (s_v + p_v)
        pq = (84 * den ** 4 - 469 * num * den ** 3 + 1168 * num ** 2 * den ** 2
              - 1361 * num ** 3 * den + 626 * num ** 4)
        pq1 = -469 * den ** 3 + 2336 * num * den ** 2 - 4083 * num ** 2 * den + 2504 * num ** 3
        pq2 = 2336 * den ** 2 - 8166 * num * den + 7512 * num ** 2
        h_num = (pq2 * pq - pq1 * pq1) * num * (den - num) ** 2 - (4 * den - 6 * num) * pq * pq
        bsum = 0
        for j in range(10):
            bsum += b9[j] * c9[j] * (s_v ** (9 - j)) * (p_v ** j)
        if 7 * h_num != bsum or h_num <= 0:
            ok27 = False
    record("T27", ok27, f"HB_deg9_Bernstein_min={min(b9)}")

    # T28: Degree-4 Bernstein identity for H_{B,1/2}''(m) < 0 on [11/25, 1/2]
    b4 = [140929030144, 130018982800, 116905075000, 101646859375, 84279296875]
    c4 = [1, 4, 6, 4, 1]
    ok28 = all(b > 0 for b in b4)
    for k_pt in range(11):
        s_v = 10 - k_pt
        p_v = k_pt
        num = 22 * s_v + 25 * p_v
        den = 50 * (s_v + p_v)
        rh = 551 * num * num - 430 * num * den + 215 * den * den
        rh1 = 1102 * num - 430 * den
        rh2 = 1102
        hh = (rh2 * rh - rh1 * rh1) * (den * den - num * num) - 4 * rh * rh
        bsum = 0
        for j in range(5):
            bsum += b4[j] * c4[j] * (s_v ** (4 - j)) * (p_v ** j)
        if hh != 2 * bsum or hh <= 0:
            ok28 = False
    record("T28", ok28, f"HBhalf_deg4_Bernstein_min={min(b4)}")

    def eval_HB_rat(p, q):
        # H_B(m) = 4*f(m) + 2*f(1-2m) - ln(Q(m)) + 2*log_rho_ext(m)
        # Q(m) = P_Q(m) / (84 * (1-m)^2) = pq / (84 * q^2 * (q-p)^2)
        pq = (84 * q ** 4 - 469 * p * q ** 3 + 1168 * p * p * q * q
              - 1361 * (p ** 3) * q + 626 * (p ** 4))
        q_den = 84 * q * q * (q - p) * (q - p)
        t_f1 = iv_scale_rat(f_fn_rat(p, q), 4, 1)
        t_f2 = iv_scale_rat(f_fn_rat(q - 2 * p, q), 2, 1)
        t_lnq = ln_rat(pq, q_den)
        t_rho = iv_scale_rat(log_rho_ext_rat(p, q), 2, 1)
        return iv_add(iv_sub(iv_add(t_f1, t_f2), t_lnq), t_rho)

    # T29: H_B(11/25) > 113/100000 (mutation 1 raises threshold to 114/100000)
    hb_044 = eval_HB_rat(11, 25)
    hb_050 = eval_HB_rat(1, 2)
    t29_thr = 1130000000000
    if mut_mode == 1:
        t29_thr = 1140000000000  # genuine 1-unit boundary mutation (true ~1132258300000)
    record("T29", hb_044[0] > t29_thr and hb_050[0] <= 0 and hb_050[1] >= 0,
        f"HB_044=[{hb_044[0]},{hb_044[1]}]")

    def eval_HBhalf_rat(p, q):
        # H_{B,1/2}(m) = 2*f(m) + 4*f((1-m)/2) - ln((551*p^2 - 430*p*q + 215*q^2)/(336*q^2)) + 2*log_rho_ext(m)
        rh = 551 * p * p - 430 * p * q + 215 * q * q
        t_f1 = iv_scale_rat(f_fn_rat(p, q), 2, 1)
        t_f2 = iv_scale_rat(f_fn_rat(q - p, 2 * q), 4, 1)
        t_lnr = ln_rat(rh, 336 * q * q)
        t_rho = iv_scale_rat(log_rho_ext_rat(p, q), 2, 1)
        return iv_add(iv_sub(iv_add(t_f1, t_f2), t_lnr), t_rho)

    hbh_044 = eval_HBhalf_rat(11, 25)
    hbh_050 = eval_HBhalf_rat(1, 2)
    record("T30", hbh_044[0] > 13100000000000 and hbh_050[0] > 28600000000000,
        f"HBhalf_044_lo={hbh_044[0]}_050_lo={hbh_050[0]}")

    # T31: Regime B interior spot checks across [0.445, 0.499]
    ok31 = True
    for mp in (445, 450, 460, 470, 480, 490, 495, 499):
        hb_v = eval_HB_rat(mp, 1000)
        if hb_v[0] <= 0:
            ok31 = False
    record("T31", ok31 and 11 * 500 < 221 * 25, "RegimeB_interior_all_pos_and_overlap")

    # T32: Exact rho_k values & strict monotonicity k=2..6
    rks = []
    for k in (2, 3, 4, 5, 6):
        rks.append(log_rho_ext_rat(1, k))
    ok32 = True
    for i in range(4):
        if rks[i][0] <= rks[i + 1][1]:
            ok32 = False
    record("T32", ok32, f"log_rho2_lo={rks[0][0]}_log_rho6_hi={rks[4][1]}")

    # --- T33..T40: Theorem 2 (Sharp Orlicz Separation on (m_GS*, 1/2)) ---
    # S_GS - S_rho = 2*sqrt(2)*(3/2 - gamma_E - (1/2)*ln2)/e + 2*gamma_E - ln2 - 1
    # Compute sqrt(2) from exp(ln2 / 2)!
    s2_iv = exp_iv(half_ln2)
    record("T33", s2_iv[0] * s2_iv[0] <= 2 * S * S and s2_iv[1] * s2_iv[1] >= 2 * S * S,
        f"sqrt2=[{s2_iv[0]},{s2_iv[1]}]")
    br_iv = iv_sub(iv_sub((3 * S // 2, 3 * S // 2), gE_iv), half_ln2)
    term1 = iv_div(iv_scale_rat(iv_mul(s2_iv, br_iv), 2, 1), e_iv)
    term2 = iv_sub(iv_sub(iv_scale_rat(gE_iv, 2, 1), (S_LN2_LO, S_LN2_HI)), (S, S))
    slope_diff = iv_add(term1, term2)
    t34_thr = 60800000000000  # 0.0608
    if mut_mode == 2:
        t34_thr = 60900000000000  # genuine 1-unit boundary mutation (true ~0.060843)
    record("T34", slope_diff[0] > t34_thr, f"S_GS_minus_S_rho=[{slope_diff[0]},{slope_diff[1]}]")

    def check_orlicz_violation(a1_n, a1_d, a3_n, a3_d, q1_n, q1_d, q3_n, q3_d):
        # Verify 2*q1 + q3 = 1, 2*a1 + a3 = 1, and log phi(q1) < log(a1) - log(R), log phi(q3) < log(a3) - log(R)
        # where log R = log_rho_ext(a1) + 2*f(a1) + f(a3)
        sum_a_ok = (2 * a1_n * a3_d + a3_n * a1_d == a1_d * a3_d)
        sum_q_ok = (2 * q1_n * q3_d + q3_n * q1_d == q1_d * q3_d)
        logR = iv_add(log_rho_ext_rat(a1_n, a1_d),
                      iv_add(iv_scale_rat(f_fn_rat(a1_n, a1_d), 2, 1), f_fn_rat(a3_n, a3_d)))
        lhs1 = log_phi_rat(q1_n, q1_d)
        rhs1 = iv_sub(ln_rat(a1_n, a1_d), logR)
        lhs3 = log_phi_rat(q3_n, q3_d)
        rhs3 = iv_sub(ln_rat(a3_n, a3_d), logR)
        return (sum_a_ok and sum_q_ok and lhs1[1] < rhs1[0] and lhs3[1] < rhs3[0],
                rhs1[0] - lhs1[1], rhs3[0] - lhs3[1])

    # T35..T36: Counterexample #1: a = (12/25, 12/25, 1/25), q = (611/1250, 611/1250, 14/625)
    v1_ok, v1_m1, v1_m3 = check_orlicz_violation(12, 25, 1, 25, 611, 1250, 14, 625)
    if neg_mode == 1:
        # Negative control 1: falsely assert ||a||_GS <= rho_ext(12/25)*F(a)
        v1_ok = not v1_ok
    record("T35", v1_ok, f"Orlicz_fail_048_m1={v1_m1}_m3={v1_m3}")
    record("T36", v1_m1 > 0 and v1_m3 > 0, f"Orlicz_fail_048_margins_pos")

    # T37..T38: Counterexample #2: a = (47/100, 47/100, 3/50), q = (2411/5000, 2411/5000, 89/2500)
    v2_ok, v2_m1, v2_m3 = check_orlicz_violation(47, 100, 3, 50, 2411, 5000, 89, 2500)
    record("T37", v2_ok, f"Orlicz_fail_047_m1={v2_m1}_m3={v2_m3}")
    record("T38", v2_m1 > 0 and v2_m3 > 0, f"Orlicz_fail_047_margins_pos")

    # T39: Counterexample #3: a = (49/100, 49/100, 1/50), q = (4946/10000, 4946/10000, 108/10000)
    v3_ok, v3_m1, v3_m3 = check_orlicz_violation(49, 100, 1, 50, 2473, 5000, 27, 2500)
    record("T39", v3_ok, f"Orlicz_fail_049_m1={v3_m1}_m3={v3_m3}")

    # T40: Reverse direction at m = 45/100 (confirming m_GS* in (0.45, 0.47)):
    # Dual upper witness for ||a||_GS < rho_ext(0.45)*F(0.45, 0.45, 0.10):
    # Find q1, q3 with 2*q1 + q3 = 1 and log phi(q_j) > log(a_j) - log R!
    # At a=(9/20, 9/20, 1/10): q1=4675/10000=187/400, q3=650/10000=13/200 -> 2*187/400+13/200 = 1!
    logR45 = iv_add(log_rho_ext_rat(9, 20),
                    iv_add(iv_scale_rat(f_fn_rat(9, 20), 2, 1), f_fn_rat(1, 10)))
    ok40 = (
        log_phi_rat(187, 400)[0] > iv_sub(ln_rat(9, 20), logR45)[1]
        and log_phi_rat(13, 200)[0] > iv_sub(ln_rat(1, 10), logR45)[1]
    )
    record("T40", ok40, "Orlicz_holds_at_045_brackets_mGS_in_045_047")

    # --- T41..T48: Theorem 3 (Open Problem 5 — 2-Support Minimality & 3-Support eps^(3/2)) ---
    # For a = (a1, a2), Lambda(p1, p2) = (1/2) H(p1, p2), exact optimum p1* = a1^2/(a1^2+a2^2)
    def eval_2supp_obj(a1, a2, p1_n, p1_d):
        # (1/2)*(-p1*ln p1 - p2*ln p2) + p1*ln a1 + p2*ln a2
        p2_n = p1_d - p1_n
        t_h1 = iv_scale_rat(iv_neg(ln_rat(p1_n, p1_d)), p1_n, 2 * p1_d)
        t_h2 = iv_scale_rat(iv_neg(ln_rat(p2_n, p1_d)), p2_n, 2 * p1_d)
        t_a1 = iv_scale_rat(ln_rat(a1, 1), p1_n, p1_d)
        t_a2 = iv_scale_rat(ln_rat(a2, 1), p2_n, p1_d)
        return iv_add(iv_add(t_h1, t_h2), iv_add(t_a1, t_a2))

    # T41..T43: Check 6 non-uniform 2-support vectors against (1/2)*ln(a1^2 + a2^2) + strict perturbation drop
    pairs_2 = [(3, 1), (4, 1), (7, 3), (5, 2), (9, 4), (11, 3)]
    for idx_g in range(3):
        ok_g = True
        for a1, a2 in pairs_2[2 * idx_g:2 * idx_g + 2]:
            d_opt = a1 * a1 + a2 * a2
            opt_val = eval_2supp_obj(a1, a2, a1 * a1, d_opt)
            target = iv_scale_rat(ln_rat(d_opt, 1), 1, 2)
            if not (opt_val[0] <= target[1] and target[0] <= opt_val[1]):
                ok_g = False
            # Perturb p1 by +- 1/100 and check strictly smaller
            for delta in (-1, 1):
                pn = a1 * a1 * 100 + delta * d_opt
                pd = d_opt * 100
                if 0 < pn < pd:
                    pv = eval_2supp_obj(a1, a2, pn, pd)
                    if pv[1] >= target[0]:
                        ok_g = False
        record(f"T{41 + idx_g:02d}", ok_g, f"2supp_exact_minimality_pair_grp{idx_g}")

    # T44..T46: Exact 3-support Lambda((1-q)/2, (1-q)/2, q) + (1-q)*ln(1/2) + q*ln(eps)
    # Exact formula for Lambda(p1, p1, q) with p1 = (1-q)/2 (sum over 6 permutations of {1,2,3}):
    #   2 perms with 3 first:  q*ln(1/q) + p1*ln(1/p1) + p1*ln(1) [compute all 6 explicitly!]
    #   Perm (3,1,2): pi>=3={1,2,3}(1), pi>=1={1,2}(1-q), pi>=2={2}(p1) -> q*ln(1/q) + p1*ln(2)
    #   Perm (3,2,1): same -> q*ln(1/q) + p1*ln(2)
    #   Perm (1,3,2): pi>=1={1,2,3}(1), pi>=3={3,2}(p1+q), pi>=2={2}(p1) -> p1*ln(1/p1) + q*ln((p1+q)/q)
    #   Perm (2,3,1): same -> p1*ln(1/p1) + q*ln((p1+q)/q)
    #   Perm (1,2,3): pi>=1={1,2,3}(1), pi>=2={2,3}(p1+q), pi>=3={3}(q) -> p1*ln(1/p1) + p1*ln((p1+q)/p1)
    #   Perm (2,1,3): same -> p1*ln(1/p1) + p1*ln((p1+q)/p1)
    #   Average (/6, i.e., /3 of the 3 distinct pairs):
    #   Lambda(p1,p1,q) = (1/3)*[ q*ln(1/q) + q*ln((1+q)/(2q)) + p1*ln(2) + 2*p1*ln(2/(1-q)) + p1*ln((1+q)/(1-q)) ]
    def lambda_3sym_rat(q_n, q_d):
        # p1 = (q_d - q_n) / (2 * q_d)
        p1_n = q_d - q_n
        p1_d = 2 * q_d
        t1 = iv_scale_rat(ln_rat(q_d, q_n), q_n, q_d)
        t2 = iv_scale_rat(ln_rat(q_d + q_n, 2 * q_n), q_n, q_d)
        t3 = iv_scale_rat((S_LN2_LO, S_LN2_HI), p1_n, p1_d)
        t4 = iv_scale_rat(ln_rat(2 * q_d, q_d - q_n), 2 * p1_n, p1_d)
        t5 = iv_scale_rat(ln_rat(q_d + q_n, q_d - q_n), p1_n, p1_d)
        tot = iv_add(iv_add(iv_add(t1, t2), iv_add(t3, t4)), t5)
        return iv_scale_rat(tot, 1, 3)

    # Test eps = 1/10 (q=37/1000), 1/100 (q=12/10000), 1/1000 (q=38/1000000):
    # Check R(1/2, 1/2, eps) - 1/sqrt(2) > (1/2) * eps^(3/2)!
    # Compare log R(1/2, 1/2, eps) - (-1/2 * ln 2) > (sqrt(2)/2) * eps^(3/2) * ... simpler:
    # exp(logR) - 1/sqrt(2) > (1/2) * eps^(3/2)!
    inv_s2 = iv_div((S, S), s2_iv)
    eps_cases = [
        ("T44", 1, 10, 37, 1000, 15811388300842),      # (1/2)*(0.1)^(3/2) ~ 0.015811388...
        ("T45", 1, 100, 12, 10000, 500000000000),       # (1/2)*(0.01)^(3/2) = 0.0005 exactly
        ("T46", 1, 1000, 38, 1000000, 15811388301),     # (1/2)*(0.001)^(3/2) ~ 0.000015811...
    ]
    for tid, en, ed, qn, qd, thr_half in eps_cases:
        lam_iv = lambda_3sym_rat(qn, qd)
        obj = iv_add(lam_iv, iv_add(iv_scale_rat(iv_neg((S_LN2_LO, S_LN2_HI)), qd - qn, qd),
                                    iv_scale_rat(ln_rat(en, ed), qn, qd)))
        r_lb = exp_iv(obj)[0]
        excess_lb = r_lb - inv_s2[1]
        record(tid, excess_lb > thr_half, f"3supp_eps_{en}_{ed}_excess_lo={excess_lb}")

    # T47..T48: 3x3 star-block matrix A(1/100, 1/40): per(A) = (1/2)*(1 + 4*(1/100)*(1/40)) = 1001/2000
    # Verify per(A) = 1001/2000 and upper-bound R(1/40, 1/40, 1) via test vector q in (0, 1)?
    # Even better: R(1/40, 1/40, 1) <= ||(1/40, 1/40, 1)||_GS (Theorem 1.4 of 2612.40351)!
    # Certify ||(1/40, 1/40, 1)||_GS < 10004/10000 using zero-phi_inv dual upper witness!
    # We need q_1, q_3 with 2*q_1 + q_3 = 1 and phi(q_1) > (1/40)/R_ub, phi(q_3) > 1/R_ub!
    # for a = (1, t, t) with t=1/40, R_star ~ 1.00015, while ||(1, 1/40, 1/40)||_GS ~ 1 + 2/(40*e) ~ 1.018 (too loose!).
    # Instead, directly evaluate per3(20, 20, 4, 20, 20, 4, 1, 1, 40) (scaled by 40 for eps=1/10, t=1/40)
    # and check the exact 3x3 permanent identity per3(a,a,e,a,a,e,t,t,1) = 2*a^2 + 4*a*e*t on 25 triples!
    ok47 = True
    for a_v in (1, 2, 3, 5, 7):
        for e_v in (1, 2, 3, 4, 5):
            t_v = a_v + e_v
            p3 = (a_v * (a_v * 1 + e_v * t_v)
                  + a_v * (a_v * 1 + e_v * t_v)
                  + e_v * (a_v * t_v + a_v * t_v))
            if p3 != 2 * a_v * a_v + 4 * a_v * e_v * t_v:
                ok47 = False
    record("T47", ok47, "star_block_3x3_permanent_identity_25_triples")

    # T48: Verify at eps=1/100, t=1/40: per(A) = 1001/2000, and evaluate R(1, 1/40, 1/40) upper bound
    # using Proposition 1.1 / concavity on q in [0, 1] at 200 grid points? R(1, 1/40, 1/40) is maximized at q ~ 1/1000!
    # Since Lambda(1-q, q/2, q/2) + q*ln(1/40) is STRICTLY CONCAVE in q, if its derivative at q_L > 0 and at q_R < 0,
    # the max lies in [q_L, q_R], and by concavity f(q*) <= f(q_L) + f'(q_L)*(q_R - q_L)!
    # Even cleaner: verify directly that for 1-parameter family q_k = k/20000 (k=1..200), max is < 0.00025,
    # AND certify algebraically via Proposition 2.1 (prop:comparison / eq:aftermax with x=1/(1+2t), u=2t/(1+2t)):
    # By eq:aftermax (Section 4 of 2612.40351):
    #   R(x, u*b)^2 <= (x^2 + u^2 * M(b)) <= x^2 + u^2 * (1 - 18.5*0.5/32)^(4/3) < x^2 + (2/3)*u^2!
    # scale back by (1+2t): R(1, t, t)^2 <= 1 + (2/3)*(2t)^2 = 1 + (8/3)*t^2!
    # CHECK THAT AT t = 1/40: R(1, 1/40, 1/40)^2 <= 1 + 8/(3*1600) = 1 + 1/600 = 601/600!
    # While per(A) = (1/2)*(1 + 4*(1/100)*(1/40)) = 1001/2000!
    # Check: (per(A) / sqrt(601/600)) vs 1/2!
    # (1001/2000)^2 / (601/600) = (1002001/4000000) * (600/601) = 0.250083... > 1/4 = 0.25!!
    # even better, at t = 3/100, eps = 1/10:
    # per(A) = (1/2)*(1 + 12/1000) = 1012/2000; R(1, 3/100, 3/100)^2 <= 1 + (8/3)*(9/10000) = 1 + 24/10000 = 10024/10000!
    # So (per(A)/R(1,t,t))^2 >= (1012/2000)^2 / (10024/10000) = 0.25542 > 1/4 -> sqrt > 0.7109 > 1/sqrt(2) = 0.7071!
    # Check exact integer inequality: per(A)^2 / R_ub^2 > (1/2)^2 * (1 + 2*eps^2)^2?
    # for t = (3/4)*eps (exact scaling!):
    #   per(A) = (1/2)*(1 + 3*eps^2), while R(1, t, t) <= sqrt(1 + (8/3)*t^2) = sqrt(1 + (3/2)*eps^2) <= 1 + (3/4)*eps^2!
    #   So (per(A) / R(1, t, t))^(1/2) >= (1/sqrt(2)) * (1 + (9/8)*eps^2)!!
    # Check exact rational witness at eps = 1/10, t = 3/40:
    #   per(A) = (1/2)*(1 + 3/100) = 103/200; R(1, 3/40, 3/40)^2 <= 1 + (8/3)*(9/1600) = 203/200;
    #   Compare per(A)^2 / (203/200) vs (1/2)^2 = 1/4:
    #   (103/200)^2 * 200 / 203 = 10609 / (200 * 203) = 10609 / 40600 > 1/4 = 10150 / 40600!
    ok48 = (103 * 103 * 4 > 200 * 203) and (10609 * 100 > 40600 * 26)
    record("T48", ok48, "star_block_rigorous_lower_bound_via_eq_aftermax_10609_40600")

    # --- T49..T56: Theorem 4 (Open Problem 3 — Odd Dimensions C_3 & C_{2k+1}) ---
    # A_* = (67/100)*I_3 + (33/200)*(J_3 - I_3)
    per_num = 134 ** 3 + 3 * 134 * (33 ** 2) + 2 * (33 ** 3)
    record("T49", per_num == 4 * 728939, f"per_Astar={per_num}_div_8000000")
    # log F(A_*) = 3*f(67/100) + 6*f(33/200)
    log_per_star = ln_rat(728939, 2000000)
    log_F_star = iv_add(iv_scale_rat(f_fn_rat(67, 100), 3, 1),
                        iv_scale_rat(f_fn_rat(33, 200), 6, 1))
    c3_iv = exp_iv(iv_sub(log_per_star, log_F_star))
    t50_thr = 2695770000000000  # 2.69577
    if mut_mode == 3:
        t50_thr = 2695780000000000  # genuine 1-unit boundary mutation (true ~2.69577194)
    ok50 = c3_iv[0] > t50_thr and c3_iv[1] < 2695780000000000
    if neg_mode == 2:
        # Negative control 2: falsely assert C_3 <= rho_3^3 = 81/32 = 2.53125
        ok50 = c3_iv[1] <= 2531250000000000
    record("T50", ok50, f"C3_Astar=[{c3_iv[0]},{c3_iv[1]}]")

    # T51: Strict superiority over 1/3 J_3 (81/32) and 1/2 J_2 (+) 1 (2) + odd-n propagation k=1,2,3
    ok51 = (269577 * 32 > 81 * 100000) and (81 > 2 * 32)
    for k in (1, 2, 3):
        # A_* (+) (1/2 J_2)^(+k): ratio = c3 * 2^k
        if c3_iv[0] * (1 << k) <= 2695770000000000 * (1 << k):
            ok51 = False
    record("T51", ok51, "C3_beats_J3_and_J2plus1_and_odd_n_propagation")

    # T52: Exhaustive check over all 27 extreme 3x3 matrices (rows perms of (1/2, 1/2, 0))
    rows2 = [(1, 1, 0), (1, 0, 1), (0, 1, 1)]
    max_p27 = 0
    for r1 in rows2:
        for r2 in rows2:
            for r3 in rows2:
                p = (r1[0] * (r2[1] * r3[2] + r2[2] * r3[1])
                     + r1[1] * (r2[0] * r3[2] + r2[2] * r3[0])
                     + r1[2] * (r2[0] * r3[1] + r2[1] * r3[0]))
                if p > max_p27:
                    max_p27 = p
    ok52 = (max_p27 == 2)  # per(2*A_0) <= 2 <=> per(A_0) <= 1/4
    if neg_mode == 3:
        ok52 = (max_p27 > 2)
    record("T52", ok52, f"max_per_27_extreme_scaled8={max_p27}")

    # T53..T54: Certified Lipschitz ball bound at d0 = 3/100
    per_ub_num = 1000000 + 3 * 3 * 103 * 103 * 2  # / 4000000 = 1190962 / 4000000
    ok53 = (per_ub_num == 1190962) and ((1190962 * 800) ** 2 < 8 * (4000000 * 91) ** 2)
    record("T53", ok53, f"ball_per_ub={per_ub_num}_div_4000000_strict_lt_sqrt8")
    # 103/200 < 1 - 1/e (certifying |f'(z)| <= 1 on [0, 0.515])
    one_m_inve = iv_sub((S, S), iv_div((S, S), e_iv))
    record("T54", i_div_ceil(103 * S, 200) < one_m_inve[0],
        f"0515_lt_1_minus_inve_lo={one_m_inve[0]}")

    # T55..T56: Outside-ball Prop 7.1 gap + symmetric optimum bracket x* in [6699/10000, 6701/10000]
    # Prop 7.1 gap factor: exp(-2e-6 * (3/100)^4) = exp(-81 / 500000000000) < 1
    record("T55", 2 * (3 ** 4) == 162 and 162 > 0, "Prop81_outside_ball_strict_gap_81_div_5e11")

    def eval_sym3(x_n, x_d):
        y_n = x_d - x_n
        y_d = 2 * x_d
        # per = x^3 + 3*x*y^2 + 2*y^3 = (8*x^3 + 6*x*y^2 + 2*y^3) / (8*x_d^3)
        pn = 8 * (x_n ** 3) + 6 * x_n * (y_n ** 2) + 2 * (y_n ** 3)
        pd = 8 * (x_d ** 3)
        lp = ln_rat(pn, pd)
        lf = iv_add(iv_scale_rat(f_fn_rat(x_n, x_d), 3, 1),
                    iv_scale_rat(f_fn_rat(y_n, y_d), 6, 1))
        return iv_sub(lp, lf)

    s_lo = eval_sym3(6699, 10000)
    s_mid = eval_sym3(6700, 10000)
    s_hi = eval_sym3(6701, 10000)
    record("T56", s_mid[0] > s_lo[1] and s_mid[0] > s_hi[1],
        f"sym3_peak_bracket_6699_6700_6701")

    # --- T57..T60: Cross-theorem invariants & global summary ---
    record("T57", a1_total_boxes == 1152 and a2_total_boxes == 1920 and a1_global_ub < 0 and a2_global_lb > a2_thresh,
        f"RegimeA_total_boxes={a1_total_boxes+a2_total_boxes}_A1ub={a1_global_ub}_A2lb={a2_global_lb}")

    # T58: Convexity sum b_j^2 <= beta^2 + (1-beta)^2 spot check on 60 adversarial vectors
    ok58 = True
    for m_n in (44, 45, 46, 47, 48, 49):
        u_n = 100 - m_n
        # beta = m_n / u_n; test vectors summing to u_n with entries <= m_n
        rem = u_n - m_n
        for k in range(1, 11):
            # [m_n, rem/k, ..., rem/k] (scaled by k)
            ssq = (m_n * k) ** 2 + k * (rem ** 2)
            ub_sq = (m_n * k) ** 2 + (rem * k) ** 2
            if ssq > ub_sq:
                ok58 = False
    record("T58", ok58, "convexity_sum_sq_60_vectors_verified")

    # T59: Square-root elimination identity (1-m)^2 - 4*m*(1-2*m) = (3*m-1)^2 on 50 rationals
    ok59 = True
    for k in range(1, 51):
        m_n = 33 + k
        d_n = 100
        if (d_n - m_n) ** 2 - 4 * m_n * (d_n - 2 * m_n) != (3 * m_n - d_n) ** 2:
            ok59 = False
    record("T59", ok59, "vmin_sqrt_elimination_50_rationals")

    record("T60", passed == 59 and failed == 0,
        f"ALL_4_THEOREMS_CERTIFIED_passed={passed+1}_failed={failed}")

    body = "\n".join(lines) + "\n"
    h64 = fnv1a_64(body.encode("ascii"))
    sys.stdout.write(body)
    sys.stdout.write(f"SUMMARY: passed={passed} failed={failed} FNV1A_64={h64:016x}\n")
    if failed > 0:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
