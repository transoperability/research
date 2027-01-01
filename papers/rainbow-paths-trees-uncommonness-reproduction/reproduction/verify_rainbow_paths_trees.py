#!/usr/bin/env python3
"""
Exact Integer Verifier for Rainbow Paths and Degree-2-Rich Trees (Version 1.0.0)
Target: Pierfrancesco Dionigi and Giulio Zucal, arXiv:2612.51107v1
        Rainbow Commonness and Uncommonness of Paths (math.CO / math.PR, Dec 31, 2026)
"""

import sys


def ipow(base, n):
    res = 1
    b = base
    e = n
    while e > 0:
        if e % 2 == 1:
            res = res * b
        b = b * b
        e = e // 2
    return res


def fact(n):
    res = 1
    i = 2
    while i <= n:
        res = res * i
        i = i + 1
    return res


def fall(n, k):
    if k < 0 or k > n:
        return 0
    res = 1
    i = 0
    while i < k:
        res = res * (n - i)
        i = i + 1
    return res


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    i = 1
    while i <= k:
        num = num * (n - k + i)
        den = den * i
        i = i + 1
    return num // den


def twoblock_q_m_plus_1_ratio_gt(m):
    # Exact check of R_{P_{m+1}, m+1}(b = 1/m, c = 2) > U_{P_{m+1}, m+1}
    # LHS_num = (4 * sum_{r=1..m} (m-1)**(m+1-r) + (m-1) * sum_{r=1..m-1} (m-r)*((m-1)**(m+1-r) + (m-1)**r)) * (m+1)**m
    # RHS_den = 2 * (m+1) * m**(m+2) * (m-1)**(m-1)
    s1 = 0
    r = 1
    while r <= m:
        s1 = s1 + ipow(m - 1, m + 1 - r)
        r = r + 1
    s2 = 0
    r = 1
    while r <= m - 1:
        s2 = s2 + (m - r) * (ipow(m - 1, m + 1 - r) + ipow(m - 1, r))
        r = r + 1
    lhs = (4 * s1 + (m - 1) * s2) * ipow(m + 1, m)
    rhs = 2 * (m + 1) * ipow(m, m + 2) * ipow(m - 1, m - 1)
    return lhs, rhs


def single_term_g_check(m):
    # g(m) > 1 iff (m-1)**3 * (m+1)**m > 2 * m**(m+2) * (m+1)
    lhs = ipow(m - 1, 3) * ipow(m + 1, m)
    rhs = 2 * ipow(m, m + 2) * (m + 1)
    return lhs, rhs


def multisat_lb_check(m, q, k, pct):
    # Exact multi-satellite lower bound at b = 1/m, k satellites, 2k crossing colours, q-2k bulk colours.
    # R_LB = sum_{j=0..jmax} C(m-j, j) * fall(k, j) * (m-k)**(m+1-j) / m**(m+1) * 2**(-j) * fall(cb, m-2j) / cb**(m-2j)
    # Common denominator across j: D = m**(m+1) * 2**jmax * cb**m (where cb = q - 2k >= 1)
    cb = q - 2 * k
    jmax = k
    if (m - 1) // 2 < jmax:
        jmax = (m - 1) // 2
    num = 0
    j = 0
    while j <= jmax:
        intern = m - 2 * j
        if intern <= cb:
            ways = binom(m - j, j) * fall(k, j)
            term = ways * ipow(m - k, m + 1 - j) * ipow(2, jmax - j) * fall(cb, intern) * ipow(cb, 2 * j)
            num = num + term
        j = j + 1
    # Compare R_LB * 100 > pct * U where U = fall(q, m) / q**m
    # i.e. 100 * num * q**m > pct * fall(q, m) * m**(m+1) * 2**jmax * cb**m
    lhs = 100 * num * ipow(q, m)
    rhs = pct * fall(q, m) * ipow(m, m + 1) * ipow(2, jmax) * ipow(cb, m)
    return lhs, rhs


