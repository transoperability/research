"""Pure-integer, read-only verifier for the Odd-Locality Sum-Free Third-Moment
Barrier and Quadratic Majorant Certificates for Binary Linear Fixed-Point Codes.

Usage:
  python3 -I -S -B -W error verification/verify_sum_free_third_moment.py
  python3 -I -S -B -W error verification/verify_sum_free_third_moment.py --negative {1|2|3|4}

Verifies:
1. Odd-locality sum-freeness (T_3(U_w) = 0) and exact third-moment identity
   sum_{x != 0} a_x^3 = t^2 (t + 3) 2^(r - 3) on explicit binary linear codes:
   - Fano [7, 3, 4] (w = 3, r = 4, t = 7),
   - Sample [12, 6, >= 3] (w = 3, r = 6, t = 6),
   - Sharp [12, 6, >= 3] witness (w = 3, r = 6, t = 8),
   - Sample [9, 3, >= 3] (w = 5, r = 6, t = 20),
   - Sharp r = 4 attainment witnesses for w = 5 (n = 8, 9) and w = 7 (n = 13).
2. Exact algebraic identity for scaled variance V_tilde = n m V_tot
   = t (n m 2^(r-2) - D_w(n, r) t) across all tested (w, r, n, t).
3. Analytic exclusion of [12, 6, >= 3] from L_3 via the third-moment barrier:
   A_3(C^perp) <= 9 < 12 (excluding t = 10, 11, 12 via n m V_tilde^3 < G_tilde^2).
4. Discrete quadratic majorant certificates sharpening [12, 6, >= 3] to the
   sharp bound A_3(C^perp) <= 8, excluding [14, 7, >= 3] via A_3(C^perp) <= 12 < 14,
   and tightening [16, 8, >= 3] to A_3(C^perp) <= 20 (t = 21..24).
5. Capped second-moment (with odd-coset ceiling 2^(r-1)) vs third-moment tail
   exclusion thresholds n_0^(2,cap) -> n_0^(3) and half-rate [2r, r, >= 3] bounds
   for odd localities w = 3, 5, 7 and redundancies r = 4..10 (34 strict, 8 ties).
6. Universal L_3 exclusion certificates for all [n, k, >= 3] codes with k >= n/2
   (18 pairs via Theorem 2.4 for n <= 13 or n = 15, plus [14, 7, >= 3] via
   Proposition 3.4, giving all 19 pairs for 4 <= n <= 15) and k > n/2 (20 pairs
   for 4 <= n <= 16).
"""

import sys


def check(cond, label):
    if not cond:
        sys.stderr.write("VERIFICATION FAILED: " + label + "\n")
        sys.exit(1)


def popcount(x):
    c = 0
    v = x
    while v:
        v &= v - 1
        c += 1
    return c


def gf2_rank(cols):
    """Exact rank over F_2 using integer XOR Gaussian elimination."""
    basis = []
    for v in cols:
        x = v
        for b in basis:
            xb = x ^ b
            if xb < x:
                x = xb
        if x != 0:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def eval_barriers(r, n, w, t):
    """Return (V_tilde, G_tilde, pass_2nd, pass_3rd) using pure integers."""
    two_rm3 = 1 << (r - 3)
    two_rm2 = 1 << (r - 2)
    two_rm1 = 1 << (r - 1)
    N = (1 << r) - 1
    m = N - n
    D = two_rm2 * n * (n - (4 * w - 1)) + w * w * N

    v_direct = (
        n * m * t * (t + 1) * two_rm2
        - m * (w * t) * (w * t)
        - n * ((two_rm1 - w) * t) * ((two_rm1 - w) * t)
    )
    v_factored = t * (n * m * two_rm2 - D * t)
    check(v_direct == v_factored, "V_tilde algebraic identity")

    if v_factored < 0 or t > two_rm1:
        return (v_factored, 0, False, False)

    wt = w * t
    comp_wt = (two_rm1 - w) * t
    m_s = wt * m
    m_bar = comp_wt * n
    m_max = m_s if m_s >= m_bar else m_bar

    lhs_scaled = n * n * m * m * t * t * (t + 3) * two_rm3
    rhs_mean = m * m * wt * wt * wt + n * n * comp_wt * comp_wt * comp_wt
    rhs_var = 3 * m_max * v_factored
    g_tilde = lhs_scaled - rhs_mean - rhs_var

    if g_tilde > 0 and n * m * v_factored * v_factored * v_factored < g_tilde * g_tilde:
        return (v_factored, g_tilde, True, False)
    return (v_factored, g_tilde, True, True)


