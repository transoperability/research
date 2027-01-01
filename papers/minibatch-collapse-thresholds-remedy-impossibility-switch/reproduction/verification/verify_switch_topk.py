"""
Pure-integer verifier for Switch routing Top-K geometry, sharp IID minibatch
collapse threshold, and cross-monomial / soft-L2 remedy impossibility.
Zero float, zero division/modulo operators, zero assert, imports=['sys'] only.
"""

import sys

def idiv(a, b):
    q = 0
    r = a
    # bit-shift long division for nonnegative integers
    shift = 0
    while (b << (shift + 1)) <= r:
        shift = shift + 1
    while shift >= 0:
        cand = b << shift
        if r >= cand:
            r = r - cand
            q = q + (1 << shift)
        shift = shift - 1
    return q

SCALE = 100000000  # 10**8 fixed-point scale (safe under 64-bit signed arithmetic)


def die_check(msg):
    sys.stdout.write("CHECK_FAILED: " + msg + "\n")
    sys.exit(1)


def floor_half_sq(m):
    return idiv(m * m, 4)


def verify_part1_topk_dichotomy(neg_mode):
    sys.stdout.write("=== PART 1: TOP-K ZERO-DEAD HEAVY-ANCHOR VS HALF-DEAD DICHOTOMY ===\n")
    # 1. Exact universal crossover identity N*(K) = 4*K*K - 3*K for K = 1..16
    k = 1
    while k <= 16:
        n_star = 4 * k * k - 3 * k
        lhs = floor_half_sq(n_star + k)
        rhs = k * k * (n_star - k + 1)
        if lhs != rhs:
            die_check("Crossover identity failed at K=" + str(k))
        # Verify strict Heavy-Anchor win at N = n_star - 1 (when K >= 2)
        if k >= 2:
            n_lo = n_star - 1
            if not (floor_half_sq(n_lo + k) < k * k * (n_lo - k + 1)):
                die_check("Strict Anchor win failed at N*(K)-1 for K=" + str(k))
            n_hi = n_star + 1
            if not (floor_half_sq(n_hi + k) > k * k * (n_hi - k + 1)):
                die_check("Strict Half-Dead win failed at N*(K)+1 for K=" + str(k))
        k = k + 1
    sys.stdout.write("UNIVERSAL_CROSSOVER_EXACT=16/16\n")

    # 2. Frontier MoE architecture comparisons (scaled by 10**6)
    #    Anchor = N / (K*(N-K+1)), HalfDead = K*N / floor((N+K)**2 / 4)
    specs = [
        (3, 2, "Top2_N3"),
        (4, 2, "Top2_N4"),
        (8, 2, "Mixtral_8x7B_N8_K2"),
        (10, 2, "Top2_Tie_N10_K2"),
        (12, 2, "Top2_N12_K2"),
        (64, 8, "Qwen2_57B_A14B_N64_K8"),
        (160, 6, "DeepSeekV2_N160_K6"),
        (232, 8, "Top8_Tie_N232_K8"),
        (256, 8, "DeepSeekV3_N256_K8"),
    ]
    for N, K, tag in specs:
        anc_den = K * (N - K + 1)
        hd_num = K * N
        hd_den = floor_half_sq(N + K)
        anc_s = idiv(N * 1000000, anc_den)
        hd_s = idiv(hd_num * 1000000, hd_den)
        # Exact rational comparison: N / anc_den vs hd_num / hd_den
        # i.e. N * hd_den vs hd_num * anc_den
        c_anc = N * hd_den
        c_hd = hd_num * anc_den
        if neg_mode == 1 and N == 64 and K == 8:
            # Negative control 1: falsely claim Half-Dead beats Anchor on Qwen2-57B-A14B (N=64, K=8)
            if not (c_hd < c_anc):
                die_check("NEG1_CAUGHT: Heavy-Anchor beats Half-Dead by 2.81x on Qwen2 N=64 K=8")
        if c_anc < c_hd:
            winner = "ANCHOR"
        elif c_anc > c_hd:
            winner = "HALF_DEAD"
        else:
            winner = "EXACT_TIE"
        ratio_x100 = idiv(c_hd * 100, c_anc)
        sys.stdout.write(
            "MOE " + tag + " anc_e6=" + str(anc_s) + " hd_e6=" + str(hd_s)
            + " hd_over_anc_x100=" + str(ratio_x100) + " winner=" + winner + "\n"
        )