def degree2_tree_check(m, v2):
    # Exact single-visit lower bound for ANY tree T with m edges and v2 degree-2 vertices at q = m, c = 2, b = 1/m:
    # R_T >= v2 * (1/m) * (1 - 1/m)**m * (1/2) * (m-2)! / (m-2)**(m-2)
    # Compare against U = m! / m**m:
    # R_T > U iff v2 * (m-1)**m * m**(m-2) > 2 * m**m * (m-1) * (m-2)**(m-2)
    # Simplify: v2 * (m-1)**(m-1) > 2 * m**2 * (m-2)**(m-2)
    lhs = v2 * ipow(m - 1, m - 1)
    rhs = 2 * m * m * ipow(m - 2, m - 2)
    return lhs, rhs


def verify_hessian_exact(m, q):
    # Exact integer verification of first and second variations of R_{P_{m+1}, q}(U + eps * D)
    # on a 2-block graphon (masses 1/2, 1/2) with zero-sum symmetric perturbation:
    #   D_0 = [[1, 0], [0, -1]], D_1 = [[-1, 0], [0, 1]], D_c = 0 for c >= 2
    # Wait: let's make D non-colour-regular AND nonzero mean bar_Delta_0 != 0!
    #   D_0 = [[2, 1], [1, 0]] (degree g_0 = [3/2, 1/2], mean = 1 -> zero-sum with D_1 = -D_0!)
    #   D_1 = [[-2, -1], [-1, 0]] (degree g_1 = [-3/2, -1/2], mean = -1)
    #   D_c = 0 for c >= 2.
    # Scale by 2 so all entries and degrees are integers:
    #   masses = (1/2, 1/2), D0 = [[4, 2], [2, 0]], D1 = [[-4, -2], [-2, 0]]
    #   g0 = [3, 1], g1 = [-3, -1], mean0 = 2, mean1 = -2
    #   sum_i int g_i**2 = (9 + 1)/2 + (9 + 1)/2 = 10
    #   sum_i bar_D_i**2 = 4 + 4 = 8
    # Compute polynomial R(eps) = c0 + c1*eps + c2*eps**2 (modulo eps**3) EXACTLY by DP!
    # State: (mask_used_01 in {0,1,2,3}, u in {0,1}) -> [coeff_0, coeff_1, coeff_2] scaled by (2*q)**step!
    # Wait: even simpler, track ONLY whether colour 0 and colour 1 have been used (3-state: neither, 0 only, 1 only, both),
    # because all remaining q-2 colours have D_c = 0 and weight 1/q!
    # At each step (edge u -> v):
    #   - colour 0 (weight 1/q + eps * D0[u][v]): multiplies by (2 + 2*q*D0[u][v]*eps) in scale (2*q)!
    #     Wait: mass of v is 1/2, edge weight is (1/q + eps*D[u][v]), so product is (1 + q*D[u][v]*eps) / (2*q).
    #   - colour 1: (1 + q*D1[u][v]*eps) / (2*q)
    #   - any unused colour among remaining (q - 2 - rem_used): count * (1 / (2*q))
    d0 = [[4, 2], [2, 0]]
    d1 = [[-4, -2], [-2, 0]]
    # State: (used0 in {0,1}, used1 in {0,1}, used_other in 0..m, u in {0,1}) -> [a0, a1, a2]
    # Scale factor at step s is 2 * (2*q)**s (extra 2 from initial mass 1/2)
    dp = {}
    dp[(0, 0, 0, 0)] = [1, 0, 0]
    dp[(0, 0, 0, 1)] = [1, 0, 0]
    step = 0
    while step < m:
        ndp = {}
        for key, poly in dp.items():
            u0, u1, uo, u = key
            v = 0
            while v < 2:
                # Option A: colour 0
                if u0 == 0:
                    w1 = q * d0[u][v]
                    nk = (1, u1, uo, v)
                    cur = ndp.get(nk)
                    if cur is None:
                        cur = [0, 0, 0]
                        ndp[nk] = cur
                    cur[0] = cur[0] + poly[0]
                    cur[1] = cur[1] + poly[1] + poly[0] * w1
                    cur[2] = cur[2] + poly[2] + poly[1] * w1
                # Option B: colour 1
                if u1 == 0:
                    w1 = q * d1[u][v]
                    nk = (u0, 1, uo, v)
                    cur = ndp.get(nk)
                    if cur is None:
                        cur = [0, 0, 0]
                        ndp[nk] = cur
                    cur[0] = cur[0] + poly[0]
                    cur[1] = cur[1] + poly[1] + poly[0] * w1
                    cur[2] = cur[2] + poly[2] + poly[1] * w1
                # Option C: any of the (q - 2 - uo) neutral colours
                avail = q - 2 - uo
                if avail > 0:
                    nk = (u0, u1, uo + 1, v)
                    cur = ndp.get(nk)
                    if cur is None:
                        cur = [0, 0, 0]
                        ndp[nk] = cur
                    cur[0] = cur[0] + poly[0] * avail
                    cur[1] = cur[1] + poly[1] * avail
                    cur[2] = cur[2] + poly[2] * avail
                v = v + 1
        dp = ndp
        step = step + 1
    tot0 = 0
    tot1 = 0
    tot2 = 0
    for poly in dp.values():
        tot0 = tot0 + poly[0]
        tot1 = tot1 + poly[1]
        tot2 = tot2 + poly[2]
    # Scale is S = 2 * (2*q)**m.
    # Exact c0 = tot0 / S == fall(q, m) / q**m  => tot0 == 2 * 2**m * fall(q, m)
    # Exact c1 = tot1 / S == 0
    # Exact second derivative d2R/deps2 = 2 * c2 = 2 * tot2 / S
    # Formula: -2 * fall(q - 2, m - 2) / q**(m - 2) * (N_adj * 10 + N_disj * 8)
    # Multiply both sides by S = 2 * 2**m * q**m:
    #   2 * tot2 == -2 * fall(q - 2, m - 2) * (N_adj * 10 + N_disj * 8) * 2 * 2**m * q**2
    #   => tot2 == -fall(q - 2, m - 2) * (N_adj * 10 + N_disj * 8) * 2 * 2**m * q**2
    n_adj = m - 1
    n_disj = binom(m - 1, 2)
    want0 = 2 * ipow(2, m) * fall(q, m)
    want2 = -fall(q - 2, m - 2) * (n_adj * 10 + n_disj * 8) * 2 * ipow(2, m) * q * q
    return tot0 == want0 and tot1 == 0 and tot2 == want2


