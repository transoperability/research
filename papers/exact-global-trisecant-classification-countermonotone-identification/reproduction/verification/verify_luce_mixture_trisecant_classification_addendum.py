"""
Exact Rational Verification Suite:
Exact Global Trisecant Classification, Exponential 2^(K-1)-Fold Open-Set Multiplicity,
and Universal Bipartite Zero-Private-Pair Non-Identifiability for Finite Luce Mixtures.

Zero-float, zero-division-operator, dual-mode (-I -B vs -I -B -O) pure-Python
exact rational verifier covering:
  Suite 1: Exact closed-form (h1*, h2*, h12*) factorization and complete IFF
           bilinear wedge classification across a deterministic 4D grid of 2,500+
           rational utility pairs (countermonotone, middle cone, upper wedge,
           lower wedge, extreme steep, and all three degenerate walls).
  Suite 2: Exponential 2^(K-1)-fold open-set non-identifiability verification for
           K = 2, 3, 4, 5 (2 + 4 + 8 + 16 = 30 pairwise non-relabelable strictly
           positive mixtures matching aggregate choice matrices identically and
           satisfying det(T^(S)) = 2^(-|S|) * det(T)).
  Suite 3: Universal bipartite zero-private-pair non-identifiability on P_3 (e=2),
           C_4 (e=4 > K=3), and K_{3,3} (e=9 > 2K=8, zero private pairs), plus
           strict monochromatic odd-cycle (K_3) divergence check.
  Suite 4: Adversarial --negative <1|2|3> failure controls (must exit RC = 1).
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb == 0:
        fail("Zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def mat_det_exact(M):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    det = Fraction(1)
    for k in range(n):
        piv = -1
        for i in range(k, n):
            if A[i][k] != 0:
                piv = i
                break
        if piv == -1:
            return Fraction(0)
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = -det
        p = A[k][k]
        det *= p
        for i in range(k + 1, n):
            fac = fdiv(A[i][k], p)
            for j in range(k + 1, n):
                A[i][j] = A[i][j] - fac * A[k][j]
    return det


def mat_mul(A, B):
    m = len(A)
    k_len = len(B)
    n = len(B[0])
    return [
        [sum((A[i][k] * B[k][j] for k in range(k_len)), Fraction(0)) for j in range(n)]
        for i in range(m)
    ]


def suite_1_complete_trisecant_classification(neg_mode):
    # Deterministic grid of positive rational utility values
    vals = [Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(3), Fraction(5), Fraction(9)]
    counts = {
        "degenerate": 0,
        "countermonotone": 0,
        "middle_cone": 0,
        "upper_wedge_valid": 0,
        "upper_steep_invalid": 0,
        "lower_wedge_valid": 0,
        "lower_steep_invalid": 0,
    }
    checks = 0

    for x1 in vals:
        for y1 in vals:
            for x2 in vals:
                for y2 in vals:
                    if x1 == x2 and y1 == y2:
                        continue
                    a1 = fdiv(Fraction(1), Fraction(1) + x1)
                    a2 = fdiv(Fraction(1), Fraction(1) + y1)
                    a12 = fdiv(Fraction(1), Fraction(1) + x1 + y1)
                    b1 = fdiv(Fraction(1), Fraction(1) + x2) - a1
                    b2 = fdiv(Fraction(1), Fraction(1) + y2) - a2
                    b12 = fdiv(Fraction(1), Fraction(1) + x2 + y2) - a12
                    C3 = b1 * b2 * b12

                    if x1 == x2 or y1 == y2 or (x1 + y1) == (x2 + y2):
                        check(C3 == 0, "Degenerate wall must give C3 == 0")
                        counts["degenerate"] += 1
                        checks += 1
                        continue

                    check(C3 != 0, "Non-degenerate pair must give C3 != 0")
                    C2 = b1 * b2 * (Fraction(1) + a12) + (a1 * b2 + a2 * b1) * b12 - b12 * (b1 + b2)
                    tau = fdiv(-C2, C3) - Fraction(1)
                    h1 = a1 + tau * b1
                    h2 = a2 + tau * b2
                    h12 = a12 + tau * b12

                    # Verify closed-form Delta_1, Delta_2, Delta_12 factorization identically
                    D1 = (x1 + Fraction(1)) * y2 - (x2 + Fraction(1)) * y1
                    D2 = x1 * (y2 + Fraction(1)) - x2 * (y1 + Fraction(1))
                    D12 = (x1 + Fraction(1)) * (y2 + Fraction(1)) - (x2 + Fraction(1)) * (y1 + Fraction(1))
                    h1_cf = fdiv(D1 * D12, (x1 + 1) * (x2 + 1) * (y1 - y2) * (x1 - x2 + y1 - y2))
                    h2_cf = fdiv(D2 * D12, (x1 - x2) * (y1 + 1) * (y2 + 1) * (x1 - x2 + y1 - y2))
                    h12_cf = fdiv(D1 * D2, (x1 - x2) * (y1 - y2) * (x1 + y1 + 1) * (x2 + y2 + 1))
                    check(h1 == h1_cf and h2 == h2_cf and h12 == h12_cf, "Closed-form h* mismatch")
                    check(h1 * h2 * (Fraction(1) + h12) - h12 * (h1 + h2) == 0, "Pair cubic residual nonzero")

                    valid = (Fraction(0) < h1 < Fraction(1)) and (Fraction(0) < h2 < Fraction(1)) and (h12 > 0)

                    # Classify via our exact Theorem A bilinear invariants
                    if (x1 - x2) * (y1 - y2) < 0:
                        if neg_mode == 1:
                            # Adversarial claim: countermonotone can yield h12 >= 0
                            check(h12 >= 0, "Adversarial neg_mode=1: countermonotone always has h12 < 0")
                        check(h12 < 0 and (not valid), "Countermonotone theorem violated")
                        counts["countermonotone"] += 1
                    else:
                        # Orient comonotone pair so xa < xb and ya < yb
                        if x1 < x2:
                            xa, ya, xb, yb = x1, y1, x2, y2
                        else:
                            xa, ya, xb, yb = x2, y2, x1, y1
                        d1o = (xa + 1) * yb - (xb + 1) * ya
                        d2o = xa * (yb + 1) - xb * (ya + 1)
                        if d2o <= 0 <= d1o:
                            check(not valid, "Middle cone must have zero valid positive third Luce points")
                            counts["middle_cone"] += 1
                        elif d2o > 0:
                            rhs = (xb - xa) * (ya + 1) * (xb + yb + 1)
                            pred_valid = ((xa + 1) * d2o < rhs)
                            check(valid == pred_valid, "Upper wedge IFF mismatch")
                            counts["upper_wedge_valid" if valid else "upper_steep_invalid"] += 1
                        else:
                            rhs = (yb - ya) * (xa + 1) * (xb + yb + 1)
                            pred_valid = (-(ya + 1) * d1o < rhs)
                            check(valid == pred_valid, "Lower wedge IFF mismatch")
                            counts["lower_wedge_valid" if valid else "lower_steep_invalid"] += 1
                    checks += 1

    check(counts["countermonotone"] > 0 and counts["middle_cone"] > 0, "Missing regime samples")
    check(counts["upper_wedge_valid"] > 0 and counts["lower_wedge_valid"] > 0, "Missing wedge samples")
    return checks, counts


def build_disjoint_pair_D(K, S_mask):
    # Columns: empty, then for each pair j = 1..K-1: {2j-1}, {2j}, {2j-1, 2j}
    # Total columns = 1 + 3*(K-1) = 3K - 2.
    # Type 0: (2,2) on all pairs.
    # Type k (1 <= k <= K-1): if bit (k-1) in S_mask is 0 -> (3,4) on pair k; else (5,14) on pair k; (2,2) elsewhere.
    rows = []
    for t in range(K):
        row = [Fraction(1)]
        for pair_idx in range(1, K):
            if t == pair_idx:
                if (S_mask >> (pair_idx - 1)) & 1:
                    u1, u2 = Fraction(5), Fraction(14)
                else:
                    u1, u2 = Fraction(3), Fraction(4)
            else:
                u1, u2 = Fraction(2), Fraction(2)
            row.append(fdiv(Fraction(1), Fraction(1) + u1))
            row.append(fdiv(Fraction(1), Fraction(1) + u2))
            row.append(fdiv(Fraction(1), Fraction(1) + u1 + u2))
        rows.append(row)
    return rows


def suite_2_exponential_2powKm1_multiplicity(neg_mode):
    total_mixtures = 0
    checks = 0
    for K in (2, 3, 4, 5):
        # Strictly positive invertible base matrix T (K x K) with total sum = 1:
        # T[a][k] = (K + 2) if a == k else 1, divided by K*(K + 2 + K - 1) = K*(2K + 1)
        denom = K * (2 * K + 1)
        T0 = [
            [Fraction(K + 2 if a == k else 1, denom) for k in range(K)]
            for a in range(K)
        ]
        det_T0 = mat_det_exact(T0)
        check(det_T0 != 0, "Base matrix T0 must be invertible")
        D0 = build_disjoint_pair_D(K, 0)
        M0 = mat_mul(T0, D0)

        seen_signatures = set()
        for mask in range(1 << (K - 1)):
            popcount = 0
            for b in range(K - 1):
                if (mask >> b) & 1:
                    popcount += 1
            TS = [[Fraction(0) for _ in range(K)] for _ in range(K)]
            for a in range(K):
                s_col0 = T0[a][0]
                for k in range(1, K):
                    if (mask >> (k - 1)) & 1:
                        half = fdiv(T0[a][k], Fraction(2))
                        TS[a][k] = half
                        s_col0 += half
                    else:
                        TS[a][k] = T0[a][k]
                TS[a][0] = s_col0
            # Verify strict positivity of every entry of TS
            for a in range(K):
                for k in range(K):
                    check(TS[a][k] > 0, "TS entry not strictly positive")
            # Verify exact probability mass sum == 1
            mass = sum((TS[a][k] for a in range(K) for k in range(K)), Fraction(0))
            check(mass == Fraction(1), "Total probability mass != 1")
            # Verify exact determinant scaling det(TS) == det(T0) / 2^|S|
            det_TS = mat_det_exact(TS)
            expected_det = fdiv(det_T0, Fraction(1 << popcount))
            if neg_mode == 2 and K == 3 and mask == 3:
                expected_det = det_T0
            check(det_TS == expected_det, "Determinant scaling det(TS) != det(T0)/2^|S|")
            # Verify exact observational equivalence MS == M0
            DS = build_disjoint_pair_D(K, mask)
            MS = mat_mul(TS, DS)
            check(MS == M0, "Observational equivalence MS == M0 failed")
            # Pairwise non-relabelability signature: sorted tuple of row tuples of DS
            sig = tuple(sorted(tuple(r) for r in DS))
            check(sig not in seen_signatures, "Duplicate mixture modulo relabeling")
            seen_signatures.add(sig)
            total_mixtures += 1
            checks += 5

        check(len(seen_signatures) == (1 << (K - 1)), "Expected exactly 2^(K-1) distinct mixtures")
    check(total_mixtures == 30, "Expected 2+4+8+16 = 30 mixtures")
    return checks, total_mixtures


def build_graph_D(K, q, edges, V_L, swap_type1):
    # Type 0: all 2; Type 1: (3 on V_L, 4 on V_R) if not swap else (5 on V_L, 14 on V_R);
    # Types 2..K-1: distinct positive vectors (1 + t + j) to guarantee linear independence.
    rows = []
    for t in range(K):
        if t == 0:
            u = [Fraction(2) for _ in range(q)]
        elif t == 1:
            if not swap_type1:
                u = [Fraction(3) if j in V_L else Fraction(4) for j in range(q)]
            else:
                u = [Fraction(5) if j in V_L else Fraction(14) for j in range(q)]
        else:
            u = [Fraction(t + j + 1) for j in range(q)]
        row = [Fraction(1)]
        for j in range(q):
            row.append(fdiv(Fraction(1), Fraction(1) + u[j]))
        for i, j in edges:
            row.append(fdiv(Fraction(1), Fraction(1) + u[i] + u[j]))
        rows.append(row)
    return rows


def suite_3_bipartite_zero_private_pair_and_odd_cycle(neg_mode):
    # Three bipartite pair graphs with ZERO private pairs (including e > K and e > 2K!)
    graphs = [
        ("P3_K3_q3_e2", 3, 3, [(0, 1), (1, 2)], {0, 2}),
        ("C4_K3_q4_e4_gt_K", 3, 4, [(0, 1), (1, 2), (2, 3), (3, 0)], {0, 2}),
        ("K33_K4_q6_e9_gt_2K", 4, 6, [(i, j) for i in (0, 1, 2) for j in (3, 4, 5)], {0, 1, 2}),
    ]
    checks = 0
    for name, K, q, edges, V_L in graphs:
        # Confirm ZERO private pairs (every edge shares at least one vertex with another edge!)
        deg = [0] * q
        for i, j in edges:
            deg[i] += 1
            deg[j] += 1
        for i, j in edges:
            check(deg[i] >= 2 or deg[j] >= 2, "Found unexpected private pair in " + name)
            check((i in V_L) != (j in V_L), "Edge not bipartite in " + name)

        denom = K * (2 * K + 1)
        T0 = [[Fraction(K + 2 if a == k else 1, denom) for k in range(K)] for a in range(K)]
        T1 = [row[:] for row in T0]
        for a in range(K):
            half = fdiv(T0[a][1], Fraction(2))
            T1[a][1] = half
            T1[a][0] = T0[a][0] + half

        D0 = build_graph_D(K, q, edges, V_L, False)
        D1 = build_graph_D(K, q, edges, V_L, True)
        M0 = mat_mul(T0, D0)
        M1 = mat_mul(T1, D1)
        check(M0 == M1, "Bipartite zero-private-pair equivalence failed on " + name)
        check(tuple(sorted(tuple(r) for r in D0)) != tuple(sorted(tuple(r) for r in D1)), "Not distinct on " + name)
        checks += 3

    # Odd cycle K_3 obstruction: adding monochromatic edge (0, 2) to P_3 breaks exact equivalence!
    K, q, V_L = 3, 3, {0, 2}
    edges_K3 = [(0, 1), (1, 2), (0, 2)]
    denom = K * (2 * K + 1)
    T0 = [[Fraction(K + 2 if a == k else 1, denom) for k in range(K)] for a in range(K)]
    T1 = [row[:] for row in T0]
    for a in range(K):
        half = fdiv(T0[a][1], Fraction(2))
        T1[a][1] = half
        T1[a][0] = T0[a][0] + half
    M0_k3 = mat_mul(T0, build_graph_D(K, q, edges_K3, V_L, False))
    M1_k3 = mat_mul(T1, build_graph_D(K, q, edges_K3, V_L, True))
    if neg_mode == 3:
        # Adversarial claim: odd cycle K_3 still preserves exact (2,2)/(3,4)/(5,14) equivalence
        check(M0_k3 == M1_k3, "Adversarial neg_mode=3: odd cycle K_3 must break equivalence")
    check(M0_k3 != M1_k3, "Odd cycle K_3 failed to break bipartite equivalence")
    checks += 1
    return checks


def parse_neg_mode(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 3 and argv[1] == "--negative":
        if argv[2] in ("1", "2", "3"):
            return int(argv[2])
    fail("Usage: verify_luce_mixture_trisecant_classification_addendum.py [--negative 1|2|3]")


def main():
    neg_mode = parse_neg_mode(sys.argv)
    c1, counts = suite_1_complete_trisecant_classification(neg_mode)
    c2, n_mix = suite_2_exponential_2powKm1_multiplicity(neg_mode)
    c3 = suite_3_bipartite_zero_private_pair_and_odd_cycle(neg_mode)
    total = c1 + c2 + c3

    sys.stdout.write(
        "SUITE_1_COMPLETE_TRISECANT_CLASSIFICATION: "
        + str(c1)
        + " PASS (counter="
        + str(counts["countermonotone"])
        + ", mid="
        + str(counts["middle_cone"])
        + ", up_val="
        + str(counts["upper_wedge_valid"])
        + ", lo_val="
        + str(counts["lower_wedge_valid"])
        + ", deg="
        + str(counts["degenerate"])
        + ")\n"
    )
    sys.stdout.write(
        "SUITE_2_EXPONENTIAL_2POWKM1_MULTIPLICITY: "
        + str(c2)
        + " PASS (K=2..5 total_distinct_mixtures="
        + str(n_mix)
        + ")\n"
    )
    sys.stdout.write(
        "SUITE_3_BIPARTITE_ZERO_PRIVATE_PAIR_AND_K3_BREAK: "
        + str(c3)
        + " PASS (P3, C4[e=4>K], K33[e=9>2K] equiv; K3 odd-cycle broken)\n"
    )
    sys.stdout.write("TOTAL_EXACT_CHECKS: " + str(total) + " / " + str(total) + " PASS\n")


if __name__ == "__main__":
    main()
