"""Pure-integer, read-only verifier (Python 3.9+ compatible) for:
The Parseval-Simplex Barrier: A Quadratic Redundancy Lower Bound,
Analytic Exclusion of High-Rate [n,k,>=3] Codes from L_3,
and Complete Classification for Redundancy r <= 4 (Version 1.0.2).
"""

import itertools
import sys


def fail(msg, code=1):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    raise SystemExit(code)


def popcount(x):
    return bin(x).count("1")


def min_sum_sq(total, count):
    q, rem = divmod(total, count)
    return (count - rem) * q * q + rem * (q + 1) * (q + 1)


def discrete_parseval_max_t(r, n):
    big_n = (1 << r) - 1
    m = big_n - n
    half = 1 << (r - 1)
    quarter = 1 << (r - 2)
    if m <= 0:
        return 0
    if half - m > 3:
        return 0
    d_val = quarter * n * (n - 11) + 9 * big_n
    if d_val <= 0:
        upper = big_n
    else:
        upper = (n * m * quarter) // d_val
        if upper > big_n:
            upper = big_n
    for t in range(upper, 0, -1):
        lhs = t * (t + 1) * quarter
        rhs = min_sum_sq(3 * t, n) + min_sum_sq((half - 3) * t, m)
        if lhs >= rhs:
            return t
    return 0


def max_bipartite_matching(adj, n_left):
    match_r = {}

    def dfs(u, vis):
        for v in adj[u]:
            if v in vis:
                continue
            vis.add(v)
            if v not in match_r or dfs(match_r[v], vis):
                match_r[v] = u
                return True
        return False

    matched = 0
    for u in range(n_left):
        if dfs(u, set()):
            matched += 1
    return matched


def verify_parseval_identity_and_algebra():
    print("[1/6] Verifying Parseval identity and closed-form D(n,r) algebra...")
    for r in range(3, 7):
        big_n = (1 << r) - 1
        quarter = 1 << (r - 2)
        witnesses = [
            [1],
            [1, 2, 3],
            [1, 2, 4, 7],
            list(range(1, min(big_n, 2 * r) + 1)),
        ]
        for u_set in witnesses:
            t = len(u_set)
            sum_sq = 0
            for x in range(1, big_n + 1):
                ax = 0
                for u in u_set:
                    if popcount(u & x) & 1:
                        ax += 1
                sum_sq += ax * ax
            expected = t * (t + 1) * quarter
            if sum_sq != expected:
                fail("Parseval mismatch for r=%d t=%d" % (r, t))

    checked_pairs = 0
    feasible_pairs = 0
    for r in range(3, 13):
        big_n = (1 << r) - 1
        half = 1 << (r - 1)
        quarter = 1 << (r - 2)
        for n in range(1, big_n):
            m = big_n - n
            d_raw = 9 * m + (half - 3) * (half - 3) * n - quarter * n * m
            d_closed = quarter * n * (n - 11) + 9 * big_n
            if d_raw != d_closed:
                fail("D(n,r) identity failed at r=%d n=%d" % (r, n))
            excl_raw = d_raw - quarter * m
            excl_closed = quarter * n * (n - 10) + (9 - quarter) * big_n
            if excl_raw != excl_closed:
                fail("Exclusion identity failed at r=%d n=%d" % (r, n))
            checked_pairs += 1
            if n >= r:
                feasible_pairs += 1
    print("  Checked %d (r, n) pairs (%d with n>=r) across r=3..12: OK" % (
        checked_pairs, feasible_pairs
    ))


