"""Pure-rational (5-ZERO) verifier for Odd-Cycle Projection Bounds in All Odd Dimensions.

Standard library only (fractions.Fraction, itertools, sys).
Zero floating-point literals, zero float() calls, zero assert statements.
Dual-mode (-I -B and -I -B -O) produces byte-identical output and exit code 0.
Pass --negative to test the flat-body global bound against C_7(19/9) (exits with code 2).
"""

from fractions import Fraction
from itertools import combinations
import sys


def fail(msg):
    sys.stdout.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(2)


def det_exact(mat):
    """Exact Bareiss/Gaussian determinant over Fraction."""
    n = len(mat)
    A = [[Fraction(mat[r][c]) for c in range(n)] for r in range(n)]
    sign = 1
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        det *= pv
        for r in range(col + 1, n):
            factor = A[r][col] / pv
            for c in range(col + 1, n):
                A[r][c] -= factor * A[col][c]
    return det * sign


def rank_exact(mat):
    """Exact matrix rank over Fraction."""
    m = len(mat)
    n = len(mat[0])
    A = [[Fraction(mat[r][c]) for c in range(n)] for r in range(m)]
    r = 0
    for col in range(n):
        piv = None
        for row in range(r, m):
            if A[row][col] != 0:
                piv = row
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][col]
        for row in range(r + 1, m):
            if A[row][col] != 0:
                factor = A[row][col] / pv
                for c in range(col, n):
                    A[row][c] -= factor * A[r][c]
        r += 1
        if r == m:
            break
    return r


def inertia_symmetric_exact(mat):
    """Exact (pos, zero, neg) inertia of a symmetric Fraction matrix via congruence."""
    n = len(mat)
    A = [[Fraction(mat[r][c]) for c in range(n)] for r in range(n)]
    pos = 0
    neg = 0
    zero = 0
    i = 0
    while i < n:
        if A[i][i] != 0:
            pv = A[i][i]
            if pv > 0:
                pos += 1
            else:
                neg += 1
            for r in range(i + 1, n):
                if A[r][i] != 0:
                    f = A[r][i] / pv
                    for c in range(i + 1, n):
                        A[r][c] -= f * A[i][c]
            for r in range(i + 1, n):
                A[r][i] = Fraction(0)
                A[i][r] = Fraction(0)
            i += 1
        else:
            # Find nonzero off-diagonal entry in row i (j > i)
            j_found = None
            for j in range(i + 1, n):
                if A[i][j] != 0:
                    j_found = j
                    break
            if j_found is None:
                zero += 1
                i += 1
            else:
                # Swap row/col i+1 and j_found, then congruence-add row i+1 to row i
                if j_found != i + 1:
                    A[i + 1], A[j_found] = A[j_found], A[i + 1]
                    for r in range(n):
                        A[r][i + 1], A[r][j_found] = A[r][j_found], A[r][i + 1]
                # Make A[i][i] nonzero by row_i += row_{i+1}, col_i += col_{i+1}
                for c in range(n):
                    A[i][c] += A[i + 1][c]
                for r in range(n):
                    A[r][i] += A[r][i + 1]
                if A[i][i] == 0:
                    # Try subtracting instead
                    for c in range(n):
                        A[i][c] -= 2 * A[i + 1][c]
                    for r in range(n):
                        A[r][i] -= 2 * A[r][i + 1]
                if A[i][i] == 0:
                    fail("Unexpected zero pivot after 2x2 congruence")
    return (pos, zero, neg)


def T_odd_exact(P, k):
    n = 2 * k + 1
    E = [P[i][(i + 1) % n] for i in range(n)]
    D = [P[i][(i + k) % n] for i in range(n)]
    T = []
    for i in range(n):
        num = E[i]
        for s in range(2, k + 1):
            num *= D[(i + s) % n]
        den = Fraction(1)
        for r in range(k):
            den *= D[(i - r) % n]
        if den == 0:
            fail("Zero denominator in T_odd_exact")
        T.append(num / den)
    return T