def run_negative(mode):
    if mode == 1:
        lhs, rhs = twoblock_q_m_plus_1_ratio_gt(10)
        if lhs > rhs:
            sys.stderr.write("NEG_1_REJECTED: P_11 IS 11-rainbow uncommon (exact R > U)\n")
            return 1
        return 0
    if mode == 2:
        lhs, rhs = single_term_g_check(14)
        if lhs < rhs:
            sys.stderr.write("NEG_2_REJECTED: single-term g(14) < 1 (threshold starts at m=15)\n")
            return 1
        return 0
    if mode == 3:
        lhs, rhs = multisat_lb_check(30, 30, 3, 153)
        if lhs > rhs:
            sys.stderr.write("NEG_3_REJECTED: m=30 k=3 multi-satellite exceeds 1.53*U > (e/2)*U\n")
            return 1
        return 0
    if mode == 4:
        lhs, rhs = twoblock_q_m_plus_1_ratio_gt(9)
        if lhs < rhs:
            sys.stderr.write("NEG_4_REJECTED: m=9 q=10 two-block b=1/9 gives R < U\n")
            return 1
        return 0
    sys.stderr.write("UNKNOWN_NEGATIVE_MODE\n")
    return 1


def main():
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative" and args[1] in ("1", "2", "3", "4"):
        sys.exit(run_negative(int(args[1])))
    if len(args) != 0:
        sys.stderr.write("UNRECOGNIZED_CLI_ARGS\n")
        sys.exit(2)

    # 1. Exact q = m + 1 uncommonness for m = 10..25 (16 cases) + m = 9 below check
    qmp1_ok = 0
    m = 10
    while m <= 25:
        lhs, rhs = twoblock_q_m_plus_1_ratio_gt(m)
        if not (lhs > rhs):
            sys.stderr.write("FAIL_QMP1\n")
            sys.exit(1)
        qmp1_ok = qmp1_ok + 1
        m = m + 1
    l9, r9 = twoblock_q_m_plus_1_ratio_gt(9)
    if not (l9 < r9):
        sys.stderr.write("FAIL_M9_BOUNDARY\n")
        sys.exit(1)

    # 2. Single-term g(m) > 1 for m = 15..50 (36 cases) + strict monotonicity for m = 2..50
    g_ok = 0
    m = 15
    while m <= 50:
        lhs, rhs = single_term_g_check(m)
        if not (lhs > rhs):
            sys.stderr.write("FAIL_G_M\n")
            sys.exit(1)
        g_ok = g_ok + 1
        m = m + 1
    mono_ok = 0
    m = 2
    while m <= 50:
        if not (ipow(m - 1, 3) * (m + 1) * (m + 2) < ipow(m, 5)):
            sys.stderr.write("FAIL_PRE_MONO\n")
            sys.exit(1)
        if not (ipow(m + 1, 2 * m + 1) < ipow(m, m) * ipow(m + 2, m + 1)):
            sys.stderr.write("FAIL_EUL_MONO\n")
            sys.exit(1)
        mono_ok = mono_ok + 1
        m = m + 1

    # 3. Multi-satellite exponential gain checks (exact integer arithmetic!)
    ms_cases = [
        (10, 10, 1, 103),
        (20, 20, 2, 126),
        (30, 30, 3, 153),
        (40, 40, 4, 186),
        (50, 50, 6, 229),
        (20, 22, 1, 100),
        (40, 44, 2, 109),
        (60, 66, 3, 118),
        (40, 46, 1, 101),
        (80, 92, 2, 106),
        (120, 144, 1, 100),
    ]
    ms_ok = 0
    for m_v, q_v, k_v, pct_v in ms_cases:
        lhs, rhs = multisat_lb_check(m_v, q_v, k_v, pct_v)
        if not (lhs > rhs):
            sys.stderr.write("FAIL_MULTISAT\n")
            sys.exit(1)
        ms_ok = ms_ok + 1

    # 4. Degree-2-rich trees (v2 = ceil(4m/5)) at q = m for m = 16..35 (20 cases)
    tree_ok = 0
    m = 16
    while m <= 35:
        v2 = (4 * m + 4) // 5
        lhs, rhs = degree2_tree_check(m, v2)
        if not (lhs > rhs):
            sys.stderr.write("FAIL_TREE_D2\n")
            sys.exit(1)
        tree_ok = tree_ok + 1
        m = m + 1

    # 5. Exact all-forest second-variation Hessian identity on P_4, P_5, P_6 across q = m..m+3
    hess_ok = 0
    for m_v in [3, 4, 5]:
        q_v = m_v
        while q_v <= m_v + 3:
            if not verify_hessian_exact(m_v, q_v):
                sys.stderr.write("FAIL_HESSIAN\n")
                sys.exit(1)
            hess_ok = hess_ok + 1
            q_v = q_v + 1

    # 6. Exact lambda_2 bracket check (via Mercator ln 2)
    l2_lo = 2 * ipow(10000, 2) * 1000000 + (1000000 - 693148) * ipow(12334, 2)
    r2_lo = 2 * 10000 * 12334 * 1000000
    l2_hi = 2 * ipow(10000, 2) * 1000000 + (1000000 - 693147) * ipow(12335, 2)
    r2_hi = 2 * 10000 * 12335 * 1000000
    if not (l2_lo > r2_lo and l2_hi < r2_hi):
        sys.stderr.write("FAIL_LAMBDA2\n")
        sys.exit(1)

    print("RAINBOW_PATHS_TREES_VERIFICATION_PASS")
    print("Q_M_PLUS_1_EXACT_M10_M25=%d/16" % qmp1_ok)
    print("SINGLE_TERM_G_M15_M50=%d/36" % g_ok)
    print("MONOTONICITY_M2_M50=%d/49" % mono_ok)
    print("MULTISATELLITE_GAIN=%d/11" % ms_ok)
    print("DEGREE2_RICH_TREES_M16_M35=%d/20" % tree_ok)
    print("EXACT_HESSIAN_FOREST_CASES=%d/12" % hess_ok)
    print("LAMBDA2_BRACKET=1.2334<lambda_2<1.2335")


if __name__ == "__main__":
    main()