def max_admissible_t_capped(r, n, w):
    """Return (t_max_2_cap, t_max_3) capped by the odd-coset ceiling 2^(r-1)."""
    two_rm2 = 1 << (r - 2)
    two_rm1 = 1 << (r - 1)
    N = (1 << r) - 1
    D = two_rm2 * n * (n - (4 * w - 1)) + w * w * N
    check(D > 0, "Positive denominator D_w(n,r) required")
    t_max_2 = 0
    t_max_3 = 0
    t = 1
    while t <= two_rm1:
        v_tilde, g_tilde, p2, p3 = eval_barriers(r, n, w, t)
        if not p2:
            break
        t_max_2 = t
        if p3:
            t_max_3 = t
        t += 1
    return (t_max_2, t_max_3)


def verify_explicit_code(name, r, cols, w):
    """Directly compute U_w, T_3(U_w), a_x, sum a_x^2, sum a_x^3 and check barriers."""
    n = len(cols)
    N = (1 << r) - 1
    m = N - n
    check(len(set(cols)) == n and 0 not in cols, name + " distinct nonzero columns")
    check(gf2_rank(cols) == r, name + " full rank r")

    u_list = []
    for u in range(1, 1 << r):
        wt = 0
        for c in cols:
            if popcount(u & c) & 1:
                wt += 1
        if wt == w:
            u_list.append(u)
    t = len(u_list)

    u_set = set(u_list)
    triples = 0
    for u1 in u_list:
        for u2 in u_list:
            if (u1 ^ u2) in u_set:
                triples += 1
    check(triples == 0, name + " odd-locality sum-free T_3=0")

    sum_a2 = 0
    sum_a3 = 0
    sum_S = 0
    sum_Sbar = 0
    col_set = set(cols)
    for x in range(1, 1 << r):
        ax = 0
        for u in u_list:
            if popcount(u & x) & 1:
                ax += 1
        sum_a2 += ax * ax
        sum_a3 += ax * ax * ax
        if x in col_set:
            sum_S += ax
        else:
            sum_Sbar += ax

    check(sum_S == w * t, name + " sum over S")
    check(sum_Sbar == ((1 << (r - 1)) - w) * t, name + " sum over Sbar")
    check(sum_a2 == t * (t + 1) * (1 << (r - 2)), name + " Parseval 2nd moment")
    check(sum_a3 == t * t * (t + 3) * (1 << (r - 3)), name + " Sum-free 3rd moment")

    if t >= 1 and m >= 1:
        v_tilde, g_tilde, p2, p3 = eval_barriers(r, n, w, t)
        check(p2 and p3, name + " satisfies 2nd and 3rd moment barriers")
    return (t, sum_a2, sum_a3, u_list)


def verify_majorant_cert(label, r, n, w, t, alpha_S, alpha_B, beta_S, beta_B, A, exp_bound, exp_exact):
    """Verify integer quadratic majorant certificate on v in {0, ..., t}."""
    N = (1 << r) - 1
    m = N - n
    for v in range(t + 1):
        v3 = v * v * v
        rhs_S = alpha_S + beta_S * v + A * v * v
        rhs_B = alpha_B + beta_B * v + A * v * v
        check(v3 <= rhs_S, label + " S-majorant violated at v=" + str(v))
        check(v3 <= rhs_B, label + " Sbar-majorant violated at v=" + str(v))
    bound = (
        alpha_S * n
        + alpha_B * m
        + beta_S * w * t
        + beta_B * ((1 << (r - 1)) - w) * t
        + A * t * (t + 1) * (1 << (r - 2))
    )
    exact = t * t * (t + 3) * (1 << (r - 3))
    check(bound == exp_bound, label + " majorant bound value")
    check(exact == exp_exact, label + " exact 3rd moment value")
    check(bound < exact, label + " strict exclusion bound < exact")
    return (bound, exact)