def verify_part2_ranked_quadratic_topK(neg_mode):
    sys.stdout.write("=== PART 2: PURE TYPE-II RANKED QUADRATIC MATRIX C_K NONNEGATIVITY ===\n")
    # Check exact rational entrywise nonnegativity:
    #   M*_{N,K} * c_K(a, b) >= w_a = N - a + 1
    # for ALL K in 2..12, ALL N in [K+1, 4*K*K + 4], ALL critical (a, b) with a in 1..min(K+2, N), b in {a, min(N,a+1), N}!
    # Work strictly in integers:
    #   M_anc = K * (N - K + 1)
    #   M_hd = floor((N+K)**2 / 4) / K  => multiply everything by K to stay integer!
    #   M_star_K = max(K * K * (N - K + 1), floor((N+K)**2 / 4))
    #   c_K(a, b) = min_{s in s_cands} (2*K + max(0, s-K-a+1) + max(0, s-K-b+1)) / (2*s)
    #   Check: M_star_K * (2*K + t1 + t2) >= 2 * s * K * (N - a + 1) for every s in s_cands!
    total_checked = 0
    K = 2
    while K <= 12:
        N_lim = 4 * K * K + 4
        if N_lim < 40:
            N_lim = 40
        N = K + 1
        while N <= N_lim:
            m_anc_K = K * K * (N - K + 1)
            m_hd_K = floor_half_sq(N + K)
            m_star_K = m_anc_K if m_anc_K >= m_hd_K else m_hd_K
            a_lim = K + 2
            if a_lim > N:
                a_lim = N
            a = 1
            while a <= a_lim:
                w_a = N - a + 1
                b_list = [a, a + 1 if a + 1 <= N else N, N]
                for b in b_list:
                    s1 = K
                    s2 = N
                    s3 = a + K - 1
                    if s3 > N:
                        s3 = N
                    s4 = b + K - 1
                    if s4 > N:
                        s4 = N
                    for s in [s1, s2, s3, s4]:
                        t1 = s - K - a + 1
                        if t1 < 0:
                            t1 = 0
                        t2 = s - K - b + 1
                        if t2 < 0:
                            t2 = 0
                        num = 2 * K + t1 + t2
                        lhs = m_star_K * num
                        rhs = 2 * s * K * w_a
                        if neg_mode == 2 and K == 2 and N == 8 and a == 1 and b == 8 and s == 8:
                            # Negative control 2: falsely replace M* by M_hd alone at N=8, K=2
                            lhs_bad = m_hd_K * num
                            if not (lhs_bad >= rhs):
                                die_check("NEG2_CAUGHT: M_hd alone fails entrywise nonnegativity at N=8, K=2")
                        if lhs < rhs:
                            die_check("C_K negative entry at K=" + str(K) + " N=" + str(N))
                        total_checked = total_checked + 1
                a = a + 1
            N = N + 1
        K = K + 1
    sys.stdout.write("RANKED_QUADRATIC_ENTRIES_VERIFIED=" + str(total_checked) + "\n")

    # Also verify disjoint-support Type-I + Type-II Cauchy-Schwarz split never beats min(Anchor, Half-Dead)
    # across K in {2, 3, 4, 8} and representative N!
    split_checks = 0
    for K, N_vals in [(2, [4, 8, 10, 16]), (3, [6, 12, 27, 36]), (4, [8, 20, 52, 64]), (8, [16, 64, 232, 256])]:
        for N in N_vals:
            m_star_K = K * K * (N - K + 1)
            m_hd_K = floor_half_sq(N + K)
            if m_hd_K > m_star_K:
                m_star_K = m_hd_K
            N1 = K
            while N1 <= N - K:
                rem = N - N1
                m2 = K
                while m2 <= rem:
                    d = rem - m2
                    # Combined denominator * K = K*K*(N1 - K + 1) + m2*(d + K)
                    comb_K = K * K * (N1 - K + 1) + m2 * (d + K)
                    if comb_K > m_star_K:
                        die_check("Disjoint split exceeded M* at K=" + str(K) + " N=" + str(N))
                    split_checks = split_checks + 1
                    m2 = m2 + 1
                N1 = N1 + 1
    sys.stdout.write("DISJOINT_SPLIT_EXHAUSTIVE_CHECKS=" + str(split_checks) + "\n")