def verify_thresholds_and_linear_crossover():
    print("[2/6] Verifying Parseval-Simplex thresholds n_0(r) and linear crossover 3r+1 for r=3..12...")
    expected_thresholds = {
        3: (6, 6, 4),
        4: (8, 8, 5),
        5: (10, 10, 8),
        6: (13, 13, 12),
        7: (16, 16, 19),
        8: (21, 21, 32),
        9: (28, 28, 54),
        10: (37, 37, 92),
        11: (51, 50, 159),
        12: (69, 69, 279),
    }
    for r in range(3, 13):
        big_n = (1 << r) - 1
        quarter = 1 << (r - 2)
        n_cont = big_n
        for n in range(r + 1, big_n + 1):
            all_excl = True
            for n2 in range(n, big_n):
                if quarter * n2 * (n2 - 10) + (9 - quarter) * big_n <= 0:
                    all_excl = False
                    break
            if all_excl:
                n_cont = n
                break
        n_disc = big_n
        for n in range(r + 1, big_n + 1):
            all_excl = True
            for n2 in range(n, big_n):
                if discrete_parseval_max_t(r, n2) >= n2:
                    all_excl = False
                    break
            if all_excl:
                n_disc = n
                break
        exp_c, exp_d, exp_h = expected_thresholds[r]
        if n_cont != exp_c or n_disc != exp_d:
            fail("Threshold mismatch at r=%d: got (%d,%d)" % (r, n_cont, n_disc))
        t_half = discrete_parseval_max_t(r, 2 * r)
        if t_half != exp_h:
            fail("Half-rate bound mismatch at r=%d: got %d" % (r, t_half))
        lin_thr = 3 * r + 1
        if r <= 8 and not (n_disc < lin_thr):
            fail("Expected Parseval sharper than linear at r=%d" % r)
        if r == 9 and not (n_disc == lin_thr == 28):
            fail("Expected exact tie at r=9, n=28")
        if r >= 10 and not (lin_thr < n_disc):
            fail("Expected linear sharper than Parseval at r=%d" % r)
        if r == 3:
            if quarter * 4 * (4 - 10) + (9 - quarter) * big_n <= 0:
                fail("r=3 n=4 should be excluded")
            if quarter * 5 * (5 - 10) + (9 - quarter) * big_n > 0:
                fail("r=3 n=5 should pass Parseval")
            print("  r= 3: n_cont= 6, n_disc= 6, 3r+1=10 (n=4 also excluded), [6,3] A_3<=4")
        else:
            print("  r=%2d: n_cont=%2d, n_disc=%2d, 3r+1=%2d, [%2d,%2d] A_3<=%3d" % (
                r, n_cont, n_disc, lin_thr, 2 * r, r, t_half
            ))

    print("[3/6] Verifying analytic exclusions for k >= n/2 (n<=11) and k > n/2 (n<=14, n=16)...")
    for n in range(4, 12):
        for k in range((n + 1) // 2, n - 1):
            r = n - k
            big_n = (1 << r) - 1
            if n > big_n:
                continue
            if discrete_parseval_max_t(r, n) >= n:
                fail("Half-or-above-rate [%d,%d,>=3] not excluded" % (n, k))
    for n in list(range(4, 15)) + [16]:
        for k in range(n // 2 + 1, n - 1):
            r = n - k
            big_n = (1 << r) - 1
            if n > big_n:
                continue
            if discrete_parseval_max_t(r, n) >= n:
                fail("Above-half-rate [%d,%d,>=3] not excluded" % (n, k))
    print("  All k>=n/2 (n<=11) and k>n/2 (n<=14, n=16) analytically excluded: OK")


def verify_simplex_complement_sharpness():
    print("[4/6] Verifying Simplex-Complement vanishing and boundary sharpness...")
    for r in range(4, 7):
        big_n = (1 << r) - 1
        half = 1 << (r - 1)
        odd_vecs = [x for x in range(1, big_n + 1) if (x & 1) == 1]
        s_bar = set(odd_vecs[: half - 3])
        cols = [x for x in range(1, big_n + 1) if x not in s_bar]
        if len(cols) != half + 2:
            fail("Boundary length mismatch")
        a3 = 0
        for u in range(1, big_n + 1):
            w = 0
            for c in cols:
                if popcount(u & c) & 1:
                    w += 1
            if w == 3:
                a3 += 1
        if a3 != 1:
            fail("Boundary n=2^{r-1}+2 sharpness failed at r=%d: A_3=%d" % (r, a3))
        print("  r=%d, n=%d (2^{r-1}+2): witness achieves A_3=%d (sharp)" % (r, len(cols), a3))

    s_bar_4 = {3, 7, 11, 15, 1, 2}
    cols_4 = [x for x in range(1, 16) if x not in s_bar_4]
    a3_4 = sum(
        1 for u in range(1, 16)
        if sum(popcount(u & c) & 1 for c in cols_4) == 3
    )
    if len(cols_4) != 9 or a3_4 != 2:
        fail("Near-boundary r=4 n=9 sharpness failed")
    print("  r=4, n=9 (2^3+1): witness achieves A_3=2 (sharp)")


def verify_exhaustive_r_le_4():
    print("[5/6] Exhaustive systematic-matrix classification for k >= 1, r <= 4 (plus k=0 check)...")
    units_4 = [1 << i for i in range(4)]
    triples_40 = [
        [idx for idx, c in enumerate(units_4) if popcount(u & c) & 1]
        for u in range(1, 16)
        if popcount(u) == 3
    ]
    adj_40 = [[] for _ in range(4)]
    for tid, supp in enumerate(triples_40):
        for idx in supp:
            adj_40[idx].append(tid)
    if len(triples_40) != 4 or max_bipartite_matching(adj_40, 4) != 4:
        fail("Zero code [4,0] L_3 check failed")
    print("  Zero code [4,0] (k=0): A_3=4, matching=4/4 -> in L_3 (explicitly excluded by k>=1)")

    expected_r2 = {3: (1, 0, 0)}
    expected_r3 = {
        4: (4, 3, 0),
        5: (6, 4, 0),
        6: (4, 4, 0),
        7: (1, 0, 0),
    }
    expected_r4 = {
        5: (11, 6, 10),
        6: (55, 8, 52),
        7: (165, 7, 4),
        8: (330, 4, 0),
        9: (462, 2, 0),
        10: (462, 1, 0),
        11: (330, 0, 0),
        12: (165, 0, 0),
        13: (55, 0, 0),
        14: (11, 0, 0),
        15: (1, 0, 0),
    }
    expected_map = {2: expected_r2, 3: expected_r3, 4: expected_r4}
    total_checked = 0

    for r in (2, 3, 4):
        cands = [x for x in range(1, 1 << r) if popcount(x) >= 2]
        units = [1 << i for i in range(r)]
        fano_dmin_ok = 0
        for k in range(1, len(cands) + 1):
            n = r + k
            total = 0
            max_a3 = 0
            in_l3 = 0
            for comb in itertools.combinations(cands, k):
                total += 1
                cols = units + list(comb)
                triples = []
                for u in range(1, 1 << r):
                    supp = [idx for idx, c in enumerate(cols) if popcount(u & c) & 1]
                    if len(supp) == 3:
                        triples.append(supp)
                a3 = len(triples)
                if a3 > max_a3:
                    max_a3 = a3
                if a3 >= n:
                    adj = [[] for _ in range(n)]
                    for tid, supp in enumerate(triples):
                        for idx in supp:
                            adj[idx].append(tid)
                    if max_bipartite_matching(adj, n) == n:
                        in_l3 += 1
                        if r == 4 and n == 7:
                            has_wt3_codeword = False
                            for c1, c2, c3 in itertools.combinations(cols, 3):
                                if (c1 ^ c2 ^ c3) == 0:
                                    has_wt3_codeword = True
                                    break
                            if has_wt3_codeword or a3 != 7:
                                fail("Non-Fano [7,3,>=3] code found in L_3")
                            fano_dmin_ok += 1
            exp_tot, exp_max, exp_l3 = expected_map[r][n]
            if (total, max_a3, in_l3) != (exp_tot, exp_max, exp_l3):
                fail("r=%d n=%d mismatch: got (%d,%d,%d)" % (r, n, total, max_a3, in_l3))
            total_checked += total
        if r == 4 and fano_dmin_ok != 4:
            fail("Expected exactly 4 Fano [7,3,4] systematic realizations")
        print("  r=%d: all n=%d..%d (k>=1) verified (cumulative systematic matrices=%d)" % (
            r, r + 1, (1 << r) - 1, total_checked
        ))


def verify_distinct_codes_r4():
    print("[6/6] Exact RREF enumeration of distinct [n, n-4, >=3] linear codes in L_3 for n=5,6,7...")
    expected_distinct = {
        5: (16, 15),
        6: (175, 165),
        7: (1605, 30),
    }
    r = 4
    for n in (5, 6, 7):
        k = n - r
        total_codes = 0
        l3_codes = 0
        fano_ok = 0
        for pivots in itertools.combinations(range(n), r):
            piv_set = set(pivots)
            non_pivs = [c for c in range(n) if c not in piv_set]
            allowed_lists = []
            ok = True
            for c in non_pivs:
                m_rows = sum(1 for p in pivots if p < c)
                cands = [v for v in range(1, 1 << m_rows) if popcount(v) >= 2]
                if not cands:
                    ok = False
                    break
                allowed_lists.append(cands)
            if not ok:
                continue
            for choice in itertools.product(*allowed_lists):
                if len(set(choice)) != k:
                    continue
                total_codes += 1
                cols = [0] * n
                for i, p in enumerate(pivots):
                    cols[p] = 1 << i
                for c, val in zip(non_pivs, choice):
                    cols[c] = val
                triples = []
                for u in range(1, 1 << r):
                    supp = [idx for idx, col in enumerate(cols) if popcount(u & col) & 1]
                    if len(supp) == 3:
                        triples.append(supp)
                if len(triples) >= n:
                    adj = [[] for _ in range(n)]
                    for tid, supp in enumerate(triples):
                        for idx in supp:
                            adj[idx].append(tid)
                    if max_bipartite_matching(adj, n) == n:
                        l3_codes += 1
                        if n == 7:
                            has_wt3 = False
                            for c1, c2, c3 in itertools.combinations(cols, 3):
                                if (c1 ^ c2 ^ c3) == 0:
                                    has_wt3 = True
                                    break
                            if has_wt3 or len(triples) != 7:
                                fail("Non-Fano distinct [7,3,>=3] code in L_3")
                            fano_ok += 1
        exp_tot, exp_l3 = expected_distinct[n]
        if (total_codes, l3_codes) != (exp_tot, exp_l3):
            fail("Distinct r=4 n=%d mismatch: got (%d,%d)" % (n, total_codes, l3_codes))
        if n == 7 and fano_ok != 30:
            fail("Expected exactly 30 distinct Fano [7,3,4] codes")
        print("  r=4, n=%d, k=%d: %d/%d distinct codes in L_3: OK" % (n, k, l3_codes, total_codes))


def run_negative_probe():
    # Deliberate falsification probe: check the Fano [7,3,4] code against the
    # false bound dim(C) <= floor(n/2) - 1 = 2 (should be violated since dim=3).
    n_fano = 7
    dim_fano = 3
    false_bound = (n_fano // 2) - 1
    if dim_fano > false_bound:
        fail("Negative probe triggered as expected: Fano [7,3,4] has dim=%d > floor(7/2)-1=%d" % (
            dim_fano, false_bound
        ), code=2)
    fail("Negative probe unexpectedly passed", code=1)


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "--negative":
        run_negative_probe()
    elif len(sys.argv) != 1:
        fail("Unsupported arguments (use no arguments or --negative)", code=2)
    verify_parseval_identity_and_algebra()
    verify_thresholds_and_linear_crossover()
    verify_simplex_complement_sharpness()
    verify_exhaustive_r_le_4()
    verify_distinct_codes_r4()
    print("\nALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
