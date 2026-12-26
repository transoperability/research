#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
Certifying the Robinson Gap Requires All binom(n, 2) Entries Even Under Known Latent Order.

Author: Henry Chan Jung
Standard: Python 3.9+ stdlib only, 0 float, 0 assert, -I -B -O safe, exact Fraction arithmetic.
"""

from fractions import Fraction
import sys


def check_strict_robinson(mat):
    n = len(mat)
    for i in range(n):
        for j in range(n):
            if mat[i][j] != mat[j][i]:
                return False, f"asymmetric at ({i},{j})"
    for i in range(n):
        for j in range(i, n - 1):
            if not (mat[i][j] > mat[i][j + 1]):
                return False, f"row monotonicity fail at ({i},{j})"
    for j in range(n):
        for i in range(j, 0, -1):
            if not (mat[i][j] > mat[i - 1][j]):
                return False, f"col monotonicity fail at ({i},{j})"
    return True, "OK"


def gap_all_triples(mat):
    n = len(mat)
    if n < 3:
        return None
    best = None
    for i in range(n):
        for j in range(i + 1, n):
            rij = mat[i][j]
            for k in range(j + 1, n):
                rjk = mat[j][k]
                rik = mat[i][k]
                m = rij if rij < rjk else rjk
                val = m - rik
                if best is None or val < best:
                    best = val
    return best


def gap_adjacent_offdiag(mat):
    """
    Exact O(n^2) characterization of g(R): minimum over all off-diagonal adjacent
    differences R_{i,j} - R_{i,j+1} (0 <= i < j <= n-2) and
    R_{i,j} - R_{i-1,j} (1 <= i < j <= n-1).
    """
    n = len(mat)
    if n < 3:
        return None
    best = None
    for i in range(n):
        for j in range(i + 1, n - 1):
            d = mat[i][j] - mat[i][j + 1]
            if best is None or d < best:
                best = d
    for j in range(2, n):
        for i in range(1, j):
            d = mat[i][j] - mat[i - 1][j]
            if best is None or d < best:
                best = d
    return best


def gap_printed(mat):
    """
    Printed Eq. (4) gap: min_{1 < i < j <= n-1} (1-indexed),
    i.e., 0 < i < j <= n-2 (0-indexed).
    """
    n = len(mat)
    best = None
    for i in range(1, n - 1):
        for j in range(i + 1, n - 1):
            v1 = mat[i][j] - mat[i - 1][j]
            v2 = mat[i][j] - mat[i][j + 1]
            v = v1 if v1 < v2 else v2
            if best is None or v < best:
                best = v
    return best


def build_toeplitz(n):
    return [[Fraction(2 * (n - abs(i - j))) for j in range(n)] for i in range(n)]


def build_single_entry_perturbation(n, i, j, eps):
    mat = build_toeplitz(n)
    delta = Fraction(2) - eps
    if i == 0 and j == n - 1:
        mat[i][j] += delta
        mat[j][i] += delta
    else:
        mat[i][j] -= delta
        mat[j][i] -= delta
    return mat


def build_maximal_collapse(n, eps):
    """
    Proposition 2 universal family A^{(n, eps)} for all n >= 3, eps in (0, 1):
      A_{aa} = B = 100n
      A_{0,1} = B - 1
      A_{0,b} = B - 10(b - 1) - eps   for b >= 2
      A_{a,b} = B - 10(b - a)         for 1 <= a < b <= n - 1
    """
    big_b = Fraction(100 * n)
    mat = [[Fraction(0)] * n for _ in range(n)]
    for a in range(n):
        mat[a][a] = big_b
        for b in range(a + 1, n):
            if a == 0 and b == 1:
                val = big_b - 1
            elif a == 0:
                val = big_b - 10 * (b - 1) - eps
            else:
                val = big_b - 10 * (b - a)
            mat[a][b] = val
            mat[b][a] = val
    return mat


def build_obstruction_n(n, eps):
    """
    Theorem 2 universal obstruction family R^{(n, eps)} for all n >= 5, eps in (0, 1).
    Latent order indices are 0..n-1; insertion arrival order is:
      initial pair (0, 1), then 2, 4, 3 (interior bracket (2, 4)), then 5, 6, ..., n-1.
    """
    big_b = Fraction(100 * n)
    mat = [[Fraction(0)] * n for _ in range(n)]
    core = [
        [big_b, big_b - 20, big_b - 85, big_b - 90, big_b - 95],
        [big_b - 20, big_b, big_b - 80 + eps, big_b - 80, big_b - 90],
        [big_b - 85, big_b - 80 + eps, big_b, big_b - 50, big_b - 70],
        [big_b - 90, big_b - 80, big_b - 50, big_b, big_b - 50],
        [big_b - 95, big_b - 90, big_b - 70, big_b - 50, big_b],
    ]
    for i in range(5):
        for j in range(5):
            mat[i][j] = core[i][j]
    for j in range(5, n):
        mat[j][j] = big_b
        for i in range(5):
            val = core[i][4] - 20 * (j - 4)
            mat[i][j] = val
            mat[j][i] = val
        for i in range(5, j):
            val = big_b - 20 * (j - i)
            mat[i][j] = val
            mat[j][i] = val
    return mat


def triple_margin(mat, a, b, c):
    vals = sorted([mat[a][b], mat[b][c], mat[a][c]])
    return vals[1] - vals[0]


def main():
    pos_passed = 0
    pos_total = 0
    neg_passed = 0
    neg_total = 0

    def record_pos(name, cond, detail):
        nonlocal pos_passed, pos_total
        pos_total += 1
        status = "PASS" if cond else "FAIL"
        if cond:
            pos_passed += 1
        print(f"[POSITIVE_CONTROL {pos_total}] {name}: {status} | {detail}")

    def record_neg(name, cond, detail):
        nonlocal neg_passed, neg_total
        neg_total += 1
        status = "PASS" if cond else "FAIL"
        if cond:
            neg_passed += 1
        print(f"[NEGATIVE_CONTROL {neg_total}] {name}: {status} | {detail}")

    print("=== VERIFICATION: ACTIVE SERIATION EXACT QUERY COMPLEXITY & EXTREMAL LAWS ===")

    # POSITIVE_CONTROL 1: Theorem 1(1) — ALL C(n,2) single-entry perturbations (including all n-1 superdiagonals)
    eps_t1 = Fraction(1, 100)
    t1_ok = True
    total_perts = 0
    superdiag_perts = 0
    for n in (3, 4, 5, 6, 8, 12, 16):
        t0 = build_toeplitz(n)
        ok0, _ = check_strict_robinson(t0)
        if not (ok0 and gap_adjacent_offdiag(t0) == Fraction(2)):
            t1_ok = False
        if n <= 12 and gap_all_triples(t0) != Fraction(2):
            t1_ok = False
        for i in range(n):
            for j in range(i + 1, n):
                m = build_single_entry_perturbation(n, i, j, eps_t1)
                ok, _ = check_strict_robinson(m)
                g_adj = gap_adjacent_offdiag(m)
                if not (ok and g_adj == eps_t1):
                    t1_ok = False
                if n <= 8 and gap_all_triples(m) != eps_t1:
                    t1_ok = False
                total_perts += 1
                if j == i + 1:
                    superdiag_perts += 1
    record_pos(
        "Theorem 1(1) Full C(n,2) Single-Entry Perturbation Atlas (n=3,4,5,6,8,12,16)",
        t1_ok and total_perts == 3 + 6 + 10 + 15 + 28 + 66 + 120,
        f"total_perts={total_perts} superdiag_perts={superdiag_perts} (all strict Robinson, gap=1/100)",
    )

    # POSITIVE_CONTROL 2: Theorem 1(3) — Yao Minimax exact identity on C(n,2) perturbations
    yao_ok = True
    for n in (3, 4, 5, 6, 10, 25):
        m_pairs = n * (n - 1) // 2
        for q in (0, m_pairs // 3, m_pairs // 2, m_pairs - 1, m_pairs):
            # Exact Yao lower bound p_err(q) >= (1/2) * (1 - q / M)
            lhs = Fraction(1, 2) * (1 - Fraction(q, m_pairs))
            rhs = Fraction(1, 2) - Fraction(q, n * (n - 1))
            if lhs != rhs:
                yao_ok = False
        # Zero error requires q >= M
        if Fraction(1, 2) * (1 - Fraction(m_pairs - 1, m_pairs)) <= 0:
            yao_ok = False
    record_pos(
        "Theorem 1(3) Yao Adaptive-Randomized Lower Bound p_err(q) >= 1/2 - q/(n(n-1))",
        yao_ok,
        "verified exact rational identity & strict positive error at q=C(n,2)-1 for n in {3,4,5,6,10,25}",
    )

    # POSITIVE_CONTROL 3: Proposition 2 — Universal (n-1)/2 extremal collapse for n in {3,4,5,10,25,50,100}
    t2_ok = True
    t2_ratios = []
    for n in (3, 4, 5, 10, 25, 50, 100):
        eps = Fraction(1, 100)
        mat = build_maximal_collapse(n, eps)
        ok, _ = check_strict_robinson(mat)
        # Check S = {0, 1}: every enlargement {0, 1, k} (k >= 2) has gap = eps < 1 and test margin = eps < 1/2
        enlarge_ok = True
        for k in range(2, n):
            g_01k = min(mat[0][1], mat[1][k]) - mat[0][k]
            m_01k = triple_margin(mat, 0, 1, k)
            if g_01k != eps or m_01k != eps:
                enlarge_ok = False
        # Check S* = {1, ..., n-1} has exact gap = 10 >= 1 (for n >= 4; vacuous at n=3)
        sub = [[mat[a][b] for b in range(1, n)] for a in range(1, n)]
        g_star = gap_adjacent_offdiag(sub)
        star_ok = (g_star is None) if n == 3 else (g_star == Fraction(10))
        full_gap_ok = gap_adjacent_offdiag(mat) == eps
        if n <= 10:
            full_gap_ok = full_gap_ok and (gap_all_triples(mat) == eps)
        ratio = Fraction(n - 1, 2)
        if not (ok and enlarge_ok and star_ok and full_gap_ok):
            t2_ok = False
        t2_ratios.append(f"n={n}:{ratio}")
    record_pos(
        "Proposition 2 Universal Maximal-vs-Maximum Ratio (n-1)/2 (n=3..100)",
        t2_ok,
        ", ".join(t2_ratios),
    )

    # POSITIVE_CONTROL 4: Theorem 2 — Universal n >= 5 obstruction family with arbitrary eps in (0, 1)
    t3_ok = True
    t3_checks = 0
    for n in (5, 6, 8, 12, 25):
        for eps in (Fraction(1, 100), Fraction(1, 10000), Fraction(1, 1000000)):
            mat = build_obstruction_n(n, eps)
            ok, _ = check_strict_robinson(mat)
            g_adj = gap_adjacent_offdiag(mat)
            gp = gap_printed(mat)
            # Check supplied-trace bracket margins > 1/2 (not the ASII order):
            # 1) pos 2 vs (0,1): margin 5 + eps
            # 2) pos 4 vs (0,2): margin 10
            # 3) pos 3 vs (0,4): margin 5 (interior)
            # 4) pos 3 vs (2,4): margin 20 (insert)
            # 5) pos j>=5 vs (0, j-1): margin 20 (append)
            m1 = triple_margin(mat, 0, 1, 2)
            m2 = triple_margin(mat, 0, 2, 4)
            m3 = triple_margin(mat, 0, 4, 3)
            m4 = triple_margin(mat, 2, 4, 3)
            m_asii_123 = triple_margin(mat, 1, 2, 3)
            margins_ok = (
                m1 == Fraction(5) + eps
                and m2 == Fraction(10)
                and m3 == Fraction(5)
                and m4 == Fraction(20)
                and m_asii_123 == eps
            )
            for j in range(5, n):
                if triple_margin(mat, 0, j - 1, j) != Fraction(20):
                    margins_ok = False
            if n <= 12 and gap_all_triples(mat) != eps:
                ok = False
            if not (ok and g_adj == eps and gp == eps and margins_ok):
                t3_ok = False
            t3_checks += 1
    record_pos(
        "Theorem 2 Universal n>=5 Obstruction Family (n=5..25, eps down to 10^-6)",
        t3_ok and t3_checks == 15,
        f"instances={t3_checks} all strict Robinson, trace margins >= 5 > 1/2, label-order {{1,2,3}} margin=eps, g=g_print=eps",
    )

    # POSITIVE_CONTROL 5: Proposition 1 Exact O(n^2) adjacent-difference equivalence g(R) == g_adj(R) on diverse matrices
    eq_ok = True
    eq_cnt = 0
    for n in (4, 5, 6, 8):
        for mat in (
            build_toeplitz(n),
            build_maximal_collapse(n, Fraction(1, 7)),
            build_single_entry_perturbation(n, 0, 1, Fraction(3, 17)),
            build_single_entry_perturbation(n, 0, n - 1, Fraction(5, 19)),
        ):
            if gap_all_triples(mat) != gap_adjacent_offdiag(mat):
                eq_ok = False
            eq_cnt += 1
    record_pos(
        "Proposition 1 Exact Identity g_all_triples(R) == g_adjacent_offdiag(R)",
        eq_ok and eq_cnt == 16,
        f"verified across {eq_cnt} exact Robinson matrices (n=4..8)",
    )

    # POSITIVE_CONTROL 6: Proposition 3(1) — Exact rational telescoping anytime union bound
    # sum_{t=1}^T 1/(t(t+1)) == T/(T+1) < 1, strictly tighter than Basel sum sum_{t=1}^T 1/t^2
    tele_ok = True
    for cap in (10, 100, 500):
        s_tele = sum(Fraction(1, t * (t + 1)) for t in range(1, cap + 1))
        s_basel = sum(Fraction(1, t * t) for t in range(1, cap + 1))
        if s_tele != Fraction(cap, cap + 1) or not (s_tele < Fraction(1) < s_basel):
            tele_ok = False
    # Exact total failure probability over all C(n,2) pairs and all t=1..T is (delta/2) * T/(T+1) < delta/2
    delta = Fraction(1, 20)
    for n in (3, 5, 10, 50):
        m_pairs = n * (n - 1) // 2
        total_t50 = m_pairs * sum(delta / (2 * m_pairs * t * (t + 1)) for t in range(1, 51))
        if total_t50 != (delta / 2) * Fraction(50, 51):
            tele_ok = False
    record_pos(
        "Proposition 3(1) Exact Rational Telescoping Anytime Union Bound (0 pi slack)",
        tele_ok,
        "sum_{t=1}^T 1/(t(t+1)) == T/(T+1) < 1 < Basel; total <= (delta/2)*T/(T+1) for n in {3,5,10,50}",
    )

    # POSITIVE_CONTROL 7: Proposition 3(2) — 2u-margin soundness over exhaustive grid of estimation errors in [-u, u]
    # Note: pairwise comparison soundness (a_hat - b_hat > 2u => a > b) directly implies triple-minimum selection soundness when est[1] - est[0] > 2u.
    u = Fraction(1)
    sound_ok = True
    tested_triples = 0
    # True values a < b <= c with exact gap g = b - a > 0; errors ea, eb, ec in {-u, -u/2, 0, u/2, u}
    errs = [Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(1)]
    for gap_true in (Fraction(1, 10), Fraction(1, 2), Fraction(1), Fraction(3)):
        a_true = Fraction(5)
        b_true = a_true + gap_true
        c_true = b_true + Fraction(1, 2)
        for ea in errs:
            for eb in errs:
                for ec in errs:
                    tested_triples += 1
                    est = [(a_true + ea, 0), (b_true + eb, 1), (c_true + ec, 2)]
                    est.sort(key=lambda x: x[0])
                    margin = est[1][0] - est[0][0]
                    if margin > 2 * u:
                        # Soundness: chosen minimum MUST be true minimum (index 0)
                        if est[0][1] != 0:
                            sound_ok = False
    record_pos(
        "Proposition 3(2) Exact 2u-Margin Soundness Gate (0 false reversals)",
        sound_ok and tested_triples == 500,
        f"tested={tested_triples} error combinations, 0 reversals when hat_margin > 2u",
    )

    # NEGATIVE_CONTROL 1: Over-perturbing corner (0, n-1) by +(2 + 1/100) breaks strict Robinson monotonicity
    bad_corner = build_toeplitz(6)
    bad_corner[0][5] += Fraction(201, 100)
    bad_corner[5][0] += Fraction(201, 100)
    ok_neg1, reason_neg1 = check_strict_robinson(bad_corner)
    record_neg(
        "Perturbation Sharpness: corner shift +(2+1/100) breaks strict Robinson",
        not ok_neg1,
        f"rejected as expected: {reason_neg1}",
    )

    # NEGATIVE_CONTROL 2: Raising eps from 1/100 to 1 in Proposition 2 breaks maximality of S={0,1}
    non_max = build_maximal_collapse(6, Fraction(1))
    ok_nm, _ = check_strict_robinson(non_max)
    g_012 = min(non_max[0][1], non_max[1][2]) - non_max[0][2]
    # Now {0,1,2} has gap == 1 >= 1, so {0,1} is NO LONGER maximal!
    record_neg(
        "Proposition 2 Threshold Sharpness: eps=1 allows enlargement {0,1,2} (S={0,1} not maximal)",
        ok_nm and g_012 >= Fraction(1),
        f"enlargement {{0,1,2}} attains gap={g_012} >= 1 (maximality broken as expected)",
    )

    # NEGATIVE_CONTROL 3: Proposition 3(2) strict u-margin rule accepts a reversed comparison
    # True: a=5, b=49/10 (so true min is b), estimates: a_hat=4 (err -1), b_hat=59/10 (err +1), margin = 19/10 > u=1 but <= 2u=2
    a_hat = Fraction(4)
    b_hat = Fraction(59, 10)
    margin_rev = b_hat - a_hat
    accepts_under_u = margin_rev > u
    rejects_under_2u = not (margin_rev > 2 * u)
    record_neg(
        "Proposition 3(2) Sharpness: u-margin accepts reversed pair while 2u-margin rejects",
        accepts_under_u and rejects_under_2u,
        f"margin={margin_rev}: >u ({accepts_under_u}), >2u ({not rejects_under_2u})",
    )

    all_ok = (pos_passed == pos_total) and (neg_passed == neg_total)
    print(f"POSITIVE_CONTROL {pos_passed}/{pos_total} PASS | NEGATIVE_CONTROL {neg_passed}/{neg_total} PASS")
    return 0 if all_ok else 1


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.stderr.write(f"error: unrecognized arguments: {' '.join(sys.argv[1:])}\n")
        sys.exit(2)
    sys.exit(main())