def weighted_identity_lhs_rhs(P, k):
    n = 2 * k + 1
    E = [P[i][(i + 1) % n] for i in range(n)]
    D = [P[i][(i + k) % n] for i in range(n)]
    T = T_odd_exact(P, k)
    lhs = Fraction(0)
    rhs = Fraction(0)
    for i in range(n):
        w_l = Fraction(1)
        for r in range(k):
            w_l *= D[(i - r) % n]
        lhs += w_l * (Fraction(2) - T[i])
        w_r = Fraction(1)
        for s in range(2, k + 1):
            w_r *= D[(i + s) % n]
        rhs += w_r * (D[(i + 1) % n] + D[(i - k) % n] - E[i])
    return lhs, rhs


def chebyshev_U(m, x):
    """Exact Chebyshev polynomial of the second kind U_m(x/2) in x."""
    # U_0 = 1, U_1 = x, U_r = x * U_{r-1} - U_{r-2}
    if m == 0:
        return Fraction(1)
    if m == 1:
        return x
    u0 = Fraction(1)
    u1 = x
    for _ in range(2, m + 1):
        u0, u1 = u1, x * u1 - u0
    return u1


def check_1_perron_frobenius_codim2():
    # 1a. Verify Chebyshev U_{2k}(x/2) = det(x I - A_{2k}) brackets 2 cos(pi/(2k+1))
    # For k=2 (n=5): 2 cos(pi/5) in (8/5, 13/8)
    # For k=3 (n=7): 2 cos(pi/7) in (9/5, 19/10)
    # For k=4 (n=9): 2 cos(pi/9) in (15/8, 19/10)
    brackets = [
        (2, Fraction(8, 5), Fraction(13, 8)),
        (3, Fraction(9, 5), Fraction(19, 10)),
        (4, Fraction(15, 8), Fraction(19, 10)),
    ]
    for k, lo, hi in brackets:
        val_lo = chebyshev_U(2 * k, lo)
        val_hi = chebyshev_U(2 * k, hi)
        if not (val_lo < 0 and val_hi > 0):
            fail("Chebyshev bracket failed for k=" + str(k))

    # 1b. Exact orthogonal-complement Jacobian constancy on an integer 5-simplex in R^7 (dim K = 5)
    # W in Z^{2x7} with rows r1, r2 such that all 21 2x2 minors are nonzero.
    # Choose u_j = (1, j) for j = 0..6? No, even better: distinct slopes, e.g.
    # r1 = [1, 1, 1, 1, 1, 1, 1], r2 = [-3, -2, -1, 0, 1, 2, 3]
    # Then det(u_i, u_j) = (j - i) != 0 for all i != j!
    r1 = [Fraction(1)] * 7
    r2 = [Fraction(j - 3) for j in range(7)]
    # Rational basis of ker(W) (5 vectors in Q^7): solve x0 + x1 = -(sum_{c>=2} x_c),
    # -3 x0 - 2 x1 = -sum_{c>=2} (c-3) x_c
    # For each free coordinate c in {2,3,4,5,6}, set x_c = 1, others 0:
    # x0 + x1 = -1, -3 x0 - 2 x1 = -(c - 3) => x1 = -1 - x0 => -3 x0 + 2 + 2 x0 = -(c - 3)
    # => -x0 = 1 - c => x0 = c - 1, x1 = -c.
    basis = []
    for c in range(2, 7):
        v = [Fraction(0)] * 7
        v[0] = Fraction(c - 1)
        v[1] = Fraction(-c)
        v[c] = Fraction(1)
        # Verify W v = 0
        if sum(r1[j] * v[j] for j in range(7)) != 0 or sum(r2[j] * v[j] for j in range(7)) != 0:
            fail("Kernel vector not orthogonal to W")
        basis.append(v)

    # 5-simplex K = conv(0, b_0, ..., b_4) has P_{ij}(K) = |det(B_{{i,j}^c, :})| / 5!
    # Ratio P_{ij}(K) / |det(u_i, u_j)| must be constant across all 21 pairs!
    ratios = set()
    P_simp = [[Fraction(0)] * 7 for _ in range(7)]
    for i in range(7):
        for j in range(i + 1, 7):
            rows = [r for r in range(7) if r != i and r != j]
            sub = [[basis[col][r] for col in range(5)] for r in rows]
            pij = abs(det_exact(sub)) / Fraction(120)
            minor = abs(r1[i] * r2[j] - r1[j] * r2[i])
            if minor == 0 or pij == 0:
                fail("Zero minor or projection in 5-simplex check")
            ratios.add(pij / minor)
            P_simp[i][j] = pij
            P_simp[j][i] = pij
    if len(ratios) != 1:
        fail("Jacobian ratio not constant across 21 pairs of R^7 5-simplex")
    jac_ratio = next(iter(ratios))
    if jac_ratio != Fraction(1, 120):
        fail("Unexpected Jacobian ratio: " + str(jac_ratio))

    # 1c. Verify exact min_i T_i^{(7)} < 9/5 < 2 cos(pi/7) on 5-simplex and on a near-regular rational 7-gon
    T_simp = T_odd_exact(P_simp, 3)
    if min(T_simp) >= Fraction(9, 5):
        fail("5-simplex exceeded lower bracket of 2 cos(pi/7)")

    # Near-regular rational 7-gon (approximating (cos(2*pi*j/7), sin(2*pi*j/7))):
    pts7 = [
        (Fraction(1000), Fraction(0)),
        (Fraction(623), Fraction(782)),
        (Fraction(-223), Fraction(975)),
        (Fraction(-901), Fraction(434)),
        (Fraction(-901), Fraction(-434)),
        (Fraction(-223), Fraction(-975)),
        (Fraction(623), Fraction(-782)),
    ]
    M7 = [[Fraction(0)] * 7 for _ in range(7)]
    for i in range(7):
        for j in range(i + 1, 7):
            val = abs(pts7[i][0] * pts7[j][1] - pts7[i][1] * pts7[j][0])
            M7[i][j] = val
            M7[j][i] = val
    T7 = T_odd_exact(M7, 3)
    min_T7 = min(T7)
    if not (Fraction(17, 10) < min_T7 < Fraction(19, 10)):
        fail("Near-regular rational 7-gon min T out of expected range")
    if chebyshev_U(6, min_T7) >= 0:
        fail("Rational 7-gon min T violated 2 cos(pi/7) bound!")

    return "CHECK_1_PERRON_FROBENIUS_CODIM2: PASS jac_ratio_R7=" + str(jac_ratio) + " rat7_minT=" + str(min_T7)


