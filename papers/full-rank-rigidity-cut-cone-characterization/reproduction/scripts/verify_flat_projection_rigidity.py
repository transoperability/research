#!/usr/bin/env python3
"""
Exact rational verifier for:
  "Full-Rank Rigidity and Cut-Cone Characterization of Flat Coordinate Projection Volumes"

Pure Python standard library (fractions.Fraction, zero floats, zero assert).
Compatible with Python 3.9+ and 3.12+, dual-mode (-I -B and -I -B -O) identical output.
Use --negative to run the degenerate-boundary negative control (exits with status 2).
"""

import sys
from fractions import Fraction
from itertools import combinations


def bareiss_det(mat):
    """Exact determinant of a square matrix of Fractions via fraction-free Bareiss."""
    n = len(mat)
    if n == 0:
        return Fraction(1)
    M = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    prev_pivot = Fraction(1)
    for k in range(n - 1):
        if M[k][k] == 0:
            swap_row = None
            for r in range(k + 1, n):
                if M[r][k] != 0:
                    swap_row = r
                    break
            if swap_row is None:
                return Fraction(0)
            M[k], M[swap_row] = M[swap_row], M[k]
            sign = -sign
        pivot = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * pivot - M[i][k] * M[k][j]) / prev_pivot
        prev_pivot = pivot
    return sign * M[n - 1][n - 1]


