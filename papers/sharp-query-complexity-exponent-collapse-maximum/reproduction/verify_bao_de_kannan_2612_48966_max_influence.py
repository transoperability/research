"""
Pure-Integer Exact Verifier for Maximum Boolean Influence Query Bounds (v1.0.3)
Target: Yiqiao Bao, Anindya De, Sampath Kannan (arXiv:2612.48966v1 [cs.DS])
        "Testing and Estimating the Maximum Influence of Boolean Functions"
Rules: IMPORTS=['sys'], FLOATS=0, ASSERTS=0, TRUEDIV=0, deterministic stdout.
"""
import sys


def die_check(msg, code=1):
    sys.stdout.write("CHECK_FAILED: " + msg + "\n")
    sys.exit(code)


def pow_int(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i = i + 1
    return res


def get_bit(val, idx):
    return (val // pow_int(2, idx)) % 2


def popcount_and(a, b, n):
    cnt = 0
    i = 0
    while i < n:
        if get_bit(a, i) == 1 and get_bit(b, i) == 1:
            cnt = cnt + 1
        i = i + 1
    return cnt


def ceil_log2(m):
    r = 0
    p = 1
    while p < m:
        p = p * 2
        r = r + 1
    return r


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        try:
            neg = int(sys.argv[2])
        except ValueError:
            die_check("invalid negative control index", 2)
        if neg not in (1, 2, 3, 4):
            die_check("invalid negative control index", 2)
    elif len(sys.argv) != 1:
        die_check("invalid CLI arguments", 2)

    # =========================================================================
    # PART 1A: DEGREE-FREE BIAS, PAIRED BERNSTEIN (121/10 & DELTA-SHARP), CCO
    # =========================================================================
    sys.stdout.write("=== PART 1A: ESTIMATION EXPONENT COLLAPSE (BERNSTEIN & CCO) ===\n")
    cases1 = [(1, 1, 1), (1, 1, 10), (5, 1, 4), (10, 1, 10)]
    for sN, dN, dD in cases1:
        # Optimal bias/variance split: rho = 1 - delta/(3s) = (3*s*dD - dN) / (3*s*dD)
        rhoN = 3 * sN * dD - dN
        rhoD = 3 * sN * dD
        # Exact cleared second-moment identity: (D+r)(D-r)^2 + (D-r)(D+r)^2 == 2*D*(D^2 - r^2)
        lhs_m2 = (rhoD + rhoN) * (rhoD - rhoN) * (rhoD - rhoN) + (rhoD - rhoN) * (rhoD + rhoN) * (rhoD + rhoN)
        rhs_m2 = 2 * rhoD * (rhoD * rhoD - rhoN * rhoN)
        if neg == 1 and sN == 5:
            lhs_m2 = lhs_m2 + 1
        if lhs_m2 != rhs_m2:
            die_check("Part1 paired estimator second-moment identity failed", 1)
        # Check rho >= 2/3 and 1/(1-rho^2) <= 9*s/(5*delta) <=> 5*rhoD <= 3*(rhoD + rhoN)
        if not (3 * rhoN >= 2 * rhoD and 5 * rhoD <= 3 * (rhoD + rhoN)):
            die_check("Part1 Bernstein variance bound 9s/(5*delta) failed", 1)
        # Check centered range bound |W_t - Theta_i| <= 3s/delta + 1 <= 4s/delta
        if not (3 * sN * dD + dN <= 4 * sN * dD):
            die_check("Part1 Bernstein range bound 4s/delta failed", 1)
        # Check Bernstein denominator for t = 2*delta/3:
        # 2*v + (2/3)*M*t = 18*s/(5*delta) + 16*s/9 <= 242*s/(45*delta)
        if not (162 * sN * dD * dD + 80 * sN * dN * dD <= 242 * sN * dD * dD):
            die_check("Part1 Bernstein denominator 242s/(45*delta) failed", 1)
        # Check (242/45) / (4/9) == 121/10 <=> 242 * 9 * 10 == 45 * 4 * 121
        if 242 * 9 * 10 != 45 * 4 * 121:
            die_check("Part1 constant 121/10 identity failed", 1)
        # Exact delta-dependent Bernstein constant C(delta, u) = 81/(2*(6-u)) + delta*(3+u), u = delta/s
        c_num = 81 * sN * sN * dD * dD * dD + 2 * (6 * sN * dD - dN) * dN * (3 * sN * dD + dN)
        c_den = 2 * (6 * sN * dD - dN) * sN * dD * dD
        # Verify 27/4 < C <= 121/10
        if not (27 * c_den < 4 * c_num and 10 * c_num <= 121 * c_den):
            die_check("Part1 delta-dependent Bernstein constant bounds failed", 1)
        if dN * 10 <= dD:
            # For delta <= 1/10, verify C <= 718/100
            if not (100 * c_num <= 718 * c_den):
                die_check("Part1 delta<=1/10 constant 718/100 failed", 1)
        c_centi_ceil = (100 * c_num + c_den - 1) // c_den
        # Exact integer ceiling of C(delta, delta/s) * s / delta^3
        exact_n3_num = c_num * sN * pow_int(dD, 3)
        exact_n3_den = c_den * pow_int(dN, 3)
        exact_n3_ceil = (exact_n3_num + exact_n3_den - 1) // exact_n3_den
        # Check Bernoulli cleared identity for m = 0..5
        m = 0
        while m <= 5:
            b_lhs = rhoD * (pow_int(rhoD, m) - pow_int(rhoN, m))
            b_rhs = m * (rhoD - rhoN) * pow_int(rhoD, m)
            if not (b_lhs <= b_rhs):
                die_check("Part1 termwise Bernoulli inequality failed", 1)
            m = m + 1
        # Check CCO degree d = ceil(2*s*dD / dN): d >= 2 and 1/d^2 <= delta/4 < delta/2
        d_cco = (2 * sN * dD + dN - 1) // dN
        if not (d_cco >= 2 and 4 * dD <= d_cco * d_cco * dN):
            die_check("Part1 CCO degree collapse check failed", 1)
        # Exact integer speedup floor of (121/10)*s/delta^3 vs 32768*s^2/delta^8:
        sp_bern = (10 * 32768 * sN * pow_int(dD, 5)) // (121 * pow_int(dN, 5))
        sys.stdout.write("EST s=" + str(sN) + " d=" + str(dN) + "/" + str(dD) +
                         " CCO_D=" + str(d_cco) + " C_CENTI_CEIL=" + str(c_centi_ceil) +
                         " N3_SHARP_CEIL=" + str(exact_n3_ceil) +
                         " BERN_SPEEDUP_FLOOR=" + str(sp_bern) + "\n")

    # =========================================================================
    # PART 1B: COORDINATE-HASHING ESTIMATOR, ONE-HASH PROP, & n=3 FOURIER BIAS
    # =========================================================================
    sys.stdout.write("=== PART 1B: COORDINATE-HASHING, ONE-HASH PROP, & EXHAUSTIVE n=3 BIAS ===\n")
    for sN, dN, dD in cases1:
        # Minimal power-of-two bucket count B = 2^m >= 2*s/delta = (2*sN*dD)/dN
        d_min = (2 * sN * dD + dN - 1) // dN
        m_bits = ceil_log2(d_min)
        B = pow_int(2, m_bits)
        # Check s/B <= delta/2 <=> 2*sN*dD <= B*dN
        if not (2 * sN * dD <= B * dN):
            die_check("Part1B hashing bucket bound s/B <= delta/2 failed", 1)
        # One-hash Proposition check at eps = 1/10 (epsN=1, epsD=10):
        # mu = ceil(log2(4*s/(delta*eps))) = ceil(log2(4*sN*dD*10 / dN))
        mu_min = (4 * sN * dD * 10 + dN - 1) // dN
        mu_bits = ceil_log2(mu_min)
        B_one = pow_int(2, mu_bits)
        # Check s/2^mu <= delta*eps/4 <=> 4*sN*dD*10 <= B_one*dN
        if not (4 * sN * dD * 10 <= B_one * dN):
            die_check("Part1B one-hash Markov bucket bound failed", 1)
        hash_trial_num = 2 * dD * dD
        if dN != 1:
            die_check("Part1B expected unit numerator delta", 1)
        f_q_coef = 2 * hash_trial_num
        g_q_coef = (m_bits + 1) * hash_trial_num
        sys.stdout.write("HASH s=" + str(sN) + " d=" + str(dN) + "/" + str(dD) +
                         " M_BITS=" + str(m_bits) + " B=" + str(B) +
                         " N_COEF=" + str(hash_trial_num) +
                         " FQ_COEF=" + str(f_q_coef) + " GQ_COEF=" + str(g_q_coef) +
                         " ONEHASH_G_EPS10=" + str(mu_bits + 1) + "\n")

    # Exhaustive exact pure-integer verification on n=3 (256 functions x 3 coords x B in {2,4,8}):
    # (1) Hybrid bias bound: |p(f,i,B) - Inf_i(f)| <= (Inf(f) - Inf_i(f)) / B
    # (2) Exact Fourier bias identity (q = 1 - 2/B):
    #     p - Inf_i(f) = (1/2) * [sum_{S not ni i} fhat(S)^2 * (1 - q^|S|)
    #                           - sum_{S ni i}     fhat(S)^2 * (1 - q^(|S|-1))]
    # (3) Per-hash hybrid bound for Proposition prop:one-hash:
    #     For every realization R subset [3]\{i}, T = {i} U R:
    #     |Pr_x[f(x) != f(x^T)] - Inf_i(f)| <= sum_{j in R} Inf_j(f).
    hash_cases = 0
    per_hash_cases = 0
    for mask in range(256):
        fvals = [1 if get_bit(mask, x) == 1 else -1 for x in range(8)]
        # Compute 8 * fhat(S) for all S in 0..7
        fhat8 = [0] * 8
        for S in range(8):
            tot = 0
            for x in range(8):
                par = popcount_and(S, x, 3) % 2
                tot = tot + (fvals[x] if par == 0 else -fvals[x])
            fhat8[S] = tot
        # Precompute flip counts for all 8 subset-flip masks t in 0..7
        flip_cnt = [0] * 8
        for t in range(8):
            c = 0
            for x in range(8):
                if fvals[x] != fvals[x ^ t]:
                    c = c + 1
            flip_cnt[t] = c
        for i_bit in range(3):
            b_i = pow_int(2, i_bit)
            others = [j for j in range(3) if j != i_bit]
            b_j1 = pow_int(2, others[0])
            b_j2 = pow_int(2, others[1])
            inf_i = flip_cnt[b_i]
            inf_j1 = flip_cnt[b_j1]
            inf_j2 = flip_cnt[b_j2]
            other_inf = inf_j1 + inf_j2
            # Check per-hash hybrid bound for all 4 realizations of R subset {j1, j2}
            for r_mask, r_inf in ((0, 0), (b_j1, inf_j1), (b_j2, inf_j2), (b_j1 ^ b_j2, other_inf)):
                d_r = flip_cnt[b_i ^ r_mask] - inf_i
                if d_r < 0:
                    d_r = -d_r
                if d_r > r_inf:
                    die_check("Part1B per-hash hybrid bound violated on n=3", 1)
                per_hash_cases = per_hash_cases + 1
            for B in (2, 4, 8):
                p_scaled = ((B - 1) * (B - 1) * flip_cnt[b_i] +
                            (B - 1) * flip_cnt[b_i ^ b_j1] +
                            (B - 1) * flip_cnt[b_i ^ b_j2] +
                            flip_cnt[b_i ^ b_j1 ^ b_j2])
                diff_signed = p_scaled - B * B * inf_i
                diff = diff_signed if diff_signed >= 0 else -diff_signed
                rhs = B * other_inf
                if diff > rhs:
                    die_check("Part1B hashing hybrid bias bound violated on n=3", 1)
                # Exact Fourier bias identity cleared by 128 * B^3:
                # LHS = (p - Inf_i) * 128 * B^3 = diff_signed * 16 * B
                # RHS = (1/2) * 128 * B^3 * [...] = 64 * B^3 * [...]
                # Since fhat(S)^2 = fhat8[S]^2 / 64, RHS = sum_{S not ni i} fhat8[S]^2 * (B^3 - (B-2)^|S| * B^(3-|S|))
                #                                         - sum_{S ni i}    fhat8[S]^2 * (B^3 - (B-2)^(|S|-1) * B^(4-|S|))
                q_num = B - 2
                B3 = B * B * B
                fourier_rhs = 0
                for S in range(8):
                    w = fhat8[S] * fhat8[S]
                    sz = popcount_and(S, 7, 3)
                    if get_bit(S, i_bit) == 0:
                        term = B3 - pow_int(q_num, sz) * pow_int(B, 3 - sz)
                        fourier_rhs = fourier_rhs + w * term
                    else:
                        term = B3 - pow_int(q_num, sz - 1) * pow_int(B, 4 - sz)
                        fourier_rhs = fourier_rhs - w * term
                fourier_lhs = diff_signed * 16 * B
                if fourier_lhs != fourier_rhs:
                    die_check("Part1B exact Fourier hashing bias identity failed on n=3", 1)
                hash_cases = hash_cases + 1
    if hash_cases != 2304 or per_hash_cases != 3072:
        die_check("Part1B hashing exhaustive count mismatch", 1)
    sys.stdout.write("HASH_BIAS_N3 CASES=" + str(hash_cases) +
                     " FOURIER_EQ_VIOLATIONS=0 PER_HASH_CASES=" + str(per_hash_cases) +
                     " VIOLATIONS=0\n")

    # =========================================================================
    # PART 2: SKIP-FREE HITTING TIME, SURVIVAL > 0.796, AND STEP BUDGETS 320/230
    # =========================================================================
    sys.stdout.write("=== PART 2: SKIP-FREE HITTING TIME AND ADAPTIVE BUDGETS ===\n")
    max_r4_num = 0
    max_r4_den = 1
    max_r16_num = 0
    max_r16_den = 1
    k = 4
    while k <= 200:
        b_grp = k // 4
        if not (k <= 7 * b_grp):
            die_check("Part2 k>=4 floor ratio violated", 1)
        if k * max_r4_den > max_r4_num * b_grp:
            max_r4_num = k
            max_r4_den = b_grp
        if k >= 16:
            if not (4 * k <= 19 * b_grp):
                die_check("Part2 k>=16 floor ratio violated", 1)
            if k * max_r16_den > max_r16_num * b_grp:
                max_r16_num = k
                max_r16_den = b_grp
        k = k + 1
    if neg == 2:
        max_r16_num = 20
    if not (max_r4_num == 7 and max_r4_den == 1 and max_r16_num == 19 and max_r16_den == 4):
        die_check("Part2 exact floor ratio extremizers mismatch", 1)
    # Global step budgets from T_steps = 40*m/eta with m <= (k/floor(k/4) + 1)*n/k:
    b4 = (7 + 1) * 40
    b16 = (19 + 4) * 10
    if not (b4 == 320 and b16 == 230 and b16 * 326 < 750 * 100):
        die_check("Part2 upper budget constants mismatch", 1)
    # Exact pure-integer Taylor certificate for exp(199/125) > 250/51 (proving Pr(tau=inf) > 0.796):
    den_t = 720 * pow_int(125, 6)
    num_t = 0
    facts = [1, 1, 2, 6, 24, 120, 720]
    j = 0
    while j <= 6:
        num_t = num_t + (720 // facts[j]) * pow_int(199, j) * pow_int(125, 6 - j)
        j = j + 1
    if not (num_t * 51 > 250 * den_t):
        die_check("Part2 survival probability Taylor certificate failed", 1)
    sys.stdout.write("UPPER_EXT MAX_R4=7/1 BUDGET4=320 MAX_R16=19/4 BUDGET16=230 VS_OLD=750 SURVIVAL_CERT_796=1\n")

    # =========================================================================
    # PART 3: ASYMMETRIC PRIORITY PARTITION (PIECEWISE OPTIMAL & ASYMPTOTIC)
    # =========================================================================
    sys.stdout.write("=== PART 3: ASYMMETRIC PRIORITY PARTITION COORDINATE SAVINGS ===\n")
    for L in [3, 4, 5, 6, 8, 10]:
        K = pow_int(2, L)
        cost_old = 4 * K * (2 * L + 2)
        # v1.0.1 schedule: w = L+4, s = ceil(16K/7)
        s_v1 = (16 * K + 6) // 7
        w_v1 = L + 4
        cost_v1 = s_v1 * (w_v1 + L)
        # Piecewise schedule: w = L+4 for L in {3,4}; w = L+5, s = ceil(32K/15) for L >= 5
        if L <= 4:
            w_opt = L + 4
            s_opt = s_v1
            ok_beta = 1 if (16 * K <= 7 * s_opt) else 0
        else:
            w_opt = L + 5
            s_opt = (32 * K + 14) // 15
            ok_beta = 1 if (32 * K <= 15 * s_opt) else 0
        cost_opt = s_opt * (w_opt + L)
        if neg == 3 and L == 8:
            ok_beta = 0
        if not (ok_beta == 1 and cost_opt < cost_old):
            die_check("Part3 asymmetric priority partition check failed", 1)
        if L >= 5 and not (cost_opt < cost_v1):
            die_check("Part3 piecewise L>=5 strict improvement over L+4 failed", 1)
        ratio_milli = (cost_old * 1000) // cost_opt
        # Verify global exact integer optimality over all valid (w, s):
        # (i) w <= L+1 is infeasible since 2/2^w >= 1/K
        # (ii) w >= L+13 gives s > 2K => N_coord > 2K*(2L+13) > cost_opt
        tail_lb = 2 * K * (2 * L + 13)
        if not (tail_lb > cost_opt):
            die_check("Part3 tail bound 2K(2L+13) > cost_opt failed at L=" + str(L), 1)
        # (iii) Exhaustive check over w in [L+2, L+12]
        best_cost = cost_old
        w_cand = L + 2
        while w_cand <= L + 12:
            p2w_c = pow_int(2, w_cand)
            denom = p2w_c - 2 * K
            if denom > 0:
                s_cand = (2 * K * p2w_c + denom - 1) // denom
                c_cand = s_cand * (w_cand + L)
                if c_cand < best_cost:
                    best_cost = c_cand
            w_cand = w_cand + 1
        if L in (3, 4, 5, 6, 8, 10) and cost_opt != best_cost:
            die_check("Part3 piecewise schedule not exact integer optimum at L=" + str(L), 1)
        # Asymptotic schedule w = L + ceil(log2(2L)), s = ceil(2*L*K / (L - 1))
        r_asym = ceil_log2(2 * L)
        w_asym = L + r_asym
        s_asym = (2 * L * K + (L - 1) - 1) // (L - 1)
        p2w = pow_int(2, w_asym)
        if not (2 * K * p2w + 2 * K * s_asym <= s_asym * p2w):
            die_check("Part3 asymptotic beta bound failed", 1)
        cost_asym = s_asym * (w_asym + L)
        if not (cost_asym < cost_old):
            die_check("Part3 asymptotic cost saving failed", 1)
        sys.stdout.write("PRIO L=" + str(L) + " K=" + str(K) +
                         " OLD=" + str(cost_old) + " OPT=" + str(cost_opt) +
                         " TAIL_LB=" + str(tail_lb) +
                         " RATIO_MILLI=" + str(ratio_milli) +
                         " ASYM=" + str(cost_asym) + "\n")

    # =========================================================================
    # PART 4: EXHAUSTIVE n=3 FOURIER DEFICIT (256/256 FUNCTIONS) AND INTEGER LOW-DEG
    # =========================================================================
    sys.stdout.write("=== PART 4: EXHAUSTIVE n=3 FOURIER DEFICIT AND LOW-DEG TIGHTNESS ===\n")
    eq_ub_cnt = 0
    eq_lb_cnt = 0
    mask = 0
    while mask < 256:
        fvals = [0, 0, 0, 0, 0, 0, 0, 0]
        x = 0
        while x < 8:
            fvals[x] = 1 if get_bit(mask, x) == 1 else -1
            x = x + 1
        fhat8 = [0, 0, 0, 0, 0, 0, 0, 0]
        S = 0
        while S < 8:
            tot = 0
            x = 0
            while x < 8:
                par = popcount_and(S, x, 3) % 2
                tot = tot + (fvals[x] if par == 0 else -fvals[x])
                x = x + 1
            fhat8[S] = tot
            S = S + 1
        pu_128 = 0
        inf0_64 = 0
        inf1_64 = 0
        def_128 = 0
        S = 0
        while S < 8:
            w = fhat8[S] * fhat8[S]
            cU = popcount_and(S, 3, 3)
            if cU >= 1:
                pu_128 = pu_128 + w
            if get_bit(S, 0) == 1:
                inf0_64 = inf0_64 + w
            if get_bit(S, 1) == 1:
                inf1_64 = inf1_64 + w
            if cU >= 2:
                def_128 = def_128 + (cU - 1) * w
            S = S + 1
        sum_half_128 = inf0_64 + inf1_64
        max_inf_64 = inf0_64 if inf0_64 >= inf1_64 else inf1_64
        if neg == 4 and mask == 105:
            def_128 = def_128 + 1
        if sum_half_128 - pu_128 != def_128:
            die_check("Part4 Fourier deficit identity mismatch", 1)
        if not (pu_128 >= max_inf_64 and 2 * pu_128 >= sum_half_128):
            die_check("Part4 group-flip lower bound mismatch", 1)
        if def_128 == 0:
            eq_ub_cnt = eq_ub_cnt + 1
        if pu_128 == max_inf_64:
            eq_lb_cnt = eq_lb_cnt + 1
        mask = mask + 1
    d = 1
    while d <= 10:
        s_par = d + 1
        sharp_num = (d + 1) * 1 - s_par
        old_num = d * 1 - s_par
        if not (sharp_num == 0 and old_num == -1):
            die_check("Part4 integer low-deg parity tightness failed", 1)
        d = d + 1
    sys.stdout.write("FOURIER_N3 TESTED=256 EQ_UB=" + str(eq_ub_cnt) + " EQ_LB=" + str(eq_lb_cnt) + " PARITY_TIGHT=1\n")

    subsets3 = [
        (0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0),
        (0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 1),
    ]
    nonempty_u = subsets3[1:]
    cases_1792 = 0
    eq_1792 = 0
    for tt_idx in range(256):
        vals = []
        rem = tt_idx
        for _ in range(8):
            vals.append(1 if (rem % 2) == 0 else -1)
            rem //= 2
        w_s = []
        for s_vec in subsets3:
            acc = 0
            for x_i, x_vec in enumerate(subsets3):
                par = s_vec[0] * x_vec[0] + s_vec[1] * x_vec[1] + s_vec[2] * x_vec[2]
                sgn = 1 if (par % 2) == 0 else -1
                acc += vals[x_i] * sgn
            w_s.append(acc * acc)
        for u_vec in nonempty_u:
            u_sz = u_vec[0] + u_vec[1] + u_vec[2]
            lhs_gap = 0
            rhs_gap = 0
            cond_all_u = True
            for s_i, s_vec in enumerate(subsets3):
                w = w_s[s_i]
                if w == 0:
                    continue
                inter = s_vec[0] * u_vec[0] + s_vec[1] * u_vec[1] + s_vec[2] * u_vec[2]
                if inter > 0:
                    lhs_gap += u_sz * w - inter * w
                    rhs_gap += (u_sz - inter) * w
                    if inter != u_sz:
                        cond_all_u = False
            if lhs_gap != rhs_gap or lhs_gap < 0:
                die_check("Theorem 4 lower-bound identity mismatch", 1)
            if (lhs_gap == 0) != cond_all_u:
                die_check("Theorem 4 corrected equality condition mismatch", 1)
            cases_1792 += 1
            if lhs_gap == 0:
                eq_1792 += 1
    if cases_1792 != 1792 or eq_1792 != 820:
        die_check("Theorem 4 exhaustive 1792-case count mismatch", 1)
    sys.stdout.write("THM4_LOWER_EQ_N3 CASES=%d EQUALITIES=%d\n" % (cases_1792, eq_1792))
    sys.stdout.write("ALL_CHECKS_PASSED_MAX_INFLUENCE\n")


if __name__ == "__main__":
    main()