def verify_part3_iid_minibatch_threshold(neg_mode):
    sys.stdout.write("=== PART 3: EXACT SHARP IID MINIBATCH COLLAPSE THRESHOLD T*(N) ===\n")
    # Verify exact asymmetric 2-active + (N-2)-dead load (0,...,0,x*,1-x*) for all (N, T)
    # Exact optimal loss: L*(N, T) = 1 - (T*(N-1) - N)**2 / (4*T*(T-1)*N*(N-1))
    # Verify exact collapse iff T*(N-1) > N!
    cases = [
        (2, 1), (2, 2), (2, 3), (2, 4),
        (3, 1), (3, 2), (3, 3), (3, 4),
        (4, 1), (4, 2), (4, 3),
        (5, 2), (8, 2), (64, 2),
    ]
    for N, T in cases:
        collapse = 1 if (T * (N - 1) > N) else 0
        expected = 1 if ((N == 2 and T >= 3) or (N >= 3 and T >= 2)) else 0
        if collapse != expected:
            die_check("Collapse iff mismatch at N=" + str(N) + " T=" + str(T))
        if neg_mode == 3 and N == 3 and T == 2:
            # Negative control 3: falsely claim N=3, T=2 has L >= 1 (step-load illusion)
            if collapse == 1:
                die_check("NEG3_CAUGHT: N=3, T=2 strictly collapses to 47/48 < 1 via (0, 1/6, 5/6)")
        if collapse == 1:
            # Exact rational x* = B / (2*N*(T-1)) where B = T*(N-1) - N > 0
            B = T * (N - 1) - N
            # Verify 0 < x* <= 1/2: B <= N*(T-1) <=> T*N - T - N <= T*N - N <=> -T <= 0 (always true!)
            if not (0 < B and B <= N * (T - 1)):
                die_check("x* out of (0, 1/2]")
            # Verify exact deficit numerator/denominator: B*B / (4*T*(T-1)*N*(N-1))
            def_num = B * B
            def_den = 4 * T * (T - 1) * N * (N - 1)
            loss_e6 = 1000000 - idiv(def_num * 1000000 + def_den - 1, def_den)
            # Also verify exact direct evaluation at x* = B / D_x (D_x = 2*N*(T-1)):
            # Expert N-1 uses S of size N-1: ((T-1)*x* + D_x) / (T*(N-1)*D_x)
            # Expert N uses S of size N: 1/N
            # Verify direct numerator matches 1 - def_num/def_den!
            dx = 2 * N * (T - 1)
            # Direct: L = N * [ B/(dx) * ((T-1)*B + dx)/(T*(N-1)*dx) + (dx - B)/(N*dx) ]
            # Multiply both sides by 4*T*(T-1)*N*(N-1) = 2*T*(N-1)*dx:
            # Wait: common denom = T*(N-1)*dx*dx = 2*N*(T-1)*T*(N-1)*dx
            lhs_dir = N * B * ((T - 1) * B + dx) + (dx - B) * T * (N - 1) * dx
            rhs_dir = T * (N - 1) * dx * dx - N * (T - 1) * B * B
            if lhs_dir != rhs_dir:
                die_check("Direct IID loss evaluation mismatch")
            sys.stdout.write(
                "IID_COLLAPSE N=" + str(N) + " T=" + str(T)
                + " def=" + str(def_num) + "/" + str(def_den)
                + " loss_e6=" + str(loss_e6) + "\n"
            )
        else:
            sys.stdout.write("IID_NO_COLLAPSE N=" + str(N) + " T=" + str(T) + " min_loss=1\n")


