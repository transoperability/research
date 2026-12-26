#!/usr/bin/env python3
"""Exact rational (5-ZERO) verification suite for:
  Cut-Metric Realization by Full-Dimensional Zonotopes: Exact Odd- and
  Even-Cycle Suprema and the Diagonally-Scaled Cut Cone Inside the
  Projection-Area Closure.

Pure Fraction / integer arithmetic only (zero float literals, zero float calls,
zero assert statements). Supports --negative mode (exits with code 2 on
deliberately corrupted witnesses).
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(2)


def check(cond, msg):
    if not cond:
        fail(msg)


def rank_exact(M):
    """Exact rank of an n x m Fraction matrix via Gaussian elimination."""
    n = len(M)
    m = len(M[0])
    A = [row[:] for row in M]
    rk = 0
    for col in range(m):
        piv = None
        for r in range(rk, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv_p = Fraction(1) / A[rk][col]
        for r in range(rk + 1, n):
            if A[r][col] != 0:
                fac = A[r][col] * inv_p
                for c in range(col, m):
                    A[r][c] -= fac * A[rk][c]
        rk += 1
        if rk == n:
            break
    return rk


def det_exact(M):
    """Exact determinant of a square Fraction matrix."""
    n = len(M)
    A = [row[:] for row in M]
    det = Fraction(1)
    for i in range(n):
        piv = None
        for r in range(i, n):
            if A[r][i] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        det *= A[i][i]
        inv_p = Fraction(1) / A[i][i]
        for r in range(i + 1, n):
            if A[r][i] != 0:
                fac = A[r][i] * inv_p
                for c in range(i + 1, n):
                    A[r][c] -= fac * A[i][c]
                A[r][i] = Fraction(0)
    return det


def zonotope_P_and_widths(V):
    """Exact projection-area matrix P and coordinate widths w_i = ||row_i||_1."""
    n = len(V)
    m = len(V[0])
    widths = [sum((abs(x) for x in V[i]), Fraction(0)) for i in range(n)]
    P = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            s = Fraction(0)
            for a in range(m):
                for b in range(a + 1, m):
                    det = V[i][a] * V[j][b] - V[i][b] * V[j][a]
                    s += det if det >= 0 else -det
            P[i][j] = s
            P[j][i] = s
    return P, widths


def area2d_four_points_exact(pts):
    """Exact area of conv(p0, p1, p2, p3) in R^2 = (t0 + t1 + t2 + t3) / 4."""
    def twice_tri(a, b, c):
        val = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return val if val >= 0 else -val

    t0 = twice_tri(pts[1], pts[2], pts[3])
    t1 = twice_tri(pts[0], pts[2], pts[3])
    t2 = twice_tri(pts[0], pts[1], pts[3])
    t3 = twice_tri(pts[0], pts[1], pts[2])
    return (t0 + t1 + t2 + t3) / Fraction(4)


def format_dec6(frac):
    scaled = (frac.numerator * 1000000) // frac.denominator
    return f"{scaled // 1000000}.{scaled % 1000000:06d}"


def build_odd_cut_lift_zonotope(k, L):
    """Full-dimensional (2k+2)-generator zonotope Z_{2k+1}(L) in R^{2k+1}."""
    n = 2 * k + 1
    cols = [[L] * n]
    for s in range(n):
        col = [Fraction(1) if ((i - s) % n) < k else Fraction(0) for i in range(n)]
        cols.append(col)
    return [[cols[c][r] for c in range(n + 1)] for r in range(n)]


def build_even_cut_lift_zonotope(k, alpha, L):
    """Full-dimensional zonotope Z_{2k}(L; alpha) in R^{2k} lifting the alternating
    2k-cycle shortest-path metric with L^{-2} I_{2k} full-rank stabilizer."""
    n = 2 * k
    S = k * (alpha + Fraction(1) / alpha)
    pos = [Fraction(0)]
    for i in range(n - 1):
        pos.append(pos[-1] + (alpha if i % 2 == 0 else Fraction(1) / alpha))
    half_S = S / Fraction(2)
    bps = sorted(set([p % half_S for p in pos]))
    bps.append(half_S)
    cols = [[L] * n]
    for idx in range(len(bps) - 1):
        mid = (bps[idx] + bps[idx + 1]) / Fraction(2)
        w_cut = (bps[idx + 1] - bps[idx]) / Fraction(2)
        h = [Fraction(1) if (mid <= p < mid + half_S) else Fraction(0) for p in pos]
        hbar = [Fraction(1) - val for val in h]
        cols.append([w_cut * val for val in h])
        cols.append([w_cut * val for val in hbar])
    stab = Fraction(1) / (L * L)
    for i in range(n):
        col = [stab if r == i else Fraction(0) for r in range(n)]
        cols.append(col)
    return [[cols[c][r] for c in range(len(cols))] for r in range(n)]


def run_all(negative_mode=False):
    print("=== SELF-25357858-ZONOTOPE: 5-ZERO Exact Rational Verification ===")

    # 1. Exact (n+1)-generator odd-cycle cut-lift zonotopes Z_{2k+1}(L)
    print("\n[1] Minimal (n+1)-generator odd-cycle cut-lift zonotopes Z_{2k+1}(L) -> 2^-:")
    for k in [2, 3, 4]:
        n = 2 * k + 1
        # Verify det(H_n) != 0 directly for the n half-cycle vectors
        H_n = [
            [Fraction(1) if ((i - s) % n) < k else Fraction(0) for s in range(n)]
            for i in range(n)
        ]
        det_H = det_exact(H_n)
        check(det_H != 0, f"H_{n} must be nonsingular")
        for L in [Fraction(2), Fraction(10), Fraction(100), Fraction(1000)]:
            V = build_odd_cut_lift_zonotope(k, L)
            rk = rank_exact(V)
            check(rk == n, f"Z_{n}({L}) must be full-dimensional")
            P, _ = zonotope_P_and_widths(V)
            # Exact closed-form formulas: P_{0,1} = 2L + 2k - 1, P_{0,2} = 4L + 4k - 4
            exp_p1 = Fraction(2) * L + Fraction(2 * k - 1)
            exp_p2 = Fraction(4) * L + Fraction(4 * k - 4)
            check(P[0][1] == exp_p1, f"P_{{0,1}} mismatch for n={n}, L={L}")
            check(P[0][2] == exp_p2, f"P_{{0,2}} mismatch for n={n}, L={L}")
            T_val = P[0][2] / P[0][1]
            exp_T = Fraction(2) - Fraction(2) / (Fraction(2) * L + Fraction(2 * k - 1))
            check(T_val == exp_T, "Closed-form T_i mismatch")
            # Check surpassing parallelotope Gini limit 2 - 2/(k(k+1)) when L = 100
            gini_par = Fraction(2) - Fraction(2, k * (k + 1))
            if L == Fraction(100):
                check(T_val > gini_par, f"Z_{n}(100) must beat parallelotope Gini limit")
                print(
                    f"  n={n} (k={k}, m={n+1}, |det(H)|={abs(det_H)}, L=100): "
                    f"P_1={P[0][1]}, P_2={P[0][2]}, T={T_val} (~{format_dec6(T_val)}) "
                    f"> Gini_par={gini_par} [PASS]"
                )
        # Also verify small-L beating of parallelotope Gini limit at L = k*(k-1)//2 + 1
        L_small = Fraction(k * (k - 1) // 2 + 1)
        T_small = Fraction(2) - Fraction(2) / (Fraction(2) * L_small + Fraction(2 * k - 1))
        gini_par = Fraction(2) - Fraction(2, k * (k + 1))
        check(T_small > gini_par, "Small-L threshold check failed")

    # 2. Full-dimensional even-cycle alternating cut-lift zonotopes Z_{2k}(L; alpha)
    print("\n[2] Full-dimensional even-cycle alternating cut-lift zonotopes Z_{2k}(L; alpha):")
    # Rigorous rational upper bounds on 2*cos(pi/k) to verify strict escape above Ptolemaic barrier
    two_cos_ubs = {
        2: Fraction(0),
        3: Fraction(1),
        4: Fraction(1414214, 1000000),
    }
    check(two_cos_ubs[4] ** 2 > Fraction(2), "sqrt(2) upper bound check failed")

    for k in [2, 3, 4]:
        n = 2 * k
        for alpha in [Fraction(1), Fraction(3, 2), Fraction(2)]:
            L = Fraction(100)
            V = build_even_cut_lift_zonotope(k, alpha, L)
            rk = rank_exact(V)
            check(rk == n, f"Z_{n}({L}; {alpha}) must be full-dimensional")
            P, _ = zonotope_P_and_widths(V)
            # Verify alternating edge uniformity across r in Z_k
            p_e = P[0][1]
            p_o = P[1][2]
            for r in range(k):
                check(P[2 * r][(2 * r + 1) % n] == p_e, "Even edge uniformity failed")
                check(P[2 * r + 1][(2 * r + 2) % n] == p_o, "Odd edge uniformity failed")
            a2_P = p_e / p_o
            R_sq = (P[0][2] * P[1][3]) / (p_e * p_o)
            # Must strictly exceed even-cycle Ptolemaic barrier a2_P + 1/a2_P + 2cos(pi/k)
            ptol_ub_sq = a2_P + Fraction(1) / a2_P + two_cos_ubs[k]
            check(R_sq > ptol_ub_sq, f"Z_{n}({L}; {alpha}) must beat Ptolemaic barrier")
            # Must lie below metric ceiling (alpha_P + alpha_P^-1)^2
            met_sq = a2_P + Fraction(1) / a2_P + Fraction(2)
            check(R_sq <= met_sq, "Exceeded metric ceiling")
            target_sq = (alpha + Fraction(1) / alpha) ** 2
            check(R_sq * Fraction(100) > target_sq * Fraction(98), "Did not approach target")
            print(
                f"  n={n} (k={k}, m={len(V[0])}, alpha={str(alpha):>3s}, L=100): rank={rk}, "
                f"R^2~{format_dec6(R_sq)} > Ptol^2(<={format_dec6(ptol_ub_sq)}), "
                f"target (alpha+1/alpha)^2~{format_dec6(target_sq)} [PASS]"
            )

    # 3. Diagonal scaling covariance P(D Z) = D P(Z) D
    print("\n[3] Exact diagonal scaling covariance P(D Z) = D P(Z) D:")
    V5 = build_odd_cut_lift_zonotope(2, Fraction(10))
    P5, _ = zonotope_P_and_widths(V5)
    D_diag = [Fraction(2), Fraction(3, 2), Fraction(5, 3), Fraction(7, 4), Fraction(11, 5)]
    V5_scaled = [[D_diag[i] * x for x in V5[i]] for i in range(5)]
    P5_scaled, _ = zonotope_P_and_widths(V5_scaled)
    for i in range(5):
        for j in range(5):
            check(P5_scaled[i][j] == D_diag[i] * D_diag[j] * P5[i][j], "Diagonal covariance failed")
    print("  Verified P(D Z_5(10)) == D P(Z_5(10)) D entrywise across all 25 entries [PASS]")

    # 4. Exact rational refutation of naive width-normalized triangle inequality
    print("\n[4] Exact refutation of naive width-normalized metricity D_{ij} = P_{ij}/(w_i w_j):")
    # (a) 3D integer tetrahedron T
    T_verts = [
        (Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(2), Fraction(4)),
        (Fraction(2), Fraction(3), Fraction(4)),
    ]
    det_T = det_exact([list(T_verts[1]), list(T_verts[2]), list(T_verts[3])])
    check(det_T != 0, "Tetrahedron T must be full-dimensional")
    w_T = [max(v[c] for v in T_verts) - min(v[c] for v in T_verts) for c in range(3)]
    A01 = area2d_four_points_exact([(v[0], v[1]) for v in T_verts])
    A12 = area2d_four_points_exact([(v[1], v[2]) for v in T_verts])
    A02 = area2d_four_points_exact([(v[0], v[2]) for v in T_verts])
    d01 = A01 / (w_T[0] * w_T[1])
    d12 = A12 / (w_T[1] * w_T[2])
    d02 = A02 / (w_T[0] * w_T[2])
    excess_T = d02 - (d01 + d12)
    check(excess_T == Fraction(1, 24), "Expected tetrahedron excess 1/24")
    print(
        f"  (a) 3D Tetrahedron T: Vol={abs(det_T)/6}, w={w_T}, P=(1,2,3), "
        f"D02={d02} > D01+D12={d01+d12} (excess={excess_T}) [PASS]"
    )

    # (b) Explicit 3D zonotope (5 generators, full rank 3) violating width-normalized triangle inequality
    V3_z = [
        [Fraction(100), Fraction(1), Fraction(0), Fraction(1, 10000), Fraction(0)],
        [Fraction(100), Fraction(1), Fraction(1), Fraction(0), Fraction(1, 10000)],
        [Fraction(100), Fraction(0), Fraction(1), Fraction(0), Fraction(0)],
    ]
    check(rank_exact(V3_z) == 3, "3D zonotope witness must be full-dimensional")
    P3_z, w3_z = zonotope_P_and_widths(V3_z)
    dz01 = P3_z[0][1] / (w3_z[0] * w3_z[1])
    dz12 = P3_z[1][2] / (w3_z[1] * w3_z[2])
    dz02 = P3_z[0][2] / (w3_z[0] * w3_z[2])
    excess_Z = dz02 - (dz01 + dz12)
    check(excess_Z > Fraction(0), "3D zonotope witness must strictly violate width-metricity")
    print(
        f"  (b) 3D Zonotope Z_3^* (5-gen): rank=3, "
        f"D02 - (D01+D12) = {excess_Z} (~{format_dec6(excess_Z)} > 0) [PASS]"
    )

    # 5. Negative-mode intentional corruption test
    if negative_mode:
        print("\n[5] Negative-mode test: asserting false upper bound T <= 5/3 for Z_5(100)...")
        check(Fraction(404, 203) <= Fraction(5, 3), "Negative-mode sentinel triggered as expected")

    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    run_all(negative_mode=neg)
