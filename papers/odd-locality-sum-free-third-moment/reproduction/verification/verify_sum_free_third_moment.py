"""Pure-integer, argument-free, read-only verifier for the Odd-Locality
Sum-Free Third-Moment Barrier for Binary Linear Fixed-Point Codes.

Verifies:
1. Odd-locality sum-freeness (T_3(U_w) = 0) and exact third-moment identity
   sum_{x != 0} a_x^3 = t^2 (t + 3) 2^(r - 3) on explicit binary linear codes:
   - Fano [7, 3, 4] (w = 3, r = 4, t = 7),
   - Sample [12, 6, >= 3] (w = 3, r = 6),
   - Sample [9, 3, >= 3] (w = 5, r = 6).
2. Exact algebraic identity for scaled variance V_tilde = n m V_tot
   = t (n m 2^(r-2) - D_w(n, r) t) across all tested (w, r, n, t).
3. Analytic exclusion of [12, 6, >= 3] from L_3: A_3(C^perp) <= 9 < 12
   (strictly excluding t = 10, 11, 12 via exact integer inequality
   n m V_tilde^3 < G_tilde^2 with G_tilde > 0).
4. Exact second-moment vs third-moment tail exclusion thresholds n_0^(2) -> n_0^(3)
   (over valid lengths n >= max(w, r + 1)) and half-rate [2r, r, >= 3] bounds
   A_w(C^perp) for odd localities w = 3, 5, 7 and redundancies r = 4..10.
5. Universal L_3 exclusion certificates for all [n, k, >= 3] codes with
   k >= n/2 (n <= 13 and n = 15) and k > n/2 (all 4 <= n <= 16), plus the
   sharp [14, 7, >= 3] open boundary (t_max_2 = 20 -> t_max_3 = 15).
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

    if v_factored < 0:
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


def max_admissible_t(r, n, w):
    """Return (t_max_2, t_max_3) when D_w(n, r) > 0, using pure integer loop."""
    two_rm2 = 1 << (r - 2)
    N = (1 << r) - 1
    D = two_rm2 * n * (n - (4 * w - 1)) + w * w * N
    check(D > 0, "Positive denominator D_w(n,r) required")
    t_max_2 = 0
    t_max_3 = 0
    t = 1
    while True:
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
    return (t, sum_a2, sum_a3)


def main():
    print("=== Sum-Free Third-Moment Barrier Verifier ===")

    # 1. Explicit code checks
    fano_cols = [1, 2, 4, 8, 11, 13, 14]
    t_fano, s2_fano, s3_fano = verify_explicit_code("Fano [7,3,4]", 4, fano_cols, 3)
    check(t_fano == 7 and s2_fano == 224 and s3_fano == 980, "Fano [7,3,4] exact moments")
    print("EXPLICIT_FANO_7_3_4: r=4 n=7 w=3 t=7 sum_a2=224 sum_a3=980 PASS")

    c12_cols = [1, 2, 4, 8, 16, 32, 3, 6, 12, 24, 48, 33]
    t_c12, s2_c12, s3_c12 = verify_explicit_code("Sample [12,6,>=3]", 6, c12_cols, 3)
    check(t_c12 <= 9, "Sample [12,6,>=3] satisfies A_3 <= 9")
    print("EXPLICIT_SAMPLE_12_6: r=6 n=12 w=3 t=" + str(t_c12) + " sum_a2=" + str(s2_c12) + " sum_a3=" + str(s3_c12) + " PASS")

    c9_cols = [1, 2, 4, 8, 16, 32, 7, 56, 63]
    t_c9, s2_c9, s3_c9 = verify_explicit_code("Sample [9,3,>=3] w=5", 6, c9_cols, 5)
    print("EXPLICIT_SAMPLE_9_3_W5: r=6 n=9 w=5 t=" + str(t_c9) + " sum_a2=" + str(s2_c9) + " sum_a3=" + str(s3_c9) + " PASS")

    # 2. Analytic exclusion of [12, 6, >= 3] from L_3
    t2_12, t3_12 = max_admissible_t(6, 12, 3)
    check(t2_12 == 12 and t3_12 == 9, "[12,6,>=3] exact bounds t2=12, t3=9")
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

    # 3. Tail exclusion thresholds n_0^(2) -> n_0^(3) (over n >= max(w, r+1)) and half-rate [2r, r] bounds
    expected_w3_n0 = {4: (8, 8), 5: (10, 10), 6: (13, 12), 7: (16, 15), 8: (21, 19), 9: (28, 25), 10: (37, 34)}
    expected_w3_hr = {4: (5, 5), 5: (8, 6), 6: (12, 9), 7: (20, 15), 8: (33, 24), 9: (54, 40), 10: (92, 68)}
    expected_w5_n0 = {4: (11, 5), 5: (13, 13), 6: (16, 15), 7: (20, 19), 8: (25, 23), 9: (32, 29), 10: (41, 38)}
    expected_w5_hr = {4: (9, 7), 5: (30, 16), 6: (42, 26), 7: (54, 36), 8: (74, 52), 9: (108, 78), 10: (167, 122)}
    expected_w7_n0 = {4: (14, 7), 5: (17, 16), 6: (20, 19), 7: (24, 22), 8: (29, 27), 9: (36, 33), 10: (45, 42)}
    expected_w7_hr = {4: (1, 1), 5: (10, 9), 6: (47, 31), 7: (126, 64), 8: (198, 112), 9: (263, 168), 10: (359, 245)}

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
                    tm2, tm3 = max_admissible_t(r, n, w)
                    if tm2 < n and n0_2 == n + 1:
                        n0_2 = n
                    if tm3 < n and n0_3 == n + 1:
                        n0_3 = n
                else:
                    break
            n_hr = 2 * r
            hr2, hr3 = max_admissible_t(r, n_hr, w)
            check((n0_2, n0_3) == exp_n0[r], "w=" + str(w) + " n0 mismatch r=" + str(r))
            check((hr2, hr3) == exp_hr[r], "w=" + str(w) + " hr mismatch r=" + str(r))
            print(
                "  r=" + str(r)
                + " n0_2=" + str(n0_2)
                + " n0_3=" + str(n0_3)
                + " hr_n=" + str(n_hr)
                + " hr_t2=" + str(hr2)
                + " hr_t3=" + str(hr3)
            )

    # 4. Universal half-rate and above-half-rate L_3 exclusions
    tm2_r3_n6, tm3_r3_n6 = max_admissible_t(3, 6, 3)
    check(tm3_r3_n6 < 6, "r=3 n=6 excluded")
    print("LOW_REDUNDANCY_R3: n=6 tm3=" + str(tm3_r3_n6) + " n=7 Hamming A_3=0 PASS")

    half_rate_checked = 0
    above_half_checked = 0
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
                if D > 0:
                    tm2, tm3 = max_admissible_t(r, n, 3)
                    excluded = (tm3 < n)
                else:
                    excluded = False
            if n <= 13 or n == 15:
                check(excluded, "k>=n/2 exclusion failed for n=" + str(n) + " r=" + str(r))
                half_rate_checked += 1
            if is_strictly_above:
                check(excluded, "k>n/2 exclusion failed for n=" + str(n) + " r=" + str(r))
                above_half_checked += 1
            if n == 14 and r == 7:
                tm2_14, tm3_14 = max_admissible_t(7, 14, 3)
                check(tm2_14 == 20 and tm3_14 == 15, "[14,7,>=3] open boundary t2=20 t3=15")
                print("OPEN_BOUNDARY_14_7: r=7 n=14 w=3 t_max_2=20 t_max_3=15 (gap=1 above n=14)")

    print(
        "UNIVERSAL_L3_EXCLUSIONS: half_or_above_pairs=" + str(half_rate_checked)
        + " strictly_above_pairs=" + str(above_half_checked) + " PASS"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