def verify_part4_remedy_impossibility(neg_mode):
    sys.stdout.write("=== PART 4: CROSS-MONOMIAL AND SOFT-L2 REMEDY IMPOSSIBILITY ===\n")
    # 1. Soft-L2 convex blend L_lam = (1-lam)*L_sw + lam*N*sum(P_i**2)
    #    Test N in {3, 4, 8, 64} and lam in {1/2, 4/5, 9/10, 99/100}
    for N in [3, 4, 8, 64]:
        for ln, ld in [(1, 2), (4, 5), (9, 10), (99, 100)]:
            # Exact delta* = (ld - ln) / (2 * ln * (N - 1))
            # Check feasibility: delta* <= (N - 2) / (2 * (N - 1))  <=>  ld - ln <= ln * (N - 2)  <=>  ld <= ln * (N - 1)
            if not (ld <= ln * (N - 1)):
                die_check("Soft-L2 delta* feasibility failed")
            # Exact deficit = (1 - lam)**2 / (4 * lam * (N - 1)) = (ld - ln)**2 / (4 * ln * ld * (N - 1))
            def_num = (ld - ln) * (ld - ln)
            def_den = 4 * ln * ld * (N - 1)
            if neg_mode == 4 and N == 64 and ln == 99 and ld == 100:
                # Negative control 4: falsely claim lam = 99/100 eliminates sub-unit loss
                if def_num > 0:
                    die_check("NEG4_CAUGHT: Soft-L2 blend at lam=99/100 still drops strictly below 1")
            if not (def_num > 0 and def_den > 0):
                die_check("Soft-L2 deficit nonpositive")
            def_e9 = idiv(def_num * 1000000000, def_den)
            sys.stdout.write(
                "SOFT_L2_FAIL N=" + str(N) + " lam=" + str(ln) + "/" + str(ld)
                + " def_e9=" + str(def_e9) + "\n"
            )

    # 2. Cross-monomial collapse N**(a+b-1) * sum f_i**a * P_i**b on k = N/2 half-dead load
    #    Check ratio = (N / (k * (N - k + 1)))**b * (N / k)**(a - 1) -> Wait:
    #    k * (1/k)**a * (1 / (k*(N-k+1)))**b * N**(a+b-1) = (N / k)**(a+b-1) / (N - k + 1)**b
    #    At N = 2*h, k = h: = 2**(a+b-1) / (h + 1)**b -> strictly < 1 whenever (h + 1)**b > 2**(a+b-1)!
    #    Certify at (a=1, b=1), (a=2, b=1), (a=1, b=2), (a=2, b=2) for N = 64 (h = 32):
    h = 32
    for a, b in [(1, 1), (2, 1), (1, 2), (2, 2)]:
        num = 1
        i = 0
        while i < a + b - 1:
            num = num * 2
            i = i + 1
        den = 1
        i = 0
        while i < b:
            den = den * (h + 1)
            i = i + 1
        if not (num < den):
            die_check("Cross-monomial collapse failed")
        sys.stdout.write(
            "CROSS_MONOMIAL_COLLAPSE N=64 alpha=" + str(a) + " beta=" + str(b)
            + " val=" + str(num) + "/" + str(den) + "\n"
        )


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg_mode = 1
        elif sys.argv[2] == "2":
            neg_mode = 2
        elif sys.argv[2] == "3":
            neg_mode = 3
        elif sys.argv[2] == "4":
            neg_mode = 4
        else:
            sys.stderr.write("INVALID_ARGS\n"); sys.exit(2)
    elif len(sys.argv) != 1:
        sys.stderr.write("INVALID_ARGS\n"); sys.exit(2)

    verify_part1_topk_dichotomy(neg_mode)
    verify_part2_ranked_quadratic_topK(neg_mode)
    verify_part3_iid_minibatch_threshold(neg_mode)
    verify_part4_remedy_impossibility(neg_mode)
    sys.stdout.write("ALL_CHECKS_PASSED_SWITCH_TOPK_V1_0_0\n")


if __name__ == "__main__":
    main()
