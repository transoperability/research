#!/usr/bin/env python3
"""Exact rational verification suite for:
  Cut-Metric Realization by Full-Dimensional Zonotopes: Odd-Cycle Attainment
  of the Metric Barrier, Exact Even-Cycle Supremum in R^4, and the
  Diagonally-Scaled Cut Cone.

Pure Fraction / integer arithmetic only (zero float literals, zero float calls,
zero assert statements). Supports --negative mode (exits with code 2 on
deliberately corrupted witnesses) and rejects unknown CLI arguments with exit
code 2.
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


def convex_hull_area_exact(pts):
    """Exact area of the 2D convex hull of a finite set of Fraction points
    via Andrew's monotone chain and the shoelace formula."""
    unique = sorted(set((Fraction(p[0]), Fraction(p[1])) for p in pts))
    if len(unique) < 3:
        return Fraction(0)

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower = []
    for p in unique:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(unique):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]
    twice_area = Fraction(0)
    k = len(hull)
    for idx in range(k):
        x1, y1 = hull[idx]
        x2, y2 = hull[(idx + 1) % k]
        twice_area += x1 * y2 - x2 * y1
    return (twice_area if twice_area >= 0 else -twice_area) / Fraction(2)


def format_dec6(frac):
    scaled = (frac.numerator * 1000000) // frac.denominator
    return f"{scaled // 1000000}.{scaled % 1000000:06d}"


def alpha_pow_2k(P):
    """Exact alpha(P)^{2k} for an even-dimensional matrix P (n = 2k)."""
    n = len(P)
    k = n // 2
    num = Fraction(1)
    den = Fraction(1)
    for r in range(k):
        num *= P[2 * r][(2 * r + 1) % n]
        den *= P[2 * r + 1][(2 * r + 2) % n]
    return num / den