def matrix_rank(rows):
    """Exact rank of a matrix of Fractions via Gaussian elimination."""
    if not rows:
        return 0
    M = [[Fraction(x) for x in r] for r in rows]
    m, n = len(M), len(M[0])
    rank = 0
    for col in range(n):
        pivot = None
        for r in range(rank, m):
            if M[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            continue
        M[rank], M[pivot] = M[pivot], M[rank]
        pv = M[rank][col]
        for j in range(col, n):
            M[rank][j] /= pv
        for r in range(m):
            if r != rank and M[r][col] != 0:
                factor = M[r][col]
                for j in range(col, n):
                    M[r][j] -= factor * M[rank][j]
        rank += 1
    return rank


def cut_matrix(n, subset):
    """Return the n x n cut semimetric delta(subset) over {0, ..., n-1}."""
    S = set(subset)
    M = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if (i in S) != (j in S):
                M[i][j] = Fraction(1)
    return M


def cut_vector(n, subset):
    """Return u_A in 1_n^perp with u_A[i] = 1/2 (i in A) or -1/2 (i not in A), projected to 1_n^perp."""
    S = set(subset)
    raw = [Fraction(1, 2) if i in S else Fraction(-1, 2) for i in range(n)]
    mean = sum(raw) / Fraction(n)
    return [x - mean for x in raw]


def quad_form(M, v):
    n = len(v)
    total = Fraction(0)
    for i in range(n):
        for j in range(n):
            total += v[i] * M[i][j] * v[j]
    return total


def is_neg_def_on_1perp(M):
    """Check M|_{1_n^perp} < 0 via Sylvester's criterion on the standard basis e_i - e_n."""
    n = len(M)
    # Basis vectors b_k = e_k - e_{n-1} for k = 0, ..., n-2
    G = [[Fraction(0)] * (n - 1) for _ in range(n - 1)]
    for a in range(n - 1):
        for b in range(n - 1):
            G[a][b] = M[a][b] - M[a][n - 1] - M[n - 1][b] + M[n - 1][n - 1]
    minors = []
    for k in range(1, n):
        sub = [[G[i][j] for j in range(k)] for i in range(k)]
        d = bareiss_det(sub)
        minors.append(d)
        # Negative definite iff (-1)^k * d > 0
        expected_sign = -1 if (k % 2 == 1) else 1
        if expected_sign * d <= 0:
            return False, minors
    return True, minors


def check_1_cut_cone_and_abel():
    """Verify star-extension identity and Abel-summation negative-type identity."""
    # Star-extension test for n = 4, 5, 6
    star_cases = [
        (4, [([1], Fraction(2)), ([1, 2], Fraction(3))], Fraction(1, 3)),
        (5, [([1], Fraction(1)), ([1, 2], Fraction(2)), ([1, 2, 3], Fraction(5, 2))], Fraction(1, 4)),
        (6, [([1], Fraction(1)), ([2], Fraction(2)), ([1, 2], Fraction(1)), ([1, 2, 3], Fraction(3)), ([1, 2, 3, 4], Fraction(1))], Fraction(1, 6)),
    ]
    for n, cuts_on_tail, eps in star_cases:
        # Build M on {1, ..., n-1}
        M_tail = [[Fraction(0)] * n for _ in range(n)]
        lam_sum = Fraction(0)
        for A, lam in cuts_on_tail:
            lam_sum += lam
            C = cut_matrix(n, A)
            for i in range(1, n):
                for j in range(1, n):
                    M_tail[i][j] += lam * C[i][j]
        # Build Q^(eps) directly
        Q_direct = [[Fraction(0)] * n for _ in range(n)]
        inv_eps = Fraction(1) / eps
        for j in range(1, n):
            Q_direct[0][j] = inv_eps
            Q_direct[j][0] = inv_eps
        for i in range(1, n):
            for j in range(1, n):
                Q_direct[i][j] = M_tail[i][j]
        # Build Q^(eps) via star-extension cut decomposition
        c0 = inv_eps - lam_sum / Fraction(2)
        if c0 <= 0:
            return False, f"Star-extension c0 <= 0 for n={n}"
        Q_decomp = [[Fraction(0)] * n for _ in range(n)]
        C0 = cut_matrix(n, [0])
        for i in range(n):
            for j in range(n):
                Q_decomp[i][j] += c0 * C0[i][j]
        cut_vecs = [cut_vector(n, [0])]
        for A, lam in cuts_on_tail:
            CA = cut_matrix(n, A)
            CA0 = cut_matrix(n, [0] + list(A))
            cut_vecs.append(cut_vector(n, A))
            cut_vecs.append(cut_vector(n, [0] + list(A)))
            for i in range(n):
                for j in range(n):
                    Q_decomp[i][j] += (lam / Fraction(2)) * (CA[i][j] + CA0[i][j])
        if Q_direct != Q_decomp:
            return False, f"Star-extension matrix mismatch for n={n}"
        rk = matrix_rank(cut_vecs)
        if rk != n - 1:
            return False, f"Star-extension cut rank {rk} != {n - 1}"
        # Verify Abel summation on a test vector v in 1_n^perp
        v = [Fraction(i + 1) for i in range(n - 1)]
        v.append(-sum(v))
        lhs = quad_form(Q_decomp, v)
        rhs = Fraction(0)
        u0 = cut_vector(n, [0])
        rhs += -2 * c0 * (sum(u0[i] * v[i] for i in range(n)) ** 2)
        for A, lam in cuts_on_tail:
            uA = cut_vector(n, A)
            uA0 = cut_vector(n, [0] + list(A))
            rhs += -2 * (lam / Fraction(2)) * (sum(uA[i] * v[i] for i in range(n)) ** 2)
            rhs += -2 * (lam / Fraction(2)) * (sum(uA0[i] * v[i] for i in range(n)) ** 2)
        if lhs != rhs or lhs >= 0:
            return False, f"Abel summation failed for n={n}"
    return True, "PASS (star-extension & Abel summation exact for n=4,5,6)"


def check_2_full_rank_rigidity():
    """Verify full-rank rigidity det != 0 and signature (1,0,n-1) for line metrics and bordered cuts."""
    for n in [4, 5, 6]:
        # 1. Line metric on distinct rational points
        ts = [Fraction(i * i + i, 2) for i in range(n)]
        D = [[abs(ts[i] - ts[j]) for j in range(n)] for i in range(n)]
        det_D = bareiss_det(D)
        # Closed-form formula: (-1)^(n-1) * 2^(n-2) * (t_{n-1}-t_0) * prod(t_{i+1}-t_i)
        prod_adj = Fraction(1)
        for i in range(n - 1):
            prod_adj *= (ts[i + 1] - ts[i])
        expected = ((-1) ** (n - 1)) * (2 ** (n - 2)) * (ts[-1] - ts[0]) * prod_adj
        if det_D != expected or det_D == 0:
            return False, f"Line metric det mismatch for n={n}"
        nd, _ = is_neg_def_on_1perp(D)
        if not nd:
            return False, f"Line metric not neg-def on 1^perp for n={n}"
        # 2. Bordered line metric Q = [[0, 1^T], [1, D_tail]]
        ts_tail = [Fraction(i + 1) for i in range(n - 1)]
        D_tail = [[abs(ts_tail[i] - ts_tail[j]) for j in range(n - 1)] for i in range(n - 1)]
        det_tail = bareiss_det(D_tail)
        Q = [[Fraction(0)] * n for _ in range(n)]
        for j in range(1, n):
            Q[0][j] = Fraction(1)
            Q[j][0] = Fraction(1)
        for i in range(n - 1):
            for j in range(n - 1):
                Q[i + 1][j + 1] = D_tail[i][j]
        det_Q = bareiss_det(Q)
        expected_Q = -det_tail * Fraction(2) / (ts_tail[-1] - ts_tail[0])
        if det_Q != expected_Q or det_Q == 0:
            return False, f"Bordered line metric det mismatch for n={n}"
    return True, "PASS (line metrics & bordered extensions nonsingular with exact determinants for n=4,5,6)"


def parallelepiped_3d_P(l1, l2, l3):
    """Exact 4x4 projection-volume matrix of K = [0, l1 v1] + [0, l2 v2] + [0, l3 v3] in 1_4^perp."""
    v1 = [Fraction(1), Fraction(1), Fraction(-1), Fraction(-1)]
    v2 = [Fraction(1), Fraction(-1), Fraction(1), Fraction(-1)]
    v3 = [Fraction(1), Fraction(-1), Fraction(-1), Fraction(1)]
    V = [[l1 * v1[r], l2 * v2[r], l3 * v3[r]] for r in range(4)]
    P = [[Fraction(0)] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(i + 1, 4):
            rows = [r for r in range(4) if r != i and r != j]
            val = Fraction(0)
            for c1, c2 in combinations(range(3), 2):
                det2 = V[rows[0]][c1] * V[rows[1]][c2] - V[rows[0]][c2] * V[rows[1]][c1]
                val += abs(det2)
            P[i][j] = val
            P[j][i] = val
    return P


def check_3_dim4_dichotomy(negative_mode=False):
    """Verify n=4 interior 3D parallelepipeds and boundary rank-3 obstruction."""
    if negative_mode:
        # Feed boundary triple (a, b, c) = (2, 1, 1) to the 3-cut interior solver
        a, b, c = Fraction(2), Fraction(1), Fraction(1)
        lam1 = (b + c - a) / Fraction(2)
        if lam1 <= 0:
            print(f"NEGATIVE_CONTROL_TRIGGERED: boundary triple ({a},{b},{c}) gives lam1 = {lam1} <= 0 (degenerate, no 3D parallelepiped).")
            return False, "NEGATIVE_CONTROL_TRIGGERED"
        return True, "UNEXPECTED_PASS"

    # Part (a): 6 rational 3D parallelepipeds covering interior L_4^{++}
    box_params = [
        (Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(1), Fraction(2), Fraction(3)),
        (Fraction(2), Fraction(3), Fraction(5)),
        (Fraction(1, 2), Fraction(3, 4), Fraction(5, 6)),
        (Fraction(1), Fraction(1), Fraction(4)),
        (Fraction(3, 2), Fraction(5, 2), Fraction(7, 2)),
    ]
    for l1, l2, l3 in box_params:
        P = parallelepiped_3d_P(l1, l2, l3)
        a = 2 * l1 * (l2 + l3)
        b = 2 * l2 * (l1 + l3)
        c = 2 * l3 * (l1 + l2)
        expected = [
            [Fraction(0), a, b, c],
            [a, Fraction(0), c, b],
            [b, c, Fraction(0), a],
            [c, b, a, Fraction(0)],
        ]
        if P != expected:
            return False, f"3D parallelepiped mismatch for ({l1},{l2},{l3})"
        det_P = bareiss_det(P)
        nd, _ = is_neg_def_on_1perp(P)
        if det_P == 0 or not nd:
            return False, f"Interior 4x4 matrix failed signature check for ({l1},{l2},{l3})"

    # Part (b): 4 rational boundary pairs (b, c) with a = b + c
    for b, c in [(Fraction(1), Fraction(1)), (Fraction(2), Fraction(1)), (Fraction(3), Fraction(2)), (Fraction(5, 2), Fraction(7, 3))]:
        a = b + c
        M = [
            [Fraction(0), a, b, c],
            [a, Fraction(0), c, b],
            [b, c, Fraction(0), a],
            [c, b, a, Fraction(0)],
        ]
        det_M = bareiss_det(M)
        if det_M != 0:
            return False, f"Boundary matrix det != 0 for ({b},{c})"
        rk = matrix_rank(M)
        if rk != 3:
            return False, f"Boundary matrix rank {rk} != 3 for ({b},{c})"
    # Exhaust all 7 nontrivial cuts of {0,1,2,3} (fixing 0 in A) against the 4 tight triangle slacks:
    # sigma_1 = d02 + d12 - d01, sigma_2 = d03 + d13 - d01, sigma_3 = d02 + d03 - d23, sigma_4 = d12 + d13 - d23
    admissible = []
    for mask in range(1, 8):
        A = [0] + [i for i in range(1, 4) if (mask & (1 << (i - 1)))]
        if len(A) == 4:
            continue
        C = cut_matrix(4, A)
        s1 = C[0][2] + C[1][2] - C[0][1]
        s2 = C[0][3] + C[1][3] - C[0][1]
        s3 = C[0][2] + C[0][3] - C[2][3]
        s4 = C[1][2] + C[1][3] - C[2][3]
        if s1 == 0 and s2 == 0 and s3 == 0 and s4 == 0:
            admissible.append(A)
    if admissible != [[0, 2], [0, 3]]:
        return False, f"Admissible boundary cuts {admissible} != [[0,2],[0,3]]"
    rk_adm = matrix_rank([cut_vector(4, A) for A in admissible])
    if rk_adm != 2:
        return False, f"Admissible boundary cut rank {rk_adm} != 2"
    return True, "PASS (6 interior 3D parallelepipeds + 4 boundary rank-3 matrices + unique rank-2 cut support)"


def check_4_dim5_and_higher_farkas():
    """Verify P_*^{(n)} in int(L_n^{++}) for n=5,6,7 and exact integer Farkas certificate + open ball."""
    for n in [5, 6, 7]:
        P = [[Fraction(0) if i == j else Fraction(2 * (i - j) ** 2 + 1) for j in range(n)] for i in range(n)]
        nd, minors = is_neg_def_on_1perp(P)
        ones_sum = sum(P[i][j] for i in range(n) for j in range(n))
        det_P = bareiss_det(P)
        if not nd or ones_sum <= 0 or det_P == 0:
            return False, f"P_*^({n}) failed int(L_n^{{++}}) check"
        if n == 5:
            # Verify exact characteristic polynomial det(xI - P_5) = (x+1)^2 (x+41) (x^2 - 43x - 324)
            # Test at 6 distinct rational points x = -2, -1, 0, 1, 2, 3 (degree 5 -> uniquely determines poly!)
            for x in [Fraction(-2), Fraction(-1), Fraction(0), Fraction(1), Fraction(2), Fraction(3)]:
                M_x = [[(x - P[i][j]) if i == j else -P[i][j] for j in range(5)] for i in range(5)]
                lhs = bareiss_det(M_x)
                rhs = ((x + 1) ** 2) * (x + 41) * (x * x - 43 * x - 324)
                if lhs != rhs:
                    return False, f"Char poly mismatch at x={x}: {lhs} != {rhs}"

    # Verify exact 5-term integer Farkas certificate on P_*^{(5)}
    P5 = [[Fraction(0) if i == j else Fraction(2 * (i - j) ** 2 + 1) for j in range(5)] for i in range(5)]
    # Triples (i, j, k) (0-based) for inequality alpha_k P_{ij} - alpha_j P_{ik} - alpha_i P_{jk} <= 0
    farkas_terms = [
        ((0, 2, 1), Fraction(15)),
        ((1, 3, 2), Fraction(11)),
        ((2, 4, 3), Fraction(15)),
        ((1, 4, 0), Fraction(3)),
        ((0, 3, 4), Fraction(3)),
    ]
    coeff = [Fraction(0)] * 5
    # Also compute exact l_1 sensitivity to entrywise perturbations |E_{ij}| <= delta
    l1_sens = [Fraction(0)] * 5
    for (i, j, k), w in farkas_terms:
        coeff[k] += w * P5[i][j]
        coeff[j] -= w * P5[i][k]
        coeff[i] -= w * P5[j][k]
        l1_sens[k] += w
        l1_sens[j] += w
        l1_sens[i] += w
    if coeff != [Fraction(3), Fraction(3), Fraction(9), Fraction(3), Fraction(3)]:
        return False, f"Farkas combination {coeff} != [3, 3, 9, 3, 3]"
    # Worst-case coefficient drop under |E_{ij}| <= delta is l1_sens[r] * delta
    # Exact stability radius delta_max = min_r (coeff[r] / l1_sens[r])
    delta_max = min(coeff[r] / l1_sens[r] for r in range(5))
    if delta_max != Fraction(3, 29):
        return False, f"Stability radius {delta_max} != 3/29"
    # Verify explicitly at delta = 1/10 < 3/29 that coeff[r] - l1_sens[r]*delta > 0 for all r
    delta_safe = Fraction(1, 10)
    margins = [coeff[r] - l1_sens[r] * delta_safe for r in range(5)]
    if any(m <= 0 for m in margins):
        return False, f"Safe open-ball margin failed: {margins}"
    return True, f"PASS (P_*^(5,6,7) in int(L_n^++), charpoly exact, Farkas=[3,3,9,3,3], delta_max={delta_max})"


def main():
    negative_mode = "--negative" in sys.argv[1:]
    if negative_mode:
        ok, msg = check_3_dim4_dichotomy(negative_mode=True)
        if not ok:
            sys.exit(2)
        sys.exit(0)

    checks = [
        ("CHECK_1_CUT_CONE_ABEL", check_1_cut_cone_and_abel),
        ("CHECK_2_FULL_RANK_RIGIDITY", check_2_full_rank_rigidity),
        ("CHECK_3_DIM4_DICHOTOMY", check_3_dim4_dichotomy),
        ("CHECK_4_DIM5_FARKAS_OPEN_BALL", check_4_dim5_and_higher_farkas),
    ]
    all_ok = True
    for name, fn in checks:
        ok, msg = fn()
        print(f"{name}: {msg}")
        if not ok:
            all_ok = False
    if all_ok:
        print("ALL_CHECKS_PASSED")
        sys.exit(0)
    else:
        print("VERIFICATION_FAILED")
        sys.exit(1)


if __name__ == "__main__":
    main()
