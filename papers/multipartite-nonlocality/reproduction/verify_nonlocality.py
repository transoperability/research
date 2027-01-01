#!/usr/bin/env python3
"""
Pure-integer independent verifier for:
  "Exact hypercube-orientation bounds and optimality for multipartite nonlocal XOR boxes"
Companion to H. R. Amer, A. S. Gilani, P. Hoyer, and J. Rashid,
  "Towards Units of Multipartite Nonlocality" (arXiv:2612.48802v1).

Uses only `import sys` and pure-integer arithmetic (zero floats, zero true division, zero **, zero bit-ops).
Runs with no arguments from the directory under both `python3 -I -B` and `python3 -I -B -O`.
Supports negative controls via `--negative 1..4`.
"""
import sys


def pow2(k):
    res = 1
    i = 0
    while i < k:
        res = res * 2
        i += 1
    return res


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        t = a % b
        a = b
        b = t
    return a


def comb_table(nmax):
    C = []
    for n in range(nmax + 1):
        row = [0] * (nmax + 1)
        row[0] = 1
        for r in range(1, n + 1):
            row[r] = C[n - 1][r - 1] + C[n - 1][r]
        C.append(row)
    return C


def get_bit(val, pos):
    return (val // pow2(pos)) % 2


def lcm_list(vals):
    res = 1
    for v in vals:
        g = gcd_int(res, v)
        res = (res // g) * v
    return res


def check_dual_against_all_strategies(n, ks, F, mu_num, mu_den, C):
    c_row = [C[n][h] for h in range(n + 1)]
    L_c = lcm_list(c_row)
    min_scaled = -1
    strat_count = 0
    for k in ks:
        mA = n - k + 1
        mB = k
        nA = pow2(mA)
        nB = pow2(mB)
        for a_mask in range(nA):
            alpha = [get_bit(a_mask, i) for i in range(mA)]
            for b_mask in range(nB):
                beta = [0] + [get_bit(b_mask, j) for j in range(mB)]
                tot = 0
                for h in range(n + 1):
                    j_lo = h - (n - k)
                    if j_lo < 0:
                        j_lo = 0
                    j_hi = k
                    if h < j_hi:
                        j_hi = h
                    err_cnt = 0
                    for j in range(j_lo, j_hi + 1):
                        out_bit = 1 if alpha[h - j] != beta[j] else 0
                        if out_bit != F[h]:
                            err_cnt += C[n - k][h - j] * C[k][j]
                    tot += mu_num[h] * (L_c // C[n][h]) * err_cnt
                strat_count += 1
                if min_scaled < 0 or tot < min_scaled:
                    min_scaled = tot
    return min_scaled, mu_den * L_c, strat_count


def check_mixed_weight_primal(n, F, entries, total_w, target_num, target_den, C, label):
    """
    Verify a mixture of weight-only strategies (with uniformly random k-subset B).
    Each entry is (w, k, astr, bstr) where len(astr) == n - k + 1 and len(bstr) == k + 1.
    Checks that every Hamming-weight row h in 0..n has exact weighted error target_num / target_den.
    """
    w_sum = 0
    for w, k, astr, bstr in entries:
        if len(astr) != n - k + 1 or len(bstr) != k + 1:
            sys.stderr.write("CHECK4_FAIL: %s strategy string length mismatch\n" % label)
            sys.exit(1)
        w_sum += w
    if w_sum != total_w:
        sys.stderr.write("CHECK4_FAIL: %s weight sum mismatch\n" % label)
        sys.exit(1)
    for h in range(n + 1):
        row_tot = 0
        for w, k, astr, bstr in entries:
            j_lo = h - (n - k)
            if j_lo < 0:
                j_lo = 0
            j_hi = k
            if h < j_hi:
                j_hi = h
            err_cnt = 0
            for j in range(j_lo, j_hi + 1):
                a_bit = 1 if astr[h - j] == "1" else 0
                b_bit = 1 if bstr[j] == "1" else 0
                out_bit = 1 if a_bit != b_bit else 0
                if out_bit != F[h]:
                    err_cnt += C[n - k][h - j] * C[k][j]
            row_tot += w * err_cnt
        if row_tot * target_den != target_num * total_w * C[n][h]:
            sys.stderr.write("CHECK4_FAIL: %s primal mismatch at h=%d\n" % (label, h))
            sys.exit(1)


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative" and sys.argv[2] in ("1", "2", "3", "4"):
        neg = int(sys.argv[2])
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify_nonlocality.py [--negative 1..4]\n")
        sys.exit(2)

    C = comb_table(16)

    # CHECK 1: All 256 3-bit Boolean functions
    cnt_inf_half = 0
    cnt_inf_01 = 0
    cnt_mid = 0
    for mask in range(256):
        ft = [get_bit(mask, x) for x in range(8)]
        infs_8 = []
        for i in range(3):
            step = pow2(i)
            s_cnt = 0
            for x in range(8):
                bx = (x // step) % 2
                nbr = x + step if bx == 0 else x - step
                if ft[x] != ft[nbr]:
                    s_cnt += 1
            infs_8.append(s_cnt)
        if infs_8[0] == 4 and infs_8[1] == 4 and infs_8[2] == 4:
            cnt_inf_half += 1
        elif (infs_8[0] == 0 or infs_8[0] == 8 or
              infs_8[1] == 0 or infs_8[1] == 8 or
              infs_8[2] == 0 or infs_8[2] == 8):
            cnt_inf_01 += 1
        else:
            for v in infs_8:
                if v != 2 and v != 6:
                    sys.stderr.write("CHECK1_FAIL: interior Inf_i not in {1/4,3/4}\n")
                    sys.exit(1)
            cnt_mid += 1

    expected_half = 63 if neg == 1 else 64
    if cnt_inf_half != expected_half or cnt_inf_01 != 64 or cnt_mid != 128:
        sys.stderr.write("CHECK1_FAIL: 3-bit dichotomy count mismatch\n")
        sys.exit(1)
    print("CHECK1_ALL256_3BIT: total=256 inf_half_eq_quarter=%d inf_01_eq_zero=%d strictly_interior=%d" % (
        cnt_inf_half, cnt_inf_01, cnt_mid))

    # Exact 3/16 primal mixture for f(x1,x2,x3) = x1*x2*x3
    for x in range(8):
        x1 = get_bit(x, 0)
        x2 = get_bit(x, 1)
        x3 = get_bit(x, 2)
        fx = 1 if (x1 == 1 and x2 == 1 and x3 == 1) else 0
        strats_16 = [
            (3, 0),
            (3, 1 if (x1 == 1 and x2 == 1) else 0),
            (3, 1 if (x1 == 1 and x3 == 1) else 0),
            (3, 1 if (x2 == 1 and x3 == 1) else 0),
            (1, (x1 + x2 + x3) % 2),
            (1, (1 + x3 + (1 if (x1 == 1 and x2 == 1) else 0)) % 2),
            (1, (1 + x2 + (1 if (x1 == 1 and x3 == 1) else 0)) % 2),
            (1, (1 + x1 + (1 if (x2 == 1 and x3 == 1) else 0)) % 2),
        ]
        err16 = 0
        for w, out_b in strats_16:
            if out_b != fx:
                err16 += w
        if err16 != 3:
            sys.stderr.write("CHECK1_FAIL: x1x2x3 primal err != 3/16\n")
            sys.exit(1)

    # CHECK 2: Symmetric Quadratic Box Q_n(x) = C(wt(x), 2) mod 2, n = 2..7
    # (Theorem 2 proves eps(Q_n) = 1/4 for all n >= 2; this checks all 1368 weight-symmetric reps for n=2..7.)
    qn_strats = 0
    for n in range(2, 8):
        F = [((h * (h - 1)) // 2) % 2 for h in range(n + 1)]
        mu_num = [C[n][h] for h in range(n + 1)]
        mu_den = pow2(n)
        ks = list(range(1, (n // 2) + 1))
        min_s, den_s, sc = check_dual_against_all_strategies(n, ks, F, mu_num, mu_den, C)
        qn_strats += sc
        if neg == 2 and n == 5:
            if min_s * 4 >= den_s:
                sys.stderr.write("CHECK2_FAIL: neg2 rejected claim eps(Q_5) < 1/4\n")
                sys.exit(1)
        if min_s * 4 != den_s:
            sys.stderr.write("CHECK2_FAIL: Q_n min err != 1/4\n")
            sys.exit(1)
    print("CHECK2_QN_FULL_SVET: n_range=2..7 all_exact_quarter=6 total_weight_reps_checked=%d" % qn_strats)

    # CHECK 3: Exact AND_n (n-1, 1) dual feasibility (n=3..10) and S_k* dual violation (n=4..14, 2<=k<=n-2)
    sk_checks = 0
    dual_feas_checks = 0
    s2_gaps = []
    for n in range(3, 15):
        P = pow2(n - 1)
        D = (n + 3) * P - 2 * n - 2
        s_low = 0
        for h in range(n - 1):
            s_low += C[n][h]
        if s_low + (n + 1) * (P - 1) != D:
            sys.stderr.write("CHECK3_FAIL: (n-1,1) dual normalization mismatch\n")
            sys.exit(1)
        if n <= 10:
            mu_n = [C[n][h] for h in range(n - 1)] + [n * (P - 1), P - 1]
            F_and = [0] * n + [1]
            ms_n, ds_n, _ = check_dual_against_all_strategies(n, [1], F_and, mu_n, D, C)
            if ms_n * D != (P - 1) * ds_n:
                sys.stderr.write("CHECK3_FAIL: (n-1,1) dual feasibility mismatch at n=%d\n" % n)
                sys.exit(1)
            dual_feas_checks += 1
        for k in range(2, n - 1):
            direct_sum = 0
            for h in range(n - 1):
                j_lo = h - (n - k)
                if j_lo < 0:
                    j_lo = 0
                j_hi = k
                if h < j_hi:
                    j_hi = h
                for j in range(j_lo, j_hi + 1):
                    ga = 1 if (h - j) == (n - k - 1) else 0
                    hb = 1 if j == k else 0
                    if ga != hb:
                        direct_sum += C[n - k][h - j] * C[k][j]
            formula_sum = pow2(n - k) + (pow2(k) - 2) * (n - k) - 1
            if direct_sum != formula_sum:
                sys.stderr.write("CHECK3_FAIL: S_k* direct_sum != formula_sum\n")
                sys.exit(1)
            gap = (P - 1) - direct_sum
            if k == n - 2:
                if gap != 0:
                    sys.stderr.write("CHECK3_FAIL: k=n-2 boundary gap != 0\n")
                    sys.exit(1)
            else:
                if gap <= 0:
                    sys.stderr.write("CHECK3_FAIL: 2<=k<=n-3 gap <= 0\n")
                    sys.exit(1)
            if k == 2 and n <= 8:
                s2_gaps.append("n=%d:%d/%d" % (n, gap, D))
            sk_checks += 1
    print("CHECK3_AND_N_SK_STAR: dual_feas_3to10=%d sk_checks=%d s2_dual_gaps=%s" % (
        dual_feas_checks, sk_checks, ",".join(s2_gaps)))

    # CHECK 4: Exhaustive exact rational duals and strategy-derived primals
    ms4, ds4, sc4 = check_dual_against_all_strategies(
        4, [1, 2], [0, 0, 0, 0, 1], [1, 4, 6, 28, 7], 46, C)
    if ms4 * 46 != 7 * ds4:
        sys.stderr.write("CHECK4_FAIL: n=4 AND_4 dual mismatch\n")
        sys.exit(1)

    ms5, ds5, sc5 = check_dual_against_all_strategies(
        5, [1, 2], [0, 0, 0, 0, 0, 1], [5, 25, 50, 70, 415, 83], 648, C)
    target_5 = 84 if neg == 3 else 83
    if ms5 * 648 != target_5 * ds5:
        sys.stderr.write("CHECK4_FAIL: n=5 AND_5 dual mismatch\n")
        sys.exit(1)

    # AND_5 six-strategy primal mixture (weights summing to 1296, B uniform among k-subsets)
    and5_primal = [
        (166, 1, "00000", "00"),
        (830, 1, "00001", "00"),
        (42,  1, "01110", "01"),
        (11,  1, "10110", "01"),
        (155, 1, "11110", "01"),
        (92,  2, "0010",  "001"),
    ]
    check_mixed_weight_primal(5, [0, 0, 0, 0, 0, 1], and5_primal, 1296, 83, 648, C, "AND5")

    ms6, ds6, sc6 = check_dual_against_all_strategies(
        6, [3], [0, 0, 0, 1, 1, 1, 1], [73, 90, 225, 340, 135, 54, 17], 934, C)
    if neg == 4:
        if ms6 * 4 > ds6:
            sys.stderr.write("CHECK4_FAIL: neg4 rejected claim eps_(3,3)(6-MAJ) <= 1/4\n")
            sys.exit(1)
    if ms6 * 467 != 121 * ds6 or ms6 * 4 <= ds6:
        sys.stderr.write("CHECK4_FAIL: n=6 MAJ_6 (3,3) dual mismatch\n")
        sys.exit(1)

    ms65, ds65, sc65 = check_dual_against_all_strategies(
        6, [3], [0, 0, 0, 0, 0, 1, 1], [0, 1, 0, 10, 20, 17, 4], 52, C)
    if ms65 * 4 != ds65:
        sys.stderr.write("CHECK4_FAIL: n=6 TH_{6,5} (3,3) dual mismatch\n")
        sys.exit(1)

    ms87, ds87, sc87 = check_dual_against_all_strategies(
        8, [4], [0, 0, 0, 0, 0, 0, 0, 1, 1], [0, 1, 0, 0, 35, 105, 210, 172, 33], 556, C)
    if ms87 * 4 != ds87:
        sys.stderr.write("CHECK4_FAIL: n=8 TH_{8,7} (4,4) dual mismatch\n")
        sys.exit(1)

    and4_primal = [
        (7,  1, "0000", "00"),
        (28, 1, "0001", "00"),
        (3,  1, "0010", "01"),
        (1,  1, "0110", "01"),
        (7,  1, "1110", "01"),
    ]
    check_mixed_weight_primal(4, [0, 0, 0, 0, 1], and4_primal, 46, 7, 46, C, "AND4")

    maj6_primal = [
        (197, 3, "0000", "0011"),
        (6,   3, "0000", "0111"),
        (237, 3, "0001", "0011"),
        (13,  3, "0010", "0011"),
        (234, 3, "0100", "0101"),
        (5,   3, "0101", "0101"),
        (242, 3, "1000", "0111"),
    ]
    check_mixed_weight_primal(6, [0, 0, 0, 1, 1, 1, 1], maj6_primal, 934, 121, 467, C, "MAJ6")

    print("CHECK4_EXACT_DUALS: n4=7/46(%d) n5=83/648(%d) n6maj=121/467(%d) n6t5=1/4(%d) n8t7=1/4(%d)" % (
        sc4, sc5, sc6, sc65, sc87))

    # CHECK 5: Five-strategy balanced (m, m) primal for TH_{2m, 2m-1} and 4-strategy CHSH on AND_{2m}
    pairs_ok = 0
    for r in range(3):
        for s in range(3):
            t = 1 if ((r == 2 and s == 2) or (r == 2 and s == 1) or (r == 1 and s == 2)) else 0
            s1a = 1 if s == 2 else 0
            s1b = 1 if r == 2 else 0
            s2a = 1 if ((r == 0) != (s != 0)) else 0
            s2b = 1 if ((s == 0) != (r != 0)) else 0
            s3 = 1 if ((r == 1) != (s == 1)) else 0
            e8 = (2 if s1a != t else 0) + (2 if s1b != t else 0) + (1 if s2a != t else 0) + (1 if s2b != t else 0) + (2 if s3 != t else 0)
            if e8 != 2:
                sys.stderr.write("CHECK5_FAIL: 3-state primal err != 2/8\n")
                sys.exit(1)
            pairs_ok += 1

    chsh_ok = 0
    for i in range(2):
        for j in range(2):
            t = 1 if (i == 1 and j == 1) else 0
            e4 = (1 if 0 != t else 0) + (1 if i != t else 0) + (1 if j != t else 0) + (1 if (i != (1 - j)) != t else 0)
            if e4 != 1:
                sys.stderr.write("CHECK5_FAIL: CHSH primal err != 1/4\n")
                sys.exit(1)
            chsh_ok += 1

    print("CHECK5_BALANCED_PRIMALS: th2m1_9pairs=%d/9 chsh_4pairs=%d/4" % (pairs_ok, chsh_ok))
    print("PASS_ALL: Hoyer 2612.48802 Multipartite Nonlocality Verified")


if __name__ == "__main__":
    main()
