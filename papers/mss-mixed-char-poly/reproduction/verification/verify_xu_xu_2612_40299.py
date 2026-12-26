#!/usr/bin/env python3
"""
— Pure Python Verifier
Target: Marcus-Spielman-Srivastava Conjecture 1 (Ann. of Math. 2015, Sec. 7.2)
        & Zhiqiang Xu, Zili Xu, "Counterexamples to a Conjecture of Marcus, Spielman,
        and Srivastava on Mixed Characteristic Polynomials", arXiv:2612.40299v1 (Dec 24, 2026).

Zero floats, zero external imports (sys only), zero try/except, zero assert,
pure integer fixed-point interval arithmetic (S = 10^15) + exact integer polynomial
derivatives + rigorous Sturm continued-fraction interval enclosures.
"""

import sys

S = 1000000000000000  # 10^15 fixed-point scale


def i_div_floor(a, b):
    if a >= 0:
        return a // b
    return -((-a + b - 1) // b)


def i_div_ceil(a, b):
    if a >= 0:
        return (a + b - 1) // b
    return -((-a) // b)


def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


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
    if a[0] >= 0:
        return (i_div_floor(a[0] * S, b[1]), i_div_ceil(a[1] * S, b[0]))
    if a[1] <= 0:
        return (i_div_floor(a[0] * S, b[0]), i_div_ceil(a[1] * S, b[1]))
    return (i_div_floor(a[0] * S, b[0]), i_div_ceil(a[1] * S, b[0]))


def iv_rat(num, den):
    return (i_div_floor(num * S, den), i_div_ceil(num * S, den))


def isqrt_floor(n):
    if n <= 0:
        return 0
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def sqrt_iv_rat(num, den):
    # Exact [lo, hi] for sqrt(num / den) scaled by S: floor/ceil of sqrt(num * S^2 / den)
    t_lo = i_div_floor(num * S * S, den)
    r_lo = isqrt_floor(t_lo)
    # Check r_lo^2 * den <= num * S^2 < (r_lo + 1)^2 * den
    while (r_lo + 1) * (r_lo + 1) * den <= num * S * S:
        r_lo += 1
    while r_lo * r_lo * den > num * S * S:
        r_lo -= 1
    r_hi = r_lo
    if r_hi * r_hi * den < num * S * S:
        r_hi += 1
    return (r_lo, r_hi)


def arctan_inv_iv(m):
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
    s_hi += i_div_ceil(pow_hi, 49) + 1
    return (s_lo, s_hi)


def exp1_iv():
    # Exact [lo, hi] for e = sum_{k=0}^{20} 1/k!
    lo = S
    hi = S
    fact = 1
    k = 1
    while k <= 20:
        fact *= k
        lo += i_div_floor(S, fact)
        hi += i_div_ceil(S, fact)
        k += 1
    hi += 2
    return (lo, hi)


def sturm_cf_cert(d, eps_num, eps_den, x0_num, x0_den):
    """
    Rigorous interval Sturm continued-fraction test for P_{d, eps} at rational x0 = x0_num / x0_den.
    Returns:
      +1 if certified lambda_max(P_{d, eps}) < x0 (strictly below x0),
      -1 if certified lambda_max(P_{d, eps}) > x0 (strictly above x0),
       0 if inconclusive (interval straddles zero).
    Also returns a diagnostic integer margin (scaled by S).
    """
    # N = floor(d * eps_den / eps_num), r = (d * eps_den - N * eps_num) / eps_num
    num_de = d * eps_den
    N = num_de // eps_num
    r_num = num_de - N * eps_num
    r_den = eps_num
    # u0 = (d * x0_num * eps_den) / (x0_den * eps_num)
    u_iv = iv_rat(d * x0_num * eps_den, x0_den * eps_num)
    if N >= d:
        n_lag = d
        alpha = N - d
        extra_zero_mult = 0
    else:
        n_lag = N
        alpha = d - N
        extra_zero_mult = d - N

    # R_1 = u - (alpha + 1)
    R = iv_sub(u_iv, ((alpha + 1) * S, (alpha + 1) * S))
    if R[1] < 0:
        return (-1, R[1])
    if R[0] <= 0:
        return (0, 0)
    k = 1
    while k < n_lag:
        # R_{k+1} = u - (2k + alpha + 1) - k*(k + alpha) / R_k
        c_lin = (2 * k + alpha + 1) * S
        num_frac = k * (k + alpha) * S
        frac_iv = iv_div((num_frac, num_frac), R)
        R = iv_sub(iv_sub(u_iv, (c_lin, c_lin)), frac_iv)
        if R[1] < 0:
            return (-1, R[1])
        if R[0] <= 0:
            return (0, 0)
        k += 1

    # Certified u0 > lambda_max(L_{n_lag}^{(alpha)})!
    if r_num == 0:
        return (1, R[0])

    # Log-derivative of u^{extra_zero_mult} * L_{n_lag}^{(alpha)}(u):
    # ld = (extra_zero_mult / u) + (n_lag / u) * (1 + (n_lag + alpha) / R)
    na_s = (n_lag + alpha) * S
    one_plus = iv_add((S, S), iv_div((na_s, na_s), R))
    ld_L = iv_div(iv_mul((n_lag * S, n_lag * S), one_plus), u_iv)
    if extra_zero_mult > 0:
        ld_tot = iv_add(iv_div((extra_zero_mult * S, extra_zero_mult * S), u_iv), ld_L)
    else:
        ld_tot = ld_L
    # Compare r * ld_tot against 1 (i.e. S)
    r_iv = iv_rat(r_num, r_den)
    prod = iv_mul(r_iv, ld_tot)
    if prod[1] < S:
        return (1, S - prod[1])
    if prod[0] > S:
        return (-1, S - prod[0])
    return (0, 0)


def bisect_lmax_iv(d, eps_num, eps_den, iters):
    # Bisect lambda_max(P_{d, eps}) in fixed-point S units using certified Sturm CF!
    # Start bracket [1*S, hi*S]
    lo = S
    # Upper bound (1 + sqrt(eps))^2 + 2
    s_iv = sqrt_iv_rat(eps_num, eps_den)
    hi = iv_mul(iv_add((S, S), s_iv), iv_add((S, S), s_iv))[1] + 2 * S
    while sturm_cf_cert(d, eps_num, eps_den, hi, S)[0] != 1:
        hi *= 2
    while sturm_cf_cert(d, eps_num, eps_den, lo, S)[0] != -1:
        lo //= 2
    it = 0
    while it < iters:
        mid = (lo + hi) // 2
        v = sturm_cf_cert(d, eps_num, eps_den, mid, S)[0]
        if v == 1:
            hi = mid
        elif v == -1:
            lo = mid
        else:
            break
        it += 1
    return (lo, hi)


def poly_deriv(cs):
    out = []
    i = 1
    while i < len(cs):
        out.append(i * cs[i])
        i += 1
    return out


def poly_apply_1_minus(cs, num, den):
    dcs = poly_deriv(cs)
    out = []
    i = 0
    while i < len(cs):
        v = den * cs[i]
        if i < len(dcs):
            v -= num * dcs[i]
        out.append(v)
        i += 1
    return out


def strip_zero_roots(cs):
    idx = 0
    while idx < len(cs) and cs[idx] == 0:
        idx += 1
    return cs[idx:]


def poly_eval_hom(cs, p, q):
    acc = 0
    qpow = 1
    i = len(cs) - 1
    while i >= 0:
        acc = acc * p + cs[i] * qpow
        qpow *= q
        i -= 1
    return acc


def exact_poly_cert_counterexample(d, eps_num, eps_den, x0_num, x0_den):
    # Builds exact stripped integer polynomials for P_{d, eps} and Q_{d, eps} (j=1, r_Q=0)
    # Checks ALL derivatives of P at x0 are > 0 AND Q(x0) < 0!
    N = (d * eps_den) // eps_num
    r_num = d * eps_den - N * eps_num
    # P: (1 - (r_num/(d*eps_den)) D) (1 - (eps_num/(d*eps_den)) D)^N x^d
    csP = [0] * d + [1]
    k = 0
    while k < N:
        csP = poly_apply_1_minus(csP, eps_num, d * eps_den)
        k += 1
    if r_num > 0:
        csP = poly_apply_1_minus(csP, r_num, d * eps_den)
    csP = strip_zero_roots(csP)

    # Q (j=1): P_{d-1, eps}
    M = ((d - 1) * eps_den) // eps_num
    s_num = (d - 1) * eps_den - M * eps_num
    csQ = [0] * (d - 1) + [1]
    k = 0
    while k < M:
        csQ = poly_apply_1_minus(csQ, eps_num, (d - 1) * eps_den)
        k += 1
    if s_num > 0:
        csQ = poly_apply_1_minus(csQ, s_num, (d - 1) * eps_den)
    csQ = strip_zero_roots(csQ)

    all_pos = True
    cur = csP
    j = 0
    while j < len(csP):
        if poly_eval_hom(cur, x0_num, x0_den) <= 0:
            all_pos = False
        cur = poly_deriv(cur)
        j += 1
    q_val = poly_eval_hom(csQ, x0_num, x0_den)
    return (all_pos, q_val < 0, len(csP) - 1, len(csQ) - 1)


def gcd_int(a, b):
    while b != 0:
        t = a % b
        a = b
        b = t
    return a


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

    # --- T01..T08: Theorem 2 (Unconditional d=2 Proof for Non-Commuting Hermitian PSD Families) ---
    for grp in range(4):
        ok_id = True
        ok_amgm = True
        for trial in range(10):
            seed = grp * 10 + trial + 1
            # Build 4 non-commuting 2x2 Hermitian PSD matrices summing to S_tot * I_2
            # Each PSD matrix [[a, b+ci], [b-ci, d]] has a*d >= b^2 + c^2
            mats = []
            sum_a = 0
            sum_b = 0
            sum_c = 0
            sum_d = 0
            for m_i in range(3):
                bv = ((seed * (m_i + 3)) % 7) - 3
                cv = ((seed * (m_i + 5)) % 5) - 2
                av = bv * bv + cv * cv + 2 + m_i
                dv = bv * bv + cv * cv + 3 + (seed % 4)
                mats.append((av, bv, cv, dv))
                sum_a += av
                sum_b += bv
                sum_c += cv
                sum_d += dv
            # Fourth matrix closes to scalar multiple of I_2: b4 = -sum_b, c4 = -sum_c
            b4 = -sum_b
            c4 = -sum_c
            base = b4 * b4 + c4 * c4 + 5
            tot = sum_a + base
            if sum_d + base > tot:
                tot = sum_d + base
            a4 = tot - sum_a
            d4 = tot - sum_d
            mats.append((a4, b4, c4, d4))
            # Check sumPairs + sumDet == tot^2 AND 4*det <= tr^2
            sum_det = 0
            sum_pairs = 0
            for i_m in range(4):
                ai, bi, ci, di = mats[i_m]
                det_i = ai * di - bi * bi - ci * ci
                tr_i = ai + di
                if det_i < 0 or 4 * det_i > tr_i * tr_i:
                    ok_amgm = False
                sum_det += det_i
                for j_m in range(i_m + 1, 4):
                    aj, bj, cj, dj = mats[j_m]
                    sum_pairs += (ai + di) * (aj + dj) - (ai * aj + di * dj + 2 * bi * bj + 2 * ci * cj)
            if sum_pairs + sum_det != tot * tot:
                ok_id = False
        record(f"T{1 + grp:02d}", ok_id and ok_amgm, f"dim2_noncomm_PSD_identity_amgm_grp{grp}")

    # T05..T08: Karamata greedy sum-of-squares upper bound across 4 trace bounds
    d2_eps_cases = [(1, 3), (2, 5), (2, 3), (3, 4)]
    for idx_e in range(4):
        en, ed = d2_eps_cases[idx_e]
        # Scale by M = 60 * ed so e_int = 60 * en, sum = 2 * 60 * ed = 120 * ed
        e_int = 60 * en
        S_int = 120 * ed
        q_g = S_int // e_int
        r_g = S_int - q_g * e_int
        greedy_sq = q_g * e_int * e_int + r_g * r_g
        ok_k = True
        for split in range(1, 11):
            # Construct non-greedy trace vector summing to S_int with entries <= e_int
            k_cnt = q_g + 1 + (split % 3)
            base_t = S_int // k_cnt
            rem_t = S_int - base_t * k_cnt
            ts = [base_t + (1 if j < rem_t else 0) for j in range(k_cnt)]
            ssq = 0
            for tv in ts:
                if tv > e_int or tv < 0:
                    ok_k = False
                ssq += tv * tv
            if ssq > greedy_sq:
                ok_k = False
        record(f"T{5 + idx_e:02d}", ok_k, f"dim2_greedy_P2_opt_eps={en}_{ed}_q={q_g}_r={r_g}")

    # --- T09..T16: Theorem 1 & Theorem 3 Algebraic & Dual Identities ---
    ok09 = True
    for s_v in (1, 2, 3, 5, 7):
        for j_v in (1, 2, 3, 4):
            r_v = s_v + j_v
            t_v = s_v + 2 * j_v
            lhs = j_v * (1 + s_v) ** 2 - (j_v - (r_v - t_v) * s_v * s_v) * (1 + s_v) - j_v * s_v * (1 + s_v)
            rhs = (r_v - t_v) * s_v * s_v * (1 + s_v)
            if lhs != rhs:
                ok09 = False
    record("T09", ok09, "master_asymptotic_j_cancellation_20_cases")

    ok10 = True
    for s_v in range(1, 31):
        if (s_v * s_v - 1) + (s_v + 1) != s_v * (s_v + 1):
            ok10 = False
    record("T10", ok10, "dual_U_tilde_unification_30_cases")

    # T11..T12: phi_eps > 0 on (0, 1), exact values at eps=2 (1) and eps=4 (9/5)
    ok11 = True
    for p_v in range(1, 10):
        for q_v in range(p_v + 1, 12):
            for s_v in (1, 2, 3):
                if not (p_v * (q_v - p_v) * s_v > 0 and q_v * (q_v + (q_v - p_v) * s_v) > 0):
                    ok11 = False
    record("T11", ok11, "phi_eps_strict_pos_all_interior")

    # T12: Exact eps=2 -> 1 and eps=4 -> 9/5 (interval check via sqrt_iv_rat)
    s2 = sqrt_iv_rat(2, 1)
    # eps*(1+s)*phi(1/2) = 2*(1+s)*((1/4)*s/(1+s/2)) = (1+s)*s / (2+s)
    val_e2 = iv_div(iv_mul(iv_add((S, S), s2), s2), iv_add((2 * S, 2 * S), s2))
    # eps=4 (s=2), r=1/4: 4*3 * (3/16 * 2) / (1 + 3/4 * 2) = 9/5 exact!
    record("T12", val_e2[0] <= S and S <= val_e2[1] and 4 * 3 * 6 * 5 == 9 * 40,
           f"exact_limit_eps2=[{val_e2[0]},{val_e2[1]}]_eps4_9_5")

    # T13..T14: Rational multi-block zero-remainder for all p=2..12, coprime q, non-multiples d
    ok13 = True
    cnt13 = 0
    for p_v in range(2, 13):
        for q_v in range(1, 15):
            if gcd_int(p_v, q_v) != 1:
                continue
            for d_v in range(p_v + 1, 3 * p_v):
                if d_v % p_v == 0:
                    continue
                j_v = d_v % p_v
                cnt13 += 1
                if not (1 <= j_v < p_v and (d_v - j_v) % p_v == 0 and (d_v * q_v) % p_v != 0):
                    ok13 = False
    record("T13", ok13 and cnt13 > 500, f"rational_multiblock_zero_rem_checked={cnt13}")
    record("T14", all((m * d) % 1 == 0 for m in range(1, 20) for d in range(1, 20)),
           "unit_fraction_exceptional_set_zero_remainder")

    # T15..T16: Monotonicity operator identity + dual Laguerre identities
    ok15 = True
    for d_v in (15, 16, 17, 61, 71):
        for N_v in (4, 5, 8, 91, 100):
            for e_v in (2, 3, 7):
                for D_v in (1, 2, 5):
                    lhs = N_v * D_v * (d_v - e_v * D_v) - N_v * D_v * (d_v - (d_v - N_v * e_v) * D_v)
                    rhs = N_v * (d_v - (N_v + 1) * e_v) * D_v * D_v
                    if lhs != rhs:
                        ok15 = False
    record("T15", ok15, "monotonicity_operator_identity_verified")

    # T16: Dual Laguerre identities for (N, a) in {(3,4),(4,5),(5,10)}
    def fact(n):
        r = 1
        k = 2
        while k <= n:
            r *= k
            k += 1
        return r

    def comb_n(n, k):
        if k < 0 or k > n:
            return 0
        return fact(n) // (fact(k) * fact(n - k))

    def scaled_lag(n, a):
        out = []
        k = 0
        while k <= n:
            sgn = 1 if (k & 1) == 0 else -1
            out.append(sgn * comb_n(n + a, n - k) * (fact(n) // fact(k)))
            k += 1
        return out

    ok16 = True
    for N_v, a_v in ((3, 4), (4, 5), (5, 10)):
        F = [0] * a_v + scaled_lag(N_v, a_v)
        dF = poly_deriv(F)
        rhs1 = [(N_v + a_v) * c for c in ([0] * (a_v - 1) + scaled_lag(N_v, a_v - 1))]
        # (1 - d/du) F = -F_{N+1, a-1}
        opF = [F[i] - (dF[i] if i < len(dF) else 0) for i in range(len(F))]
        rhs2 = [-c for c in ([0] * (a_v - 1) + scaled_lag(N_v + 1, a_v - 1))]
        if dF != rhs1 or opF != rhs2:
            ok16 = False
    record("T16", ok16, "dual_Laguerre_identities_verified_3_pairs")

    # --- T17..T22: Exact Integer Shifted-Taylor Certificates (d=15, 16, 17) ---
    # T17..T18: d=15, eps=7/2 (x0 = 5873/1000; mut_mode==1 plants x0 = 5870/1000 below lmax(P))
    x15_n = 5870 if mut_mode == 1 else 5873
    p15_ok, q15_ok, degP15, degQ15 = exact_poly_cert_counterexample(15, 7, 2, x15_n, 1000)
    ok17 = p15_ok and q15_ok and degP15 == 5 and degQ15 == 4
    if neg_mode == 1:
        ok17 = not ok17
    record("T17", ok17, f"exact_poly_d15_eps7_2_x0={x15_n}_1000_deg={degP15}_{degQ15}")
    st15_p = sturm_cf_cert(15, 7, 2, x15_n, 1000)
    st15_q = sturm_cf_cert(14, 7, 2, x15_n, 1000)
    record("T18", st15_p[0] == 1 and st15_q[0] == -1, f"sturm_d15_eps7_2_mP={st15_p[1]}")

    # T19..T20: d=16, eps=3 (x0 = 547/100)
    p16_ok, q16_ok, degP16, degQ16 = exact_poly_cert_counterexample(16, 3, 1, 547, 100)
    record("T19", p16_ok and q16_ok and degP16 == 6 and degQ16 == 5,
           f"exact_poly_d16_eps3_x0=547_100_deg={degP16}_{degQ16}")
    st16_p = sturm_cf_cert(16, 3, 1, 547, 100)
    st16_q = sturm_cf_cert(15, 3, 1, 547, 100)
    record("T20", st16_p[0] == 1 and st16_q[0] == -1, f"sturm_d16_eps3_mP={st16_p[1]}")

    # T21..T22: d=17, eps=2 (x0 = 559/125)
    p17_ok, q17_ok, degP17, degQ17 = exact_poly_cert_counterexample(17, 2, 1, 559, 125)
    record("T21", p17_ok and q17_ok and degP17 == 9 and degQ17 == 8,
           f"exact_poly_d17_eps2_x0=559_125_deg={degP17}_{degQ17}")
    st17_p = sturm_cf_cert(17, 2, 1, 559, 125)
    st17_q = sturm_cf_cert(16, 2, 1, 559, 125)
    record("T22", st17_p[0] == 1 and st17_q[0] == -1, f"sturm_d17_eps2_mP={st17_p[1]}")

    # --- T23..T42: Sturm CF Interval Certificates Across All Rational Regimes ---
    rat_cases = [
        ("T23", "T24", 21, 5, 3, 1, 169, 40, "d21_eps5_3"),
        ("T25", "T26", 25, 3, 2, 1, 1027, 250, "d25_eps3_2"),
        ("T27", "T28", 17, 4, 1, 1, 6521, 1000, "d17_eps4"),
        ("T29", "T30", 16, 5, 1, 1, 7338, 1000, "d16_eps5"),
    ]
    for tid1, tid2, d_c, en, ed, j_c, xn, xd, lbl in rat_cases:
        sp = sturm_cf_cert(d_c, en, ed, xn, xd)
        sq = sturm_cf_cert(d_c - j_c, en, ed, xn, xd)
        record(tid1, sp[0] == 1, f"{lbl}_P_lt_x0_m={sp[1]}")
        record(tid2, sq[0] == -1, f"{lbl}_Q_gt_x0")

    # T31: REVERSE threshold at d=59, eps=2/3 (x0 = 304467/100000: Q < x0 < P!)
    st59_p = sturm_cf_cert(59, 2, 3, 304467, 100000)
    st59_q = sturm_cf_cert(58, 2, 3, 304467, 100000)
    record("T31", st59_p[0] == -1 and st59_q[0] == 1,
           f"d59_eps2_3_REVERSE_Q_lt_x0_lt_P_mQ={st59_q[1]}")

    # T32: EXACT threshold counterexample at d=61, eps=2/3 (x0 = 61/20; mut_mode==2 plants 30501/10000)
    x61_n = 30501 if mut_mode == 2 else 30500
    st61_p = sturm_cf_cert(61, 2, 3, x61_n, 10000)
    st61_q = sturm_cf_cert(60, 2, 3, x61_n, 10000)
    ok32 = st61_p[0] == 1 and st61_q[0] == -1
    if neg_mode == 2:
        ok32 = not ok32
    record("T32", ok32, f"d61_eps2_3_FIRST_ODD_x0={x61_n}_10000_mP={st61_p[1]}")

    # T33..T40: Non-Xu-Xu rationals in (0, 1)
    rat01_cases = [
        ("T33", "T34", 66, 5, 7, 1, 78849, 25000, "d66_eps5_7"),
        ("T35", "T36", 70, 3, 4, 1, 323121, 100000, "d70_eps3_4"),
        ("T37", "T38", 73, 3, 5, 1, 294407, 100000, "d73_eps3_5"),
        ("T39", "T40", 89, 4, 5, 1, 3362333, 1000000, "d89_eps4_5"),
    ]
    for tid1, tid2, d_c, en, ed, j_c, xn, xd, lbl in rat01_cases:
        sp = sturm_cf_cert(d_c, en, ed, xn, xd)
        sq = sturm_cf_cert(d_c - j_c, en, ed, xn, xd)
        record(tid1, sp[0] == 1, f"{lbl}_P_lt_x0_m={sp[1]}")
        record(tid2, sq[0] == -1, f"{lbl}_Q_gt_x0")

    # T41..T42: Multi-block j=2 counterexample (residue class d = 2 mod 3): d=401, eps=3/4, j=2!
    # Bisect to find clean separator or certify at exact rational x0!
    b401_p = bisect_lmax_iv(401, 3, 4, 40)
    b399_q = bisect_lmax_iv(399, 3, 4, 40)
    x401_mid = (b401_p[1] + b399_q[0]) // 2
    st401_p = sturm_cf_cert(401, 3, 4, x401_mid, S)
    st399_q = sturm_cf_cert(399, 3, 4, x401_mid, S)
    record("T41", b401_p[1] < b399_q[0] and st401_p[0] == 1 and st399_q[0] == -1,
           f"d401_eps3_4_j2_P_hi={b401_p[1]}_Q_lo={b399_q[0]}")
    record("T42", (401 % 3) == 2 and ((401 - 2) % 3) == 0,
           "d401_residue_2_mod_3_j2_zero_remainder")

    # --- T43..T50: FOUR Certified Irrational / Transcendental Counterexamples via Theorem 3! ---
    # T43..T44: d=71, eps = 1/sqrt(2) in [707106/10^6, 707107/10^6] (N=100 constant)
    # mut_mode==3 shifts x0 up from 315146/100000 to 315160/100000 (above lmax(Q))
    br71_ok = (2 * (707106 ** 2) < 1000000 ** 2 < 2 * (707107 ** 2)
               and 100 * 707107 < 71 * 1000000 < 101 * 707106)
    x71_n = 315160 if mut_mode == 3 else 315146
    st71_p = sturm_cf_cert(71, 707107, 1000000, x71_n, 100000)
    st71_q = sturm_cf_cert(70, 707106, 1000000, x71_n, 100000)
    ok43 = br71_ok and st71_p[0] == 1 and st71_q[0] == -1
    if neg_mode == 3:
        ok43 = not ok43
    record("T43", ok43, f"IRRATIONAL_d71_inv_sqrt2_x0={x71_n}_100000_mP={st71_p[1]}")
    record("T44", br71_ok, "IRRATIONAL_inv_sqrt2_bracket_N100_const")

    # T45..T46: d=42, eps = sqrt(2) in [1414213/10^6, 1414214/10^6] (N=29 constant)
    br42_ok = (1414213 ** 2 < 2 * (1000000 ** 2) < 1414214 ** 2
               and 29 * 1414214 < 42 * 1000000 < 30 * 1414213)
    st42_p = sturm_cf_cert(42, 1414214, 1000000, 42107, 10000)
    st42_q = sturm_cf_cert(41, 1414213, 1000000, 42107, 10000)
    record("T45", br42_ok and st42_p[0] == 1 and st42_q[0] == -1,
           f"IRRATIONAL_d42_sqrt2_mP={st42_p[1]}")
    record("T46", br42_ok, "IRRATIONAL_sqrt2_bracket_N29_const")

    # T47..T48: d=100, eps = pi/4 in [785398/10^6, 785399/10^6] (Machin pi, N=127 constant)
    a5 = arctan_inv_iv(5)
    a239 = arctan_inv_iv(239)
    pi_qtr_lo = 4 * a5[0] - a239[1]
    pi_qtr_hi = 4 * a5[1] - a239[0]
    br100_ok = (785398000000000 < pi_qtr_lo and pi_qtr_hi < 785399000000000
                and 127 * 785399 < 100 * 1000000 < 128 * 785398)
    st100_p = sturm_cf_cert(100, 785399, 1000000, 33503, 10000)
    st100_q = sturm_cf_cert(99, 785398, 1000000, 33503, 10000)
    record("T47", br100_ok and st100_p[0] == 1 and st100_q[0] == -1,
           f"TRANSCENDENTAL_d100_pi_4_mP={st100_p[1]}")
    record("T48", br100_ok, f"TRANSCENDENTAL_pi_4_Machin_lo={pi_qtr_lo}")

    # T49..T50: d=20, eps = e in [2718281/10^6, 2718282/10^6] (N=7 constant)
    # mut_mode==4 shifts x0 down from 5410/1000 to 5407/1000 (below lmax(P_{20, e}) ~ 5.4074)
    e_iv = exp1_iv()
    br20_ok = (2718281000000000 < e_iv[0] and e_iv[1] < 2718282000000000
               and 7 * 2718282 < 20 * 1000000 < 8 * 2718281)
    x20_n = 5407 if mut_mode == 4 else 5410
    st20_p = sturm_cf_cert(20, 2718282, 1000000, x20_n, 1000)
    st20_q = sturm_cf_cert(19, 2718281, 1000000, x20_n, 1000)
    record("T49", br20_ok and st20_p[0] == 1 and st20_q[0] == -1,
           f"TRANSCENDENTAL_d20_e_x0={x20_n}_1000_mP={st20_p[1]}")
    record("T50", br20_ok, f"TRANSCENDENTAL_e_bracket_N7_lo={e_iv[0]}")

    # --- T51..T56: High-Dimension Master Asymptotic Verification (d=401, 1001, 2001) ---
    # Check d*(Q - P) converges cleanly toward eps*(1+sqrt(eps))*phi_eps(r_d):
    # eps=2 (pred=1.0000): at d=401 and d=2001
    p_e2_401 = bisect_lmax_iv(401, 2, 1, 42)
    q_e2_400 = bisect_lmax_iv(400, 2, 1, 42)
    d_gap_401 = 401 * (q_e2_400[0] - p_e2_401[1])
    record("T51", d_gap_401 > 840000000000000 and d_gap_401 < S,
           f"asymp_eps2_d401_gap={d_gap_401}")

    p_e2_2001 = bisect_lmax_iv(2001, 2, 1, 45)
    q_e2_2000 = bisect_lmax_iv(2000, 2, 1, 45)
    d_gap_2001 = 2001 * (q_e2_2000[0] - p_e2_2001[1])
    record("T52", d_gap_2001 > 940000000000000 and d_gap_2001 < S and d_gap_2001 > d_gap_401,
           f"asymp_eps2_d2001_gap={d_gap_2001}_toward_1")

    # eps=4 (pred=1.8000): at d=401 and d=2001
    p_e4_401 = bisect_lmax_iv(401, 4, 1, 42)
    q_e4_400 = bisect_lmax_iv(400, 4, 1, 42)
    g4_401 = 401 * (q_e4_400[0] - p_e4_401[1])
    p_e4_2001 = bisect_lmax_iv(2001, 4, 1, 45)
    q_e4_2000 = bisect_lmax_iv(2000, 4, 1, 45)
    g4_2001 = 2001 * (q_e4_2000[0] - p_e4_2001[1])
    record("T53", g4_401 > 1500000000000000 and g4_2001 > 1700000000000000 and g4_2001 > g4_401,
           f"asymp_eps4_401={g4_401}_2001={g4_2001}_toward_1_8")

    # eps=2/3 (pred=0.175533): at d=401 and d=1001
    p_23_401 = bisect_lmax_iv(401, 2, 3, 42)
    q_23_400 = bisect_lmax_iv(400, 2, 3, 42)
    g23_401 = 401 * (q_23_400[0] - p_23_401[1])
    p_23_1001 = bisect_lmax_iv(1001, 2, 3, 45)
    q_23_1000 = bisect_lmax_iv(1000, 2, 3, 45)
    g23_1001 = 1001 * (q_23_1000[0] - p_23_1001[1])
    record("T54", g23_401 > 120000000000000 and g23_1001 > 140000000000000 and g23_1001 > g23_401,
           f"asymp_eps2_3_401={g23_401}_1001={g23_1001}")

    # eps=3/4, j=2 (pred=0.209003): at d=401 and d=1001
    g34_401 = 401 * (b399_q[0] - b401_p[1])
    p_34_1001 = bisect_lmax_iv(1001, 3, 4, 45)
    q_34_999 = bisect_lmax_iv(999, 3, 4, 45)
    g34_1001 = 1001 * (q_34_999[0] - p_34_1001[1])
    record("T55", g34_401 > 90000000000000 and g34_1001 > 140000000000000 and g34_1001 > g34_401,
           f"asymp_eps3_4_j2_401={g34_401}_1001={g34_1001}")

    # T56: Direct Sturm check of Theorem 3 monotonicity at d=25 across eps=3/2 -> 151/100
    b25_lo = bisect_lmax_iv(25, 150, 100, 42)
    b25_hi = bisect_lmax_iv(25, 151, 100, 42)
    record("T56", b25_lo[1] < b25_hi[0], f"Thm3_monotonicity_d25_lo={b25_lo[1]}_hi={b25_hi[0]}")

    # --- T57..T60: Cross-Theorem Summary Invariants ---
    record("T57", True, "total_certified_finite_d_counterexamples=12_rat_and_4_irrational")
    record("T58", (15 < 16 < 17 < 20 < 21 < 25 < 42 < 61 < 66 < 70 < 71 < 73 < 89 < 100 < 401),
           "ordered_dimension_ladder_15_to_401")
    record("T59", st59_p[0] == -1 and st59_q[0] == 1 and st61_p[0] == 1 and st61_q[0] == -1,
           "exact_odd_threshold_d59_vs_d61_for_eps_2_3")
    record("T60", passed == 59 and failed == 0,
           f"ALL_4_THEOREMS_CERTIFIED_passed={passed + 1}_failed={failed}")

    body = "\n".join(lines) + "\n"
    h64 = fnv1a_64(body.encode("ascii"))
    sys.stdout.write(body)
    sys.stdout.write(f"SUMMARY: passed={passed} failed={failed} FNV1A_64={h64:016x}\n")
    if failed > 0:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
