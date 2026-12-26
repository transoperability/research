#!/usr/bin/env python3
"""Exact rational verifier for:
  Ptolemaic Odd-Cycle Rigidity: A Unified 2*cos(pi/n) Barrier for Ellipsoids
  and Lorentzian-Squared Matrices, and Universal Parallelotope Escape (Version 1.0.2).

Pure standard-library exact Fraction/int arithmetic: zero floats, zero float()
calls, zero assert statements, Python 3.9+ and 3.12+ compatible.
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(2)


def exact_det(mat):
    """Exact determinant of an n x n matrix of Fractions via Gaussian elimination."""
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    sign = Fraction(1)
    det = Fraction(1)
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        det *= pv
        for r in range(col + 1, n):
            if A[r][col] != 0:
                fac = A[r][col] / pv
                for c in range(col + 1, n):
                    A[r][c] -= fac * A[col][c]
                A[r][col] = Fraction(0)
    return sign * det


def inertia_symmetric_exact(mat):
    """Exact (n_pos, n_zero, n_neg) inertia of a symmetric Fraction matrix
    via Bunch-Parlett 1x1 / 2x2 congruent diagonalization."""
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    n_pos = 0
    n_zero = 0
    n_neg = 0
    i = 0
    while i < n:
        piv_1 = -1
        for r in range(i, n):
            if A[r][r] != 0:
                piv_1 = r
                break
        if piv_1 != -1:
            if piv_1 != i:
                A[i], A[piv_1] = A[piv_1], A[i]
                for row in A:
                    row[i], row[piv_1] = row[piv_1], row[i]
            d = A[i][i]
            if d > 0:
                n_pos += 1
            else:
                n_neg += 1
            for r in range(i + 1, n):
                fac = A[r][i] / d
                if fac != 0:
                    for c in range(i + 1, n):
                        A[r][c] -= fac * A[i][c]
            for r in range(i + 1, n):
                A[r][i] = Fraction(0)
                A[i][r] = Fraction(0)
            i += 1
        else:
            piv_2 = None
            for r in range(i, n):
                for c in range(r + 1, n):
                    if A[r][c] != 0:
                        piv_2 = (r, c)
                        break
                if piv_2 is not None:
                    break
            if piv_2 is None:
                n_zero += (n - i)
                break
            r0, c0 = piv_2
            if r0 != i:
                A[i], A[r0] = A[r0], A[i]
                for row in A:
                    row[i], row[r0] = row[r0], row[i]
                if c0 == i:
                    c0 = r0
            if c0 != i + 1:
                A[i + 1], A[c0] = A[c0], A[i + 1]
                for row in A:
                    row[i + 1], row[c0] = row[c0], row[i + 1]
            # 2x2 off-diagonal block [[0, b], [b, 0]] has eigenvalues +b, -b
            b = A[i][i + 1]
            n_pos += 1
            n_neg += 1
            for r in range(i + 2, n):
                u = A[r][i]
                v = A[r][i + 1]
                if u != 0 or v != 0:
                    for c in range(i + 2, n):
                        A[r][c] -= (u * A[i + 1][c] + v * A[i][c]) / b
            for r in range(i + 2, n):
                A[r][i] = Fraction(0)
                A[r][i + 1] = Fraction(0)
                A[i][r] = Fraction(0)
                A[i + 1][r] = Fraction(0)
            i += 2
    return (n_pos, n_zero, n_neg)


def charpoly_APk_plus(k, x):
    """Exact det(x*I - A_{P_k}^+) for the k x k path-plus-loop matrix."""
    x = Fraction(x)
    p_prev = Fraction(1)
    p_curr = x
    for _ in range(2, k):
        p_prev, p_curr = p_curr, x * p_curr - p_prev
    return (x - 1) * p_curr - p_prev


def build_APk_plus_minus(k, x):
    """Build x*I - A_{P_k}^+ explicitly as a k x k Fraction matrix."""
    x = Fraction(x)
    M = [[Fraction(0) for _ in range(k)] for _ in range(k)]
    for i in range(k):
        M[i][i] = x
        if i + 1 < k:
            M[i][i + 1] = Fraction(-1)
            M[i + 1][i] = Fraction(-1)
    M[k - 1][k - 1] = x - 1
    return M


def bracket_cn(k):
    """Exact rational bracket (lo, hi) for c_n = 2*cos(pi/(2k+1)) via bisection
    on the largest root of det(x*I - A_{P_k}^+) in (1, 2)."""
    n = 2 * k + 1
    lo = Fraction(2) - Fraction(10, n * n)
    hi = Fraction(2)
    if charpoly_APk_plus(k, lo) >= 0:
        fail("Expected charpoly(lo) < 0 for k=%d" % k)
    if charpoly_APk_plus(k, hi) <= 0:
        fail("Expected charpoly(hi) > 0 for k=%d" % k)
    for _ in range(40):
        mid = (lo + hi) / 2
        if charpoly_APk_plus(k, mid) < 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def T_n_values(P, n):
    """Compute exact Fraction list [T_0^(n)(P), ..., T_{n-1}^(n)(P)]."""
    k = (n - 1) // 2
    vals = []
    for i in range(n):
        num = P[i][(i + 1) % n]
        for s in range(2, k + 1):
            num *= P[(i + s) % n][(i + s + k) % n]
        den = Fraction(1)
        for r in range(k):
            den *= P[(i - r) % n][(i - r + k) % n]
        if den <= 0:
            fail("Nonpositive denominator in T_i^(%d)" % n)
        vals.append(num / den)
    return vals


def gini_sum_exact(arr):
    s = sorted(arr)
    n = len(s)
    total = Fraction(0)
    for idx, val in enumerate(s):
        total += Fraction(2 * idx - n + 1) * val
    return total


def parallelotope_P_exact(V):
    """Exact projection-area matrix P_{ij}(Z) / 4 = sum_{p<q} |V[p][i]*V[q][j] - V[p][j]*V[q][i]|."""
    m = len(V)
    n = len(V[0])
    P = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for p in range(m):
        for q in range(p + 1, m):
            vp = V[p]
            vq = V[q]
            for i in range(n):
                for j in range(i + 1, n):
                    val = abs(vp[i] * vq[j] - vp[j] * vq[i])
                    P[i][j] += val
                    P[j][i] += val
    return P


def build_escape_parallelotope(k, eps):
    """Build V_n(eps) = J_n + eps * circ(x) where x_{k*m mod n} = z_m,
    z = (0, 0, 1, 2, ..., k, k-1, ..., 1)."""
    n = 2 * k + 1
    z = [0, 0] + list(range(1, k + 1)) + list(range(k - 1, 0, -1))
    x = [Fraction(0)] * n
    for m in range(n):
        x[(k * m) % n] = Fraction(z[m])
    V = []
    for p in range(n):
        row = [Fraction(1) + eps * x[(j - p) % n] for j in range(n)]
        V.append(row)
    return x, V


def check_1_perron_frobenius_and_chebyshev():
    """Verify A_{P_k}^+ characteristic polynomial, exact determinant agreement,
    and universal separation c_n < 2 - 2/(k*(k+1)) for k=2..6 (n=5..13)."""
    summary = []
    for k in range(2, 7):
        n = 2 * k + 1
        for test_x in [Fraction(0), Fraction(1), Fraction(3, 2), Fraction(2)]:
            d_mat = exact_det(build_APk_plus_minus(k, test_x))
            d_rec = charpoly_APk_plus(k, test_x)
            if d_mat != d_rec:
                fail("Charpoly mismatch at k=%d, x=%s" % (k, test_x))
        lo, hi = bracket_cn(k)
        par_lim = Fraction(2) - Fraction(2, k * (k + 1))
        if not (hi < par_lim):
            fail("Expected c_n < 2 - 2/(k(k+1)) at k=%d" % k)
        if charpoly_APk_plus(k, par_lim) <= 0:
            fail("Expected charpoly(par_lim) > 0 at k=%d" % k)
        summary.append("n%d:%s" % (n, par_lim))
    print("CHECK_1_PERRON_CHEBYSHEV_SPECTRUM: PASS limits=" + ",".join(summary))


def check_2_veronese_ellipsoid_and_lorentzian():
    """Verify exact Veronese rank-1 identity, Lorentzian inertia n_+(H)=1,
    strict sub-barrier bound T_i^(n)(E)^2 < c_n^2 for full-rank ellipsoids (n=5, 7),
    and a non-regular rank-2 ellipsoid witness (n=5) with strict inequality."""
    results = []
    configs = [
        (5, [
            [Fraction(1), Fraction(0), Fraction(1, 5), Fraction(0), Fraction(0)],
            [Fraction(3, 10), Fraction(19, 20), Fraction(0), Fraction(1, 5), Fraction(0)],
            [Fraction(-4, 5), Fraction(3, 5), Fraction(0), Fraction(0), Fraction(1, 5)],
            [Fraction(-4, 5), Fraction(-3, 5), Fraction(1, 7), Fraction(0), Fraction(0)],
            [Fraction(3, 10), Fraction(-19, 20), Fraction(0), Fraction(1, 7), Fraction(1, 7)],
        ]),
        (7, [
            [Fraction(1), Fraction(0), Fraction(1, 4), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(5, 8), Fraction(4, 5), Fraction(0), Fraction(1, 4), Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(-1, 5), Fraction(1), Fraction(0), Fraction(0), Fraction(1, 4), Fraction(0), Fraction(0)],
            [Fraction(-9, 10), Fraction(2, 5), Fraction(0), Fraction(0), Fraction(0), Fraction(1, 4), Fraction(0)],
            [Fraction(-9, 10), Fraction(-2, 5), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1, 4)],
            [Fraction(-1, 5), Fraction(-1), Fraction(1, 5), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(5, 8), Fraction(-4, 5), Fraction(0), Fraction(1, 5), Fraction(0), Fraction(0), Fraction(0)],
        ]),
    ]
    for n, U in configs:
        k = (n - 1) // 2
        if exact_det(U) == 0:
            fail("Expected full-rank ellipsoid matrix for n=%d" % n)
        A = [[sum(U[i][r] * U[j][r] for r in range(n)) for j in range(n)] for i in range(n)]
        H = [[A[i][i] * A[j][j] - A[i][j] * A[i][j] for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                frob_sq = Fraction(0)
                for p in range(n):
                    for q in range(n):
                        diff = U[i][p] * U[i][q] / A[i][i] - U[j][p] * U[j][q] / A[j][j]
                        frob_sq += diff * diff
                lhs = Fraction(2) * H[i][j]
                rhs = A[i][i] * A[j][j] * frob_sq
                if lhs != rhs:
                    fail("Veronese identity failed at n=%d, (%d,%d)" % (n, i, j))
        n_pos, n_zero, n_neg = inertia_symmetric_exact(H)
        if n_pos != 1:
            fail("Expected n_+(H)=1 for ellipsoid n=%d, got %d" % (n, n_pos))
        t_sq_vals = T_n_values(H, n)
        min_t_sq = min(t_sq_vals)
        lo, _hi = bracket_cn(k)
        if not (min_t_sq < lo * lo):
            fail("Full-rank ellipsoid n=%d did not satisfy strict sub-barrier bound" % n)
        results.append("n%d:npos=%d" % (n, n_pos))

    # Non-regular rank-2 ellipsoid witness (n=5): v_i = (1, i), i=0..4
    n_r2 = 5
    U_r2 = [[Fraction(1), Fraction(i)] for i in range(n_r2)]
    A_r2 = [[U_r2[i][0] * U_r2[j][0] + U_r2[i][1] * U_r2[j][1] for j in range(n_r2)] for i in range(n_r2)]
    n_pos_A, n_zero_A, n_neg_A = inertia_symmetric_exact(A_r2)
    if (n_pos_A, n_zero_A, n_neg_A) != (2, 3, 0):
        fail("Expected rank-2 PSD Gram matrix for v_i=(1,i), got inertia (%d,%d,%d)" % (n_pos_A, n_zero_A, n_neg_A))
    P_r2 = [[Fraction(abs(i - j)) for j in range(n_r2)] for i in range(n_r2)]
    H_r2 = [[A_r2[i][i] * A_r2[j][j] - A_r2[i][j] * A_r2[i][j] for j in range(n_r2)] for i in range(n_r2)]
    for i in range(n_r2):
        for j in range(n_r2):
            if H_r2[i][j] != P_r2[i][j] * P_r2[i][j]:
                fail("Rank-2 projection area identity failed at (%d,%d)" % (i, j))
    min_t_r2 = min(T_n_values(P_r2, n_r2))
    lo5, _hi5 = bracket_cn(2)
    if min_t_r2 != Fraction(1, 3) or not (min_t_r2 < lo5):
        fail("Rank-2 non-regular witness failed: min_T=%s" % min_t_r2)
    results.append("r2_n5:minT=%s" % min_t_r2)
    print("CHECK_2_VERONESE_ELLIPSOID_INERTIA: PASS " + " ".join(results))


def check_3_universal_parallelotope_escape():
    """Verify exact Gini limit 2 - 2/(k(k+1)) and explicit finite rational
    full-dimensional n-parallelotopes escaping the Ptolemaic/ellipsoid barrier
    for n = 5, 7, 9, 11 (including explicit Ptolemy violation and n_+(P^2) >= 2)."""
    out_parts = []
    for k in [2, 3, 4, 5]:
        n = 2 * k + 1
        x, _ = build_escape_parallelotope(k, Fraction(1, 10))
        y1 = [x[(i + 1) % n] - x[i] for i in range(n)]
        yk = [x[(i + k) % n] - x[i] for i in range(n)]
        g1 = gini_sum_exact(y1)
        gk = gini_sum_exact(yk)
        expected_g1 = Fraction(4 * k * k + 4 * k - 4)
        expected_gk = Fraction(2 * k * (k + 1))
        if g1 != expected_g1 or gk != expected_gk:
            fail("Gini closed form mismatch at k=%d: got %s/%s" % (k, g1, gk))
        eps = Fraction(1, 100 * k * k)
        _, V = build_escape_parallelotope(k, eps)
        det_V = exact_det(V)
        if det_V == 0:
            fail("Parallelotope generator matrix singular at n=%d" % n)
        P = parallelotope_P_exact(V)
        t_vals = T_n_values(P, n)
        t0 = t_vals[0]
        for tv in t_vals[1:]:
            if tv != t0:
                fail("Circulant symmetry broken at n=%d" % n)
        _lo, hi = bracket_cn(k)
        if not (t0 > hi):
            fail("Parallelotope at n=%d did not beat 2cos(pi/n): %s <= %s" % (n, t0, hi))
        violated = False
        for j in range(2, k + 1):
            a = 0
            b = k % n
            c = (2 * k) % n
            d = ((j + 1) * k) % n
            lhs = P[a][c] * P[b][d]
            rhs = P[a][b] * P[c][d] + P[a][d] * P[b][c]
            if lhs > rhs:
                violated = True
                break
        if not violated:
            fail("Expected explicit Ptolemy violation for parallelotope at n=%d" % n)
        H_sq = [[P[i][j] * P[i][j] for j in range(n)] for i in range(n)]
        n_pos, _n_zero, _n_neg = inertia_symmetric_exact(H_sq)
        if n_pos < 2:
            fail("Expected n_+(P^2) >= 2 for escaping parallelotope at n=%d, got %d" % (n, n_pos))
        out_parts.append("n%d:T=%s,npos=%d" % (n, t0, n_pos))
    print("CHECK_3_PARALLELOTOPE_ESCAPE: PASS " + " ".join(out_parts))


def check_negative_control():
    """Negative control: feed the escaping 5D parallelotope into the Ptolemaic
    2*cos(pi/5) barrier check and confirm exact rejection with exit code 2."""
    k = 2
    n = 5
    eps = Fraction(1, 400)
    _, V = build_escape_parallelotope(k, eps)
    P = parallelotope_P_exact(V)
    t0 = T_n_values(P, n)[0]
    _lo, hi = bracket_cn(k)
    if t0 > hi:
        fail("5D parallelotope Z_5(1/400) violates Ptolemaic barrier: T=%s > %s > 2cos(pi/5)" % (t0, hi))
    fail("Negative control unexpectedly passed")


def main():
    if "--negative" in sys.argv:
        check_negative_control()
        return
    check_1_perron_frobenius_and_chebyshev()
    check_2_veronese_ellipsoid_and_lorentzian()
    check_3_universal_parallelotope_escape()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