def parse_args(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 3 and argv[1] == "--negative" and argv[2] in ("1", "2", "3", "4"):
        return int(argv[2])
    sys.stderr.write("Usage: verify_sum_free_third_moment.py [--negative {1|2|3|4}]\n")
    sys.exit(2)


def main():
    neg = parse_args(sys.argv)
    print("=== Sum-Free Third-Moment Barrier & Majorant Verifier ===")

    # 1. Explicit code checks
    fano_cols = [1, 2, 4, 8, 11, 13, 14]
    t_fano, s2_fano, s3_fano, _ = verify_explicit_code("Fano [7,3,4]", 4, fano_cols, 3)
    exp_s3_fano = 981 if neg == 2 else 980
    check(t_fano == 7 and s2_fano == 224 and s3_fano == exp_s3_fano, "Fano [7,3,4] exact moments")
    print("EXPLICIT_FANO_7_3_4: r=4 n=7 w=3 t=7 sum_a2=224 sum_a3=980 PASS")

    c12_cols = [1, 2, 4, 8, 16, 32, 3, 6, 12, 24, 48, 33]
    t_c12, s2_c12, s3_c12, _ = verify_explicit_code("Sample [12,6,>=3]", 6, c12_cols, 3)
    check(t_c12 == 6 and t_c12 <= 8, "Sample [12,6,>=3] satisfies A_3 = 6 <= 8")
    print("EXPLICIT_SAMPLE_12_6: r=6 n=12 w=3 t=" + str(t_c12) + " sum_a2=" + str(s2_c12) + " sum_a3=" + str(s3_c12) + " PASS")

    c12_sharp = [1, 2, 3, 7, 20, 21, 23, 31, 40, 47, 48, 55]
    t_c12s, s2_c12s, s3_c12s, u_c12s = verify_explicit_code("Sharp [12,6,>=3]", 6, c12_sharp, 3)
    check(t_c12s == 8 and u_c12s == [3, 5, 8, 20, 40, 52, 56, 62], "Sharp [12,6,>=3] attains A_3 = 8")
    print("EXPLICIT_SHARP_12_6: r=6 n=12 w=3 t=8 sum_a2=" + str(s2_c12s) + " sum_a3=" + str(s3_c12s) + " PASS")

    c9_cols = [1, 2, 4, 8, 16, 32, 7, 56, 63]
    t_c9, s2_c9, s3_c9, _ = verify_explicit_code("Sample [9,3,>=3] w=5", 6, c9_cols, 5)
    check(t_c9 == 20, "Sample [9,3,>=3] w=5 attains t=20")
    print("EXPLICIT_SAMPLE_9_3_W5: r=6 n=9 w=5 t=" + str(t_c9) + " sum_a2=" + str(s2_c9) + " sum_a3=" + str(s3_c9) + " PASS")

    # Sharp r=4 attainment witnesses
    t_r4_w5_n8, _, _, _ = verify_explicit_code("r=4 w=5 n=8", 4, [1, 2, 3, 4, 5, 6, 7, 8], 5)
    t_r4_w5_n9, _, _, _ = verify_explicit_code("r=4 w=5 n=9", 4, [1, 2, 3, 4, 5, 6, 7, 8, 9], 5)
    t_r4_w7_n13, _, _, _ = verify_explicit_code("r=4 w=7 n=13", 4, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 7)
    check(t_r4_w5_n8 == 7 and t_r4_w5_n9 == 8 and t_r4_w7_n13 == 8, "r=4 attainment witnesses")
    print("EXPLICIT_R4_ATTAINMENT: w5_n8=7 w5_n9=8 w7_n13=8 PASS")

    # 2. Analytic exclusion of [12, 6, >= 3] from L_3 via Theorem 2.4
    t2_12, t3_12 = max_admissible_t_capped(6, 12, 3)
    exp_t3_12 = 10 if neg == 1 else 9
    check(t2_12 == 12 and t3_12 == exp_t3_12, "[12,6,>=3] exact bounds t2=12, t3=9")
    print("EXCLUSION_12_6_3: r=6 n=12 w=3 t_max_2=12 t_max_3=9 EXCLUDED_FROM_L3")
    for t_val in (9, 10, 11, 12):
        vt, gt, p2, p3 = eval_barriers(6, 12, 3, t_val)
        lhs_sq = 12 * 51 * vt * vt * vt
        rhs_sq = gt * gt
        status = "PASS" if p3 else "EXCLUDED"
        if t_val == 9:
            check(p3, "t=9 passes 3rd moment")
        else:
            check((not p3) and gt > 0 and lhs_sq < rhs_sq, "t=" + str(t_val) + " excluded by 3rd moment")
        print(
            "  DETAIL_12_6 t=" + str(t_val)
            + " V_tilde=" + str(vt)
            + " G_tilde=" + str(gt)
            + " nmV3=" + str(lhs_sq)
            + " G2=" + str(rhs_sq)
            + " status=" + status
        )

    # 3. Discrete quadratic majorant certificates (Proposition 3.4)
    aS_14_13 = 125 if neg == 4 else 126
    majorant_specs = (
        ("MAJORANT_12_6_t9", 6, 12, 3, 9, 78, 180, -71, -101, 18, 7758, 7776),
        ("MAJORANT_14_7_t13", 7, 14, 3, 13, aS_14_13, 546, -111, -211, 26, 43234, 43264),
        ("MAJORANT_14_7_t14", 7, 14, 3, 14, 144, 784, -126, -266, 29, 53032, 53312),
        ("MAJORANT_14_7_t15", 7, 14, 3, 15, 276, 840, -173, -281, 30, 64284, 64800),
        ("MAJORANT_16_8_t21", 8, 16, 3, 21, 420, 2310, -257, -551, 42, 338100, 338688),
        ("MAJORANT_16_8_t22", 8, 16, 3, 22, 720, 2904, -344, -638, 45, 385652, 387200),
        ("MAJORANT_16_8_t23", 8, 16, 3, 23, 740, 3036, -353, -661, 46, 437800, 440128),
        ("MAJORANT_16_8_t24", 8, 16, 3, 24, 800, 3744, -380, -756, 49, 493856, 497664),
    )
    for label, r, n, w, t, aS, aB, bS, bB, A, exp_b, exp_e in majorant_specs:
        b_val, e_val = verify_majorant_cert(label, r, n, w, t, aS, aB, bS, bB, A, exp_b, exp_e)
        print("  " + label + ": bound=" + str(b_val) + " < exact=" + str(e_val) + " EXCLUDED")
    print("MAJORANT_SHARP_12_6: A_3<=8 (attained) PASS")
    print("MAJORANT_EXCLUSION_14_7: A_3<=12 < 14 EXCLUDED_FROM_L3")
    print("MAJORANT_TIGHTEN_16_8: A_3<=20 PASS")

    # 4. Capped second-moment (odd-coset ceiling 2^(r-1)) vs third-moment table
    w3_n0_r4 = (8, 7) if neg == 3 else (8, 8)
    expected_w3_n0 = {4: w3_n0_r4, 5: (10, 10), 6: (13, 12), 7: (16, 15), 8: (21, 19), 9: (28, 25), 10: (37, 34)}
    expected_w3_hr = {4: (5, 5), 5: (8, 6), 6: (12, 9), 7: (20, 15), 8: (33, 24), 9: (54, 40), 10: (92, 68)}
    expected_w5_n0 = {4: (9, 5), 5: (13, 13), 6: (16, 15), 7: (20, 19), 8: (25, 23), 9: (32, 29), 10: (41, 38)}
    expected_w5_hr = {4: (8, 7), 5: (16, 16), 6: (32, 26), 7: (54, 36), 8: (74, 52), 9: (108, 78), 10: (167, 122)}
    expected_w7_n0 = {4: (7, 7), 5: (17, 16), 6: (20, 19), 7: (24, 22), 8: (29, 27), 9: (36, 33), 10: (45, 42)}
    expected_w7_hr = {4: (1, 1), 5: (10, 9), 6: (32, 31), 7: (64, 64), 8: (128, 112), 9: (256, 168), 10: (359, 245)}

    strict_cells = 0
    tied_cells = 0
    for w, exp_n0, exp_hr in (
        (3, expected_w3_n0, expected_w3_hr),
        (5, expected_w5_n0, expected_w5_hr),
        (7, expected_w7_n0, expected_w7_hr),
    ):
        print("LOCALITY w=" + str(w) + ":")
        for r in range(4, 11):
            N = (1 << r) - 1
            two_rm2 = 1 << (r - 2)
            n_min = w if w >= r + 1 else r + 1
            n0_2 = N
            n0_3 = N
            for n in range(N - 1, n_min - 1, -1):
                D = two_rm2 * n * (n - (4 * w - 1)) + w * w * N
                if D > 0:
                    tm2, tm3 = max_admissible_t_capped(r, n, w)
                    if tm2 < n and n0_2 == n + 1:
                        n0_2 = n
                    if tm3 < n and n0_3 == n + 1:
                        n0_3 = n
                else:
                    break
            n_hr = 2 * r
            hr2, hr3 = max_admissible_t_capped(r, n_hr, w)
            check((n0_2, n0_3) == exp_n0[r], "w=" + str(w) + " n0 mismatch r=" + str(r))
            check((hr2, hr3) == exp_hr[r], "w=" + str(w) + " hr mismatch r=" + str(r))
            if n0_3 < n0_2:
                strict_cells += 1
            else:
                tied_cells += 1
            if hr3 < hr2:
                strict_cells += 1
            else:
                tied_cells += 1
            print(
                "  r=" + str(r)
                + " n0_2cap=" + str(n0_2)
                + " n0_3=" + str(n0_3)
                + " hr_n=" + str(n_hr)
                + " hr_t2cap=" + str(hr2)
                + " hr_t3=" + str(hr3)
            )
    check(strict_cells == 34 and tied_cells == 8, "Table 2 strict/tie counts (34/8)")
    print("TABLE2_SUMMARY: strict_tightened=34 tied=8 total=42 PASS")

    # 5. Universal half-rate and above-half-rate L_3 exclusions
    tm2_r3_n6, tm3_r3_n6 = max_admissible_t_capped(3, 6, 3)
    check(tm3_r3_n6 == 4 and tm3_r3_n6 < 6, "r=3 n=6 excluded")
    print("LOW_REDUNDANCY_R3: n=6 tm3=" + str(tm3_r3_n6) + " n=7 Hamming A_3=0 PASS")

    half_rate_thm24 = 0
    above_half_thm24 = 0
    for n in range(4, 17):
        for r in range(3, n):
            if n > (1 << r) - 1:
                continue
            k = n - r
            is_half_or_above = (2 * k >= n)
            is_strictly_above = (2 * k > n)
            if not is_half_or_above:
                continue
            if n == (1 << r) - 1:
                excluded = True
            else:
                two_rm2 = 1 << (r - 2)
                N = (1 << r) - 1
                D = two_rm2 * n * (n - 11) + 9 * N
                check(D > 0, "D_3(n,r) > 0 for non-Hamming pair n=" + str(n) + " r=" + str(r))
                tm2, tm3 = max_admissible_t_capped(r, n, 3)
                excluded = (tm3 < n)
            if n <= 13 or n == 15:
                check(excluded, "k>=n/2 exclusion failed for n=" + str(n) + " r=" + str(r))
                half_rate_thm24 += 1
            if is_strictly_above:
                check(excluded, "k>n/2 exclusion failed for n=" + str(n) + " r=" + str(r))
                above_half_thm24 += 1
            if n == 14 and r == 7:
                tm2_14, tm3_14 = max_admissible_t_capped(7, 14, 3)
                check(tm2_14 == 20 and tm3_14 == 15, "[14,7,>=3] barrier bounds t2=20 t3=15")
                print("BARRIER_14_7: r=7 n=14 w=3 t_max_2=20 t_max_3=15 (closed to <=12 by majorant)")

    check(half_rate_thm24 == 18 and above_half_thm24 == 20, "Universal L_3 pair counts (18 and 20)")
    print(
        "UNIVERSAL_L3_EXCLUSIONS: thm24_half_or_above=18 with_majorant_4_to_15=19"
        + " strictly_above_4_to_16=20 PASS"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
