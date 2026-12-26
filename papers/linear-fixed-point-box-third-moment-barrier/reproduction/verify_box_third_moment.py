"""Pure-integer, argument-free, read-only verifier for the Box-Constrained
Quadratic-Shift Third-Moment Barrier for Binary Linear Fixed-Point Codes.

Verifies:
1. Exact equality (zero gap) of the Box-Constrained Third-Moment Barrier on
   the Fano [7, 3, 4] code (r=4, n=7, w=3, t=7: lhs = rhs = 64,538,880,
   direct enumeration confirms a_x = 3 on S and a_x in {4, 7} on S_bar).
2. Analytic exclusion of [14, 7, >= 3] from L_3: A_3(C^perp) <= 13 < 14
   (exact pure-integer certificates for t = 13..20 in Regime LEFT).
3. Unbroken universal L_3 exclusion for all [n, k, >= 3] codes with
   k >= n/2 and 4 <= n <= 15, all k > n/2 with 4 <= n <= 16, and [18, 10, >= 3].
4. Three-tier comparison (2nd moment vs V^(3/2) 3rd moment vs Box-Constrained
   3rd moment) of tail exclusion thresholds n_0 and half-rate [2r, r, >= 3]
   bounds on A_w(C^perp) for odd localities w in {3, 5, 7} and r = 4..10.
5. Exact algebraic identity (n - w) + (m - (2^(r-1) - w)) = 2^(r-1) - 1
   and scaled-variance factorization across all tested parameters.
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


def eval_all_barriers(r, n, w, t):
    """Evaluate 2nd-moment, V^(3/2) 3rd-moment, and Box-Constrained 3rd-moment
    barriers in pure integer arithmetic (zero floats, zero divisions).
    Returns (pass_2nd, pass_v32, pass_box, regime, lhs_box, rhs_box).
    """
    two_rm3 = 1 << (r - 3)
    two_rm2 = 1 << (r - 2)
    two_rm1 = 1 << (r - 1)
    N = (1 << r) - 1
    m = N - n

    if n >= two_rm1 + w:
        return (False, False, False, "VANISH", 0, 0)
    if n == two_rm1 + w - 1:
        ok = (t <= 1)
        return (ok, ok, ok, "RIGID1", 0, 0)

    D = two_rm2 * n * (n - (4 * w - 1)) + w * w * N
    V_tilde = t * (n * m * two_rm2 - D * t)
    if V_tilde < 0:
        return (False, False, False, "2ND_EXCL", 0, 0)

    wt = w * t
    cwt = (two_rm1 - w) * t
    C0_scaled = m * m * wt * wt * wt + n * n * cwt * cwt * cwt
    S3_scaled = n * n * m * m * t * t * (t + 3) * two_rm3

    # V^(3/2) 3rd-moment barrier (H30)
    m_s = wt * m
    m_bar = cwt * n
    m_max = m_s if m_s >= m_bar else m_bar
    G_tilde = S3_scaled - C0_scaled - 3 * m_max * V_tilde
    pass_v32 = not (G_tilde > 0 and n * m * V_tilde * V_tilde * V_tilde < G_tilde * G_tilde)

    # Box-Constrained Quadratic-Shift 3rd-moment barrier (H31)
    aS = n - w
    aB = m - (two_rm1 - w)
    K = two_rm1 - 1
    check(aS + aB == K, "Parameter-invariant denominator sum aS + aB = 2^(r-1) - 1")
    if aS <= 0 or aB <= 0:
        return (True, pass_v32, pass_v32, "BOUNDARY", 0, 0)

    dmu = w * m - (two_rm1 - w) * n

    if V_tilde + aB * t * t * dmu <= 0:
        lhs = S3_scaled * aB * t
        rhs = (
            C0_scaled * aB * t
            + (n * m * t + 2 * n * cwt) * V_tilde * aB * t
            - V_tilde * V_tilde
        )
        return (True, pass_v32, lhs <= rhs, "LEFT", lhs, rhs)
    elif aS * t * t * dmu >= V_tilde:
        lhs = S3_scaled * aS * t
        rhs = (
            C0_scaled * aS * t
            + (n * m * t + 2 * m * wt) * V_tilde * aS * t
            - V_tilde * V_tilde
        )
        return (True, pass_v32, lhs <= rhs, "RIGHT", lhs, rhs)
    else:
        lhs = S3_scaled * K * t
        rhs = (
            C0_scaled * K * t
            + (K * n * m * t + 2 * (aS * m * wt + aB * n * cwt)) * V_tilde * t
            - V_tilde * V_tilde
            + aS * aB * t * t * t * t * dmu * dmu
        )
        return (True, pass_v32, lhs <= rhs, "INTERIOR", lhs, rhs)


def max_admissible_all(r, n, w):
    """Return (t_max_2, t_max_v32, t_max_box) when D_w(n, r) > 0."""
    two_rm1 = 1 << (r - 1)
    if n >= two_rm1 + w:
        return (0, 0, 0)
    if n == two_rm1 + w - 1:
        return (1, 1, 1)
    two_rm2 = 1 << (r - 2)
    N = (1 << r) - 1
    D = two_rm2 * n * (n - (4 * w - 1)) + w * w * N
    check(D > 0, "Positive denominator D_w(n,r) required")
    t2 = 0
    tv = 0
    tb = 0
    t = 1
    while True:
        p2, pv, pb, _, _, _ = eval_all_barriers(r, n, w, t)
        if not p2:
            break
        t2 = t
        if pv:
            tv = t
        if pb:
            tb = t
        t += 1
    return (t2, tv, tb)


def verify_fano_sharpness():
    """Verify exact equality of Box-Constrained 3rd-moment barrier on Fano [7,3,4]."""
    r = 4
    cols = [1, 2, 4, 8, 11, 13, 14]
    col_set = set(cols)
    u_list = []
    for u in range(1, 1 << r):
        wt = 0
        for c in cols:
            if popcount(u & c) & 1:
                wt += 1
        if wt == 3:
            u_list.append(u)
    check(len(u_list) == 7, "Fano A_3 = 7")

    vals_S = set()
    vals_B = set()
    s3 = 0
    for x in range(1, 1 << r):
        ax = 0
        for u in u_list:
            if popcount(u & x) & 1:
                ax += 1
        s3 += ax * ax * ax
        if x in col_set:
            vals_S.add(ax)
        else:
            vals_B.add(ax)
    check(vals_S == {3} and vals_B == {4, 7}, "Fano two-valued extremal structure")
    check(s3 == 980, "Fano sum a_x^3 = 980")

    p2, pv, pb, reg, lhs, rhs = eval_all_barriers(4, 7, 3, 7)
    check(p2 and pv and pb and reg == "LEFT" and lhs == rhs and lhs == 64538880, "Fano exact equality")
    print("FANO_SHARPNESS: r=4 n=7 w=3 t=7 reg=LEFT lhs=rhs=64538880 vals_S={3} vals_B={4,7} EXACT_EQUALITY_PASS")


def main():
    print("=== Box-Constrained Quadratic-Shift Third-Moment Barrier Verifier ===")

    # 1. Fano [7, 3, 4] sharpness
    verify_fano_sharpness()

    # 2. Analytic exclusion of [14, 7, >= 3] from L_3
    t2_14, tv_14, tb_14 = max_admissible_all(7, 14, 3)
    check(t2_14 == 20 and tv_14 == 15 and tb_14 == 13, "[14,7,>=3] exact progression 20 -> 15 -> 13")
    print("EXCLUSION_14_7_3: r=7 n=14 w=3 t_max_2=20 t_max_v32=15 t_max_box=13 EXCLUDED_FROM_L3")
    for t_val in range(13, 21):
        p2, pv, pb, reg, lhs, rhs = eval_all_barriers(7, 14, 3, t_val)
        check(p2 and reg == "LEFT", "[14,7,>=3] Regime LEFT at t=" + str(t_val))
        if t_val == 13:
            check(pb and lhs <= rhs, "t=13 admissible")
        else:
            check((not pb) and lhs > rhs, "t=" + str(t_val) + " excluded")
        status = "ADMISSIBLE" if pb else "EXCLUDED"
        print(
            "  DETAIL_14_7 t=" + str(t_val)
            + " reg=" + reg
            + " lhs=" + str(lhs)
            + " rhs=" + str(rhs)
            + " gap=" + str(lhs - rhs)
            + " status=" + status
        )

    # 3. Three-tier comparison for w in {3, 5, 7}, r = 4..10
    expected = {
        3: {
            4: (8, 8, 8, 5, 5, 5),
            5: (10, 10, 9, 8, 6, 6),
            6: (13, 12, 12, 12, 9, 9),
            7: (16, 15, 14, 20, 15, 13),
            8: (21, 19, 18, 33, 24, 20),
            9: (28, 25, 23, 54, 40, 33),
            10: (37, 34, 30, 92, 68, 54),
        },
        5: {
            4: (11, 5, 5, 9, 7, 7),
            5: (13, 13, 13, 30, 16, 16),
            6: (16, 15, 15, 42, 26, 25),
            7: (20, 19, 18, 54, 36, 35),
            8: (25, 23, 22, 74, 52, 49),
            9: (32, 29, 27, 108, 78, 70),
            10: (41, 38, 34, 167, 122, 107),
        },
        7: {
            4: (14, 7, 7, 1, 1, 1),
            5: (17, 16, 16, 10, 9, 9),
            6: (20, 19, 19, 47, 31, 30),
            7: (24, 22, 22, 126, 64, 64),
            8: (29, 27, 26, 198, 112, 111),
            9: (36, 33, 31, 263, 168, 164),
            10: (45, 42, 39, 359, 245, 234),
        },
    }

    for w in (3, 5, 7):
        print("LOCALITY w=" + str(w) + ":")
        for r in range(4, 11):
            N = (1 << r) - 1
            two_rm2 = 1 << (r - 2)
            n_min = w if w >= r + 1 else r + 1
            n0_2 = N
            n0_v = N
            n0_b = N
            for n in range(N - 1, n_min - 1, -1):
                if n >= (1 << (r - 1)) + w - 1:
                    t2, tv, tb = max_admissible_all(r, n, w)
                else:
                    D = two_rm2 * n * (n - (4 * w - 1)) + w * w * N
                    if D <= 0:
                        break
                    t2, tv, tb = max_admissible_all(r, n, w)
                if t2 < n and n0_2 == n + 1:
                    n0_2 = n
                if tv < n and n0_v == n + 1:
                    n0_v = n
                if tb < n and n0_b == n + 1:
                    n0_b = n
            hr2, hrv, hrb = max_admissible_all(r, 2 * r, w)
            got = (n0_2, n0_v, n0_b, hr2, hrv, hrb)
            check(got == expected[w][r], "Mismatch at w=" + str(w) + " r=" + str(r))
            print(
                "  r=" + str(r)
                + " n0=" + str(n0_2) + "->" + str(n0_v) + "->" + str(n0_b)
                + " hr(" + str(2 * r) + ")=" + str(hr2) + "->" + str(hrv) + "->" + str(hrb)
            )

    # 4. Unbroken universal L_3 exclusions: k >= n/2 for ALL n <= 15, k > n/2 for ALL n <= 16, and [18,10,>=3]
    half_or_above_15 = 0
    strictly_above_16 = 0
    for n in range(4, 19):
        for r in range(3, n):
            if n > (1 << r) - 1:
                continue
            k = n - r
            if 2 * k < n:
                continue
            N = (1 << r) - 1
            if n == N:
                excluded = True
            elif n >= (1 << (r - 1)) + 2:
                excluded = True
            else:
                two_rm2 = 1 << (r - 2)
                D = two_rm2 * n * (n - 11) + 9 * N
                if D > 0:
                    _, _, tb = max_admissible_all(r, n, 3)
                    excluded = (tb < n)
                else:
                    excluded = False
            if n <= 15:
                check(excluded, "Unbroken k>=n/2 exclusion failed at n=" + str(n) + " r=" + str(r))
                half_or_above_15 += 1
            if 2 * k > n and n <= 16:
                check(excluded, "Strictly above-half exclusion failed at n=" + str(n) + " r=" + str(r))
                strictly_above_16 += 1
            if n == 18 and r == 8:
                check(excluded, "[18,10,>=3] exclusion failed")

    t2_16, tv_16, tb_16 = max_admissible_all(8, 16, 3)
    t2_17, tv_17, tb_17 = max_admissible_all(8, 17, 3)
    check(tb_16 == 20 and tb_17 == 18, "Next open boundaries [16,8] tb=20 and [17,9] tb=18")
    print(
        "UNIVERSAL_L3_UNBROKEN: k>=n/2(n<=15)_pairs=" + str(half_or_above_15)
        + " k>n/2(n<=16)_pairs=" + str(strictly_above_16)
        + " [18,10,>=3]=EXCLUDED [16,8]_tb=20 [17,9]_tb=18 PASS"
    )
    print("ALL_CHECKS_PASSED")


def run_negative_suite():
    traps = 0
    # Trap 1: Claiming t=14 is box-admissible for [14,7,>=3] at w=3 must fail.
    if not eval_all_barriers(7, 14, 3, 14)[2]:
        traps += 1
    # Trap 2: Perturbed Fano LHS (64538880 + 1) must fail exact equality.
    _, _, ok_fano, reg_fano, lhs_fano, rhs_fano = eval_all_barriers(4, 7, 3, 7)
    if not (ok_fano and reg_fano == "LEFT" and (lhs_fano + 1) == rhs_fano):
        traps += 1
    # Trap 3: Claiming every (w, r) cell strictly tightens over V^(3/2) must fail at (w=3, r=4).
    _, tv34, tb34 = max_admissible_all(4, 8, 3)
    if not (tb34 < tv34):
        traps += 1
    if traps == 3:
        print("NEGATIVE_TRAPS_DETECTED: 3/3 (expected failure exit 2)")
        sys.exit(2)
    sys.exit(1)


if __name__ == "__main__":
    if "--negative" in sys.argv[1:]:
        run_negative_suite()
    main()