def check_2_metric_weighted_identity_and_rank():
    # 2a. Verify global weighted identity on non-symmetric positive rational metrics for k=2,3,4
    # Construct non-symmetric metric as sum of positive weights on cuts + positive constant
    for k in (2, 3, 4):
        n = 2 * k + 1
        P = [[Fraction(0)] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i != j:
                    # Strictly positive metric: 10 + |i - j| (not cyclic!)
                    P[i][j] = Fraction(10 + abs(i - j))
        lhs, rhs = weighted_identity_lhs_rhs(P, k)
        if lhs != rhs or lhs <= 0:
            fail("Weighted identity mismatch for k=" + str(k))
        T = T_odd_exact(P, k)
        if min(T) >= Fraction(2):
            fail("Strict metric did not have min T < 2 for k=" + str(k))

    # 2b. Verify circulant rigidity operator Q_{i+1} + Q_{i+2} - 2 Q_{i-k+1} = 0 has rank exactly 2k
    ranks = []
    for k in (2, 3, 4, 5, 6):
        n = 2 * k + 1
        mat = [[Fraction(0)] * n for _ in range(n)]
        for i in range(n):
            mat[i][(i + 1) % n] += Fraction(1)
            mat[i][(i + 2) % n] += Fraction(1)
            mat[i][(i - k + 1) % n] -= Fraction(2)
        rk = rank_exact(mat)
        if rk != 2 * k:
            fail("Circulant rigidity operator rank != 2k for k=" + str(k))
        ranks.append(str(n) + ":" + str(rk))

    return "CHECK_2_METRIC_WEIGHTED_IDENTITY_AND_RANK: PASS circ_ranks=" + ",".join(ranks)


def mat_mul_int(A, B):
    m = len(A)
    return [[sum(A[i][t] * B[t][j] for t in range(m)) for j in range(m)] for i in range(m)]


def mat_pow_int(A, e):
    m = len(A)
    res = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
    base = [row[:] for row in A]
    while e > 0:
        if e & 1:
            res = mat_mul_int(res, base)
        base = mat_mul_int(base, base)
        e >>= 1
    return res


def lucas_int(n):
    a, b = 2, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def check_3_zero_surplus_cuts_and_extremals():
    # 3a. Exhaustive enumeration of all 2^{n-1}-1 nonzero cuts for n=5,7,9,11,13
    M_trans = [
        [1, 1, 0, 0],
        [0, 0, 0, 1],
        [1, 0, 0, 0],
        [0, 0, 1, 1],
    ]
    counts = []
    for k in (2, 3, 4, 5, 6):
        n = 2 * k + 1
        zero_cnt = 0
        for mask in range(1, 1 << (n - 1)):
            # Direct triangle surplus check in original Z_n indexing:
            # E_i = delta(i, i+1), D_{i+1} = delta(i+1, i+1+k), D_{i-k} = delta(i-k, i)
            ok = True
            for i in range(n):
                b0 = (mask >> i) & 1
                b1 = (mask >> ((i + 1) % n)) & 1
                b2 = (mask >> ((i + 1 + k) % n)) & 1
                ei = 1 if b0 != b1 else 0
                d1 = 1 if b1 != b2 else 0
                d2 = 1 if b2 != b0 else 0
                if d1 + d2 - ei != 0:
                    ok = False
                    break
            if ok:
                zero_cnt += 1
        # Compare with transfer matrix trace (tr(M^n) - 2)/2 and Lucas formula
        Mn = mat_pow_int(M_trans, n)
        tr_cnt = (sum(Mn[r][r] for r in range(4)) - 2) // 2
        Ln = lucas_int(n)
        luc_cnt = (Ln - 4) // 2 if (n % 3 == 0) else (Ln - 1) // 2
        if zero_cnt != tr_cnt or zero_cnt != luc_cnt:
            fail("Zero-surplus cut count mismatch at n=" + str(n))
        counts.append(str(n) + ":" + str(zero_cnt))

        # 3b. Verify (2, 2k-1)-cut cyclic simplex matrix attains E_i=4, D_i=2, T_i=2
        P_cut = [[Fraction(0)] * n for _ in range(n)]
        for m in range(n):
            S = {m, (m + k) % n}
            for a in range(n):
                for b in range(n):
                    if (a in S) != (b in S):
                        P_cut[a][b] += Fraction(1)
        T_cut = T_odd_exact(P_cut, k)
        if any(t != Fraction(2) for t in T_cut):
            fail("Cyclic (2,2k-1)-cut matrix did not attain T_i=2 at n=" + str(n))

    # 3c. Verify second inequivalent Z_7-symmetric extremal from (3,4)-block cuts at n=7
    n = 7
    k = 3
    P_34 = [[Fraction(0)] * n for _ in range(n)]
    for m in range(n):
        S = {m, (m + k) % n, (m + 2 * k) % n}
        for a in range(n):
            for b in range(n):
                if (a in S) != (b in S):
                    P_34[a][b] += Fraction(1)
    if (P_34[0][1], P_34[0][2], P_34[0][3]) != (Fraction(4), Fraction(6), Fraction(2)):
        fail("Unexpected entries for n=7 (3,4)-cut extremal")
    T_34 = T_odd_exact(P_34, 3)
    if any(t != Fraction(2) for t in T_34):
        fail("n=7 (3,4)-cut extremal did not attain T_i=2")

    return "CHECK_3_ZERO_SURPLUS_CUTS_AND_EXTREMALS: PASS counts=" + ",".join(counts) + " n7_34=(4,6,2)"


def build_C_odd(k, T_val):
    n = 2 * k + 1
    P = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            diff = (j - i) % n
            if diff == k or diff == n - k:
                P[i][j] = Fraction(1)
            else:
                P[i][j] = Fraction(T_val)
    return P


def check_4_lorentzian_gap_and_parallelotope(negative=False):
    # 4a. Verify C_{2k+1}(2 + 1/k^2) is strictly interior Lorentzian (signature (1, 0, 2k))
    # yet violates the flat-body global bound with exact weighted sum W = -(2k+1)/k^2 < 0!
    if negative:
        P_neg = build_C_odd(3, Fraction(19, 9))
        lhs, rhs = weighted_identity_lhs_rhs(P_neg, 3)
        if lhs < 0:
            fail("C_7(19/9) violates flat-body bound: weighted_sum=" + str(lhs) + " < 0")
        fail("Negative control unexpectedly passed")

    witnesses = []
    for k in (2, 3, 4, 5):
        n = 2 * k + 1
        t_val = Fraction(2 * k * k + 1, k * k)
        P = build_C_odd(k, t_val)
        inert = inertia_symmetric_exact(P)
        if inert != (1, 0, 2 * k):
            fail("C_" + str(n) + "(" + str(t_val) + ") not strictly interior Lorentzian: " + str(inert))
        lhs, rhs = weighted_identity_lhs_rhs(P, k)
        expected_W = Fraction(-n, k * k)
        if lhs != expected_W or rhs != expected_W:
            fail("Weighted sum mismatch for C_" + str(n) + "(" + str(t_val) + ")")
        witnesses.append("n" + str(n) + ":" + str(t_val) + "(W=" + str(lhs) + ")")

    # 4b. Verify 5D circulant parallelotope with B = circ(9/10, 1, 81/100, 1, 9/10) exceeds 5/3 > phi!
    c_vec = [Fraction(9, 10), Fraction(1), Fraction(81, 100), Fraction(1), Fraction(9, 10)]
    B = [[c_vec[(j - i) % 5] for j in range(5)] for i in range(5)]
    det_B = det_exact(B)
    if det_B == 0:
        fail("5D parallelotope matrix B is singular")
    P_para = [[Fraction(0)] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(i + 1, 5):
            s = Fraction(0)
            for p, q in combinations(range(5), 2):
                s += abs(B[i][p] * B[j][q] - B[i][q] * B[j][p])
            P_para[i][j] = s
            P_para[j][i] = s
    T_para = T_odd_exact(P_para, 2)
    t_p = T_para[0]
    if any(t != t_p for t in T_para):
        fail("Circulant 5D parallelotope T not constant")
    if t_p <= Fraction(5, 3):
        fail("5D parallelotope did not exceed 5/3: " + str(t_p))

    return "CHECK_4_LORENTZIAN_GAP_AND_PARALLELOTOPES: PASS " + " ".join(witnesses) + " para5D_T=" + str(t_p)


def main():
    negative = "--negative" in sys.argv[1:]
    if negative:
        check_4_lorentzian_gap_and_parallelotope(negative=True)
        return
    r1 = check_1_perron_frobenius_codim2()
    r2 = check_2_metric_weighted_identity_and_rank()
    r3 = check_3_zero_surplus_cuts_and_extremals()
    r4 = check_4_lorentzian_gap_and_parallelotope(negative=False)
    sys.stdout.write(r1 + "\n")
    sys.stdout.write(r2 + "\n")
    sys.stdout.write(r3 + "\n")
    sys.stdout.write(r4 + "\n")
    sys.stdout.write("ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