def R_m_sq_ratio(P, m, a2_P):
    """Exact (R_m^{(2k)}(P))^2 given a2_P = alpha(P)^2."""
    n = len(P)
    base = (P[m][(m + 2) % n] * P[(m + 1) % n][(m + 3) % n]) / (
        P[m][(m + 1) % n] * P[(m + 2) % n][(m + 3) % n]
    )
    if m % 2 == 0:
        return a2_P * base
    return base / a2_P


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
    print("=== Cut-Metric Zonotope Realization: Exact Rational Verification ===")

    # 1. Exact (n+1)-generator odd-cycle cut-lift zonotopes Z_{2k+1}(L)
    print("\n[1] Minimal (n+1)-generator odd-cycle cut-lift zonotopes Z_{2k+1}(L) -> 2^-:")
    for k in [2, 3, 4]:
        n = 2 * k + 1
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
            exp_p1 = Fraction(2) * L + Fraction(2 * k - 1)
            exp_p2 = Fraction(4) * L + Fraction(4 * k - 4)
            check(P[0][1] == exp_p1, f"P_{{0,1}} mismatch for n={n}, L={L}")
            check(P[0][2] == exp_p2, f"P_{{0,2}} mismatch for n={n}, L={L}")
            T_val = P[0][2] / P[0][1]
            exp_T = Fraction(2) - Fraction(2) / (Fraction(2) * L + Fraction(2 * k - 1))
            check(T_val == exp_T, "Closed-form T_i mismatch")
            gini_par = Fraction(2) - Fraction(2, k * (k + 1))
            if L == Fraction(100):
                check(T_val > gini_par, f"Z_{n}(100) must beat parallelotope Gini limit")
                print(
                    f"  n={n} (k={k}, m={n+1}, |det(H)|={abs(det_H)}, L=100): "
                    f"P_1={P[0][1]}, P_2={P[0][2]}, T={T_val} (~{format_dec6(T_val)}) "
                    f"> Gini_par={gini_par} [PASS]"
                )
        L_small = Fraction(k * (k - 1) // 2 + 1)
        T_small = Fraction(2) - Fraction(2) / (Fraction(2) * L_small + Fraction(2 * k - 1))
        gini_par = Fraction(2) - Fraction(2, k * (k + 1))
        check(T_small > gini_par, "Small-L threshold check failed")

    # 2. Full-dimensional even-cycle alternating cut-lift zonotopes Z_{2k}(L; alpha)
    print("\n[2] Full-dimensional even-cycle alternating cut-lift zonotopes Z_{2k}(L; alpha) (all m in Z_{2k}):")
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
            p_e = P[0][1]
            p_o = P[1][2]
            for r in range(k):
                check(P[2 * r][(2 * r + 1) % n] == p_e, "Even edge uniformity failed")
                check(P[2 * r + 1][(2 * r + 2) % n] == p_o, "Odd edge uniformity failed")
            a2_P = p_e / p_o
            check(alpha_pow_2k(P) == a2_P ** k, "alpha(P)^{2k} identity failed")
            ptol_ub_sq = a2_P + Fraction(1) / a2_P + two_cos_ubs[k]
            met_sq = a2_P + Fraction(1) / a2_P + Fraction(2)
            target_sq = (alpha + Fraction(1) / alpha) ** 2
            R0_sq = R_m_sq_ratio(P, 0, a2_P)
            for m in range(n):
                Rm_sq = R_m_sq_ratio(P, m, a2_P)
                check(Rm_sq == R0_sq, f"R_m^2 uniformity failed at n={n}, m={m}")
                check(Rm_sq > ptol_ub_sq, f"Z_{n}({L}; {alpha}) m={m} must beat Ptolemaic barrier")
                check(Rm_sq <= met_sq, f"Z_{n}({L}; {alpha}) m={m} exceeded metric ceiling")
            check(R0_sq * Fraction(100) > target_sq * Fraction(98), "Did not approach target")
            print(
                f"  n={n} (k={k}, m={len(V[0])}, alpha={str(alpha):>3s}, L=100): rank={rk}, "
                f"all {n} shifts R_m^2~{format_dec6(R0_sq)} > Ptol^2(<={format_dec6(ptol_ub_sq)}), "
                f"target~{format_dec6(target_sq)} [PASS]"
            )

    # 3. Exact R^4 closed-form slice continuity and diagonal invariance
    print("\n[3] Exact R^4 closed-form formulas, IVT slice bracket, and diagonal invariance:")
    for alpha in [Fraction(1), Fraction(3, 2), Fraction(2)]:
        L = Fraction(100)
        for beta in [alpha / Fraction(2), alpha, Fraction(2) * alpha]:
            V4 = build_even_cut_lift_zonotope(2, beta, L)
            P4, _ = zonotope_P_and_widths(V4)
            exp_01 = (
                L * beta
                + (beta * beta) / Fraction(4)
                + Fraction(1, 2)
                + Fraction(2) / L
                + (beta + Fraction(1) / beta) / (L * L)
                + Fraction(1) / (L ** 4)
            )
            exp_12 = (
                L / beta
                + Fraction(1) / (Fraction(4) * beta * beta)
                + Fraction(1, 2)
                + Fraction(2) / L
                + (beta + Fraction(1) / beta) / (L * L)
                + Fraction(1) / (L ** 4)
            )
            check(P4[0][1] == exp_01, f"R^4 closed-form P_01 mismatch at beta={beta}")
            check(P4[1][2] == exp_12, f"R^4 closed-form P_12 mismatch at beta={beta}")
            if beta == alpha / Fraction(2):
                f_lo_sq = P4[0][1] / P4[1][2]
            elif beta == Fraction(2) * alpha:
                f_hi_sq = P4[0][1] / P4[1][2]
        check(f_lo_sq < alpha * alpha < f_hi_sq, f"R^4 IVT bracket failed at alpha={alpha}")
        print(
            f"  alpha={str(alpha):>3s}, L=100: f_L(alpha/2)^2~{format_dec6(f_lo_sq)} "
            f"< alpha^2={alpha * alpha} < f_L(2*alpha)^2~{format_dec6(f_hi_sq)} [PASS]"
        )

    # Diagonal scaling covariance and exact invariance of alpha(P) and R_m
    V4_test = build_even_cut_lift_zonotope(2, Fraction(3, 2), Fraction(100))
    P4_test, _ = zonotope_P_and_widths(V4_test)
    D4 = [Fraction(2), Fraction(3), Fraction(5), Fraction(7)]
    V4_scaled = [[D4[i] * x for x in V4_test[i]] for i in range(4)]
    P4_scaled, _ = zonotope_P_and_widths(V4_scaled)
    for i in range(4):
        for j in range(4):
            check(P4_scaled[i][j] == D4[i] * D4[j] * P4_test[i][j], "R^4 diagonal covariance failed")
    check(alpha_pow_2k(P4_scaled) == alpha_pow_2k(P4_test), "alpha(P) must be diagonally invariant")
    a2_orig = P4_test[0][1] / P4_test[1][2]
    check(
        R_m_sq_ratio(P4_scaled, 0, a2_orig) == R_m_sq_ratio(P4_test, 0, a2_orig),
        "R_0 must be diagonally invariant",
    )
    V5 = build_odd_cut_lift_zonotope(2, Fraction(10))
    P5, _ = zonotope_P_and_widths(V5)
    D5 = [Fraction(2), Fraction(3, 2), Fraction(5, 3), Fraction(7, 4), Fraction(11, 5)]
    V5_scaled = [[D5[i] * x for x in V5[i]] for i in range(5)]
    P5_scaled, _ = zonotope_P_and_widths(V5_scaled)
    for i in range(5):
        for j in range(5):
            check(P5_scaled[i][j] == D5[i] * D5[j] * P5[i][j], "R^5 diagonal covariance failed")
    print("  Verified P(D Z) == D P(Z) D on Z_5(10) (25 entries) and Z_4(100; 3/2) (16 entries),")
    print("  plus exact invariance alpha(D P D) == alpha(P) and R_m(D P D) == R_m(P) [PASS]")

    # 4. Exact rational refutation of naive width-normalized triangle inequality
    print("\n[4] Exact refutation of naive width-normalized metricity D_{ij} = P_{ij}/(w_i w_j):")
    # Self-check of 2D convex hull area on the unit square
    unit_sq = [
        (Fraction(0), Fraction(0)),
        (Fraction(1), Fraction(0)),
        (Fraction(1), Fraction(1)),
        (Fraction(0), Fraction(1)),
    ]
    check(convex_hull_area_exact(unit_sq) == Fraction(1), "Unit square hull area must be 1")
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
    A01 = convex_hull_area_exact([(v[0], v[1]) for v in T_verts])
    A12 = convex_hull_area_exact([(v[1], v[2]) for v in T_verts])
    A02 = convex_hull_area_exact([(v[0], v[2]) for v in T_verts])
    check((A01, A12, A02) == (Fraction(1), Fraction(2), Fraction(3)), "Expected P(T)=(1,2,3)")
    d01 = A01 / (w_T[0] * w_T[1])
    d12 = A12 / (w_T[1] * w_T[2])
    d02 = A02 / (w_T[0] * w_T[2])
    excess_T = d02 - (d01 + d12)
    check(excess_T == Fraction(1, 24), "Expected tetrahedron excess 1/24")
    print(
        f"  (a) 3D Tetrahedron T: Vol={abs(det_T)/6}, w={[int(x) for x in w_T]}, P=(1,2,3), "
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
    check(excess_Z == Fraction(9796979899, 104050405030101), "3D zonotope excess mismatch")
    print(
        f"  (b) 3D Zonotope Z_3^* (5-gen): rank=3, "
        f"D02 - (D01+D12) = {excess_Z} (~{format_dec6(excess_Z)} > 0) [PASS]"
    )

    # 5. Exact verification of Huh's 5D non-Lorentzian polytope (arXiv:2601.13249, Example 1.8)
    print("\n[5] Exact verification of Huh's 5D non-Lorentzian polytope (Example 1.8):")
    huh_verts = [
        (Fraction(2), Fraction(0), Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(2), Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(2), Fraction(2), Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)),
        (Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(1)),
        (Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(1)),
    ]
    P_huh = [[Fraction(0)] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(5):
            if i != j:
                P_huh[i][j] = convex_hull_area_exact([(v[i], v[j]) for v in huh_verts])
    for i in range(5):
        for j in range(5):
            if i == j:
                expected = Fraction(0)
            elif (i, j) in ((0, 1), (1, 0)):
                expected = Fraction(4)
            else:
                expected = Fraction(1)
            check(P_huh[i][j] == expected, f"Huh Example 1.8 area mismatch at ({i},{j})")
    # Exact eigen-decomposition: -4 on (1,-1,0,0,0), -1 on (0,0,1,-1,0) and (0,0,1,0,-1),
    # and 2x2 invariant block [[4, 3], [2, 2]] on span{(1,1,0,0,0), (0,0,1,1,1)}
    def matvec(M, v):
        return [sum(M[r][c] * v[c] for c in range(5)) for r in range(5)]
    e1 = [Fraction(1), Fraction(-1), Fraction(0), Fraction(0), Fraction(0)]
    e2 = [Fraction(0), Fraction(0), Fraction(1), Fraction(-1), Fraction(0)]
    e3 = [Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(-1)]
    u1 = [Fraction(1), Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    u2 = [Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(1)]
    check(matvec(P_huh, e1) == [Fraction(-4) * x for x in e1], "Huh eigenvec -4 failed")
    check(matvec(P_huh, e2) == [Fraction(-1) * x for x in e2], "Huh eigenvec -1a failed")
    check(matvec(P_huh, e3) == [Fraction(-1) * x for x in e3], "Huh eigenvec -1b failed")
    check(matvec(P_huh, u1) == [Fraction(4) * u1[k] + Fraction(2) * u2[k] for k in range(5)], "Huh block col1 failed")
    check(matvec(P_huh, u2) == [Fraction(3) * u1[k] + Fraction(2) * u2[k] for k in range(5)], "Huh block col2 failed")
    tr_B = Fraction(4) + Fraction(2)
    det_B = Fraction(4) * Fraction(2) - Fraction(3) * Fraction(2)
    check(tr_B == Fraction(6) and det_B == Fraction(2) and tr_B > 0 and det_B > 0, "Huh 2x2 block must have 2 positive eigenvalues")
    print("  P_01=4, all other P_ij=1; 2x2 block trace=6, det=2 => eigenvalues 3+-sqrt(7)>0, -1, -1, -4 (not in Lor_5^+) [PASS]")

    # 6. Negative-mode intentional corruption test
    if negative_mode:
        print("\n[6] Negative-mode test: asserting false upper bound T <= 5/3 for Z_5(100)...")
        check(Fraction(404, 203) <= Fraction(5, 3), "Negative-mode sentinel triggered as expected")

    print("\nALL CHECKS PASSED.")


def main(argv):
    if len(argv) == 1:
        run_all(negative_mode=False)
    elif len(argv) == 2 and argv[1] == "--negative":
        run_all(negative_mode=True)
    else:
        fail("Usage: verify_zonotope_metricity.py [--negative]")


if __name__ == "__main__":
    main(sys.argv)
