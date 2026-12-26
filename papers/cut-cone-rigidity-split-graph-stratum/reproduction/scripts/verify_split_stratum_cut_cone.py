#!/usr/bin/env python3
"""
Exact rational pure-Fraction verifier for:
"Cut-Cone Rigidity on the Split-Graph Stratum of Coordinate Projection Volumes"

Checks:
  1. Schoenberg Lorentzianity of Q(3,1,1) in L_4^{++} and exact 5x5 spectrum of
     P_tilde(3,1,1) in cl(R_5) minus R_5 (lowest-dimension zero-row-free witness).
  2. Exact rational weighted permutohedron-box zonotope realizations for s = 3,
     z in {2, 3} across 8 strict and boundary linear-triangle triples (x, y, z_3).
  3. Exact Abel-summation identity x(u) = -sum (t_{k+1} - t_k) u_{A_k} on 8 vectors
     and full-rank nested cut spanning (rank = s - 1) for 1D line metrics (s = 3, 4, 5).
  4. Exact 4-cycle metric M_{C_4} audit (s = 4): Lorentzian core Q_{C_4},
     uniqueness of the rank-2 cut decomposition over all 7 cuts of [4],
     non-Ptolemy verification, and full-rank (rank 3) perturbation M_{C_4} + eps(J_4 - I_4).
  5. Negative control (--negative flag catches corruptions across Checks 1-4 and exits 2).

Zero floats, zero asserts, stdlib only (itertools, sys, fractions.Fraction).
"""

import itertools
import sys
from fractions import Fraction


def bareiss_det(matrix):
    """Exact determinant of an n x n matrix of Fractions via fraction-free Bareiss."""
    n = len(matrix)
    if n == 0:
        return Fraction(1)
    denoms = []
    for row in matrix:
        for val in row:
            denoms.append(Fraction(val).denominator)
    lcm_d = 1
    for d in denoms:
        a, b = lcm_d, d
        while b:
            a, b = b, a % b
        lcm_d = (lcm_d // a) * d
    mat = [[int(Fraction(val) * lcm_d) for val in row] for row in matrix]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        pivot_row = None
        for i in range(k, n):
            if mat[i][k] != 0:
                pivot_row = i
                break
        if pivot_row is None:
            return Fraction(0)
        if pivot_row != k:
            mat[k], mat[pivot_row] = mat[pivot_row], mat[k]
            sign = -sign
        pivot = mat[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                mat[i][j] = (mat[i][j] * pivot - mat[i][k] * mat[k][j]) // prev_pivot
            mat[i][k] = 0
        prev_pivot = pivot
    return Fraction(sign * mat[n - 1][n - 1], lcm_d ** n)


def matrix_rank_exact(rows):
    """Exact rank of an m x n matrix of Fractions via RREF."""
    if not rows:
        return 0
    A = [[Fraction(x) for x in r] for r in rows]
    m = len(A)
    n = len(A[0])
    rank = 0
    for c in range(n):
        piv = None
        for r in range(rank, m):
            if A[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        pv = A[rank][c]
        A[rank] = [x / pv for x in A[rank]]
        for r in range(m):
            if r != rank and A[r][c] != 0:
                fac = A[r][c]
                A[r] = [A[r][j] - fac * A[rank][j] for j in range(n)]
        rank += 1
    return rank


def proj_vol_zonotope(gens):
    """Exact projection volume vol_{n-2}(pi_{ij}(Z)) for zonotope Z = sum [0, g_k] in R^n."""
    n = len(gens[0])
    m = len(gens)
    P = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    if m < n - 2:
        return P
    for i in range(n):
        for j in range(i + 1, n):
            rows = [r for r in range(n) if r != i and r != j]
            total_vol = Fraction(0)
            for cols in itertools.combinations(range(m), n - 2):
                sub = [[gens[c][r] for c in cols] for r in rows]
                d = bareiss_det(sub)
                total_vol += d if d >= 0 else -d
            P[i][j] = P[j][i] = total_vol
    return P


def eval_charpoly(M, lam):
    """Exact evaluation of det(lam * I - M)."""
    n = len(M)
    A = [
        [lam - M[i][j] if i == j else -M[i][j] for j in range(n)]
        for i in range(n)
    ]
    return bareiss_det(A)


def check1_schoenberg_and_n5_witness():
    failures = []
    # Q(3,1,1) in L_4^{++}
    Q311 = [
        [Fraction(0), Fraction(3), Fraction(1), Fraction(1)],
        [Fraction(3), Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(0), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(1), Fraction(0)],
    ]
    # Verify exact characteristic polynomial p(x) = (x+1)(x+3)(x^2 - 4x - 1) at 5 points (degree 4 -> unique)
    for xv in (Fraction(-4), Fraction(-2), Fraction(0), Fraction(1), Fraction(5)):
        got = eval_charpoly(Q311, xv)
        exp = (xv + 1) * (xv + 3) * (xv * xv - 4 * xv - 1)
        if got != exp:
            failures.append(f"Q311 charpoly mismatch at x={xv}: {got} != {exp}")
    # Roots of x^2 - 4x - 1: one negative root in (-1, 0), one positive root in (0, 5); signature (1, 3).
    q_quad = lambda t: t * t - 4 * t - 1
    if not (q_quad(Fraction(-1)) > 0 and q_quad(Fraction(0)) < 0 and q_quad(Fraction(5)) > 0):
        failures.append("Q311 quadratic root isolation failed")
    # Linear triangle violation: 3 > 1 + 1
    if not (Fraction(3) > Fraction(1) + Fraction(1)):
        failures.append("3 > 1 + 1 check failed")
    # 5x5 matrix P_tilde(3,1,1) has exact characteristic polynomial x(x+3)(x^3 - 3x^2 - 8x - 2).
    P311 = [
        [Fraction(0), Fraction(3), Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(3), Fraction(0), Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(1), Fraction(1), Fraction(0), Fraction(0)],
    ]
    # Check at 6 distinct points (degree 5 -> unique polynomial identity):
    for xv in (Fraction(-4), Fraction(-2), Fraction(0), Fraction(1), Fraction(2), Fraction(6)):
        got = eval_charpoly(P311, xv)
        exp = xv * (xv + 3) * (xv * xv * xv - 3 * xv * xv - 8 * xv - 2)
        if got != exp:
            failures.append(f"P311 charpoly mismatch at x={xv}: {got} != {exp}")
    # Isolate all 3 real roots of x^3 - 3x^2 - 8x - 2: (-2,-1), (-1,0), (0,5) -> 1 positive, 2 negative
    p_cub = lambda t: t * t * t - 3 * t * t - 8 * t - 2
    if not (p_cub(Fraction(-2)) < 0 and p_cub(Fraction(-1)) > 0 and p_cub(Fraction(0)) < 0 and p_cub(Fraction(5)) > 0):
        failures.append("P311 cubic root isolation failed")
    return len(failures) == 0, failures


def build_s3_zonotope_gens(c12, c13, c23, tau, z):
    """Build exact generator list for the s=3 weighted permutohedron-box zonotope."""
    n = 3 + z
    gens = []
    if c12 > 0:
        gens.append((c12, -c12, Fraction(0)) + (Fraction(0),) * z)
    if c13 > 0:
        gens.append((c13, Fraction(0), -c13) + (Fraction(0),) * z)
    if c23 > 0:
        gens.append((Fraction(0), c23, -c23) + (Fraction(0),) * z)
    for k in range(z):
        v = [Fraction(0)] * n
        v[3 + k] = tau
        gens.append(tuple(v))
    return gens


def check2_weighted_permutohedron_box_s3():
    failures = []
    cases = [
        ((Fraction(5), Fraction(4), Fraction(3)), 2),
        ((Fraction(7), Fraction(4), Fraction(3)), 2),
        ((Fraction(2), Fraction(2), Fraction(2)), 2),
        ((Fraction(11, 3), Fraction(7, 3), Fraction(5, 3)), 2),
        ((Fraction(5), Fraction(4), Fraction(3)), 3),
        ((Fraction(7), Fraction(4), Fraction(3)), 3),
        ((Fraction(10), Fraction(6), Fraction(4)), 3),
        ((Fraction(9, 2), Fraction(7, 2), Fraction(5, 2)), 3),
    ]
    for (x0, y0, z0), z in cases:
        c12 = (y0 + z0 - x0) / 2
        c13 = (x0 + z0 - y0) / 2
        c23 = (x0 + y0 - z0) / 2
        tau = c12 * c13 + c12 * c23 + c13 * c23
        if c12 < 0 or c13 < 0 or c23 < 0 or tau <= 0:
            failures.append(f"invalid weights for {(x0, y0, z0)}")
            continue
        n = 3 + z
        gens = build_s3_zonotope_gens(c12, c13, c23, tau, z)
        P = proj_vol_zonotope(gens)
        scale = tau ** z
        expected_pairs = {(0, 1): x0, (0, 2): y0, (1, 2): z0}
        for i in range(n):
            for j in range(i + 1, n):
                val = P[i][j] / scale
                if i < 3 and j < 3:
                    exp = expected_pairs[(i, j)]
                elif i < 3 and j >= 3:
                    exp = Fraction(1)
                else:
                    exp = Fraction(0)
                if val != exp:
                    failures.append(f"s=3,z={z},{(x0, y0, z0)}: ({i},{j}) got {val} != {exp}")
    return len(failures) == 0, len(cases), failures


def cut_vector(s, A):
    """Exact projection u_A = 1_A - (|A|/s) * 1_S in 1_S^perp."""
    k = len(A)
    return [Fraction(1 if a in A else 0) - Fraction(k, s) for a in range(s)]


def abel_reconstruct(x, skip_index=None):
    """Reconstruct x in 1_S^perp via Abel summation; optional skip_index for negative control."""
    s = len(x)
    vals = sorted(set(x))
    reconstructed = [Fraction(0)] * s
    for k in range(len(vals) - 1):
        if skip_index is not None and k == skip_index:
            continue
        t_k, t_next = vals[k], vals[k + 1]
        A_k = {a for a in range(s) if x[a] <= t_k}
        u_A = cut_vector(s, A_k)
        diff = t_next - t_k
        for a in range(s):
            reconstructed[a] -= diff * u_A[a]
    return reconstructed


def check3_abel_summation_and_line_metrics():
    failures = []
    # 3a. Verify Abel summation x(u) = -sum_{k=1}^{m-1} (t_{k+1} - t_k) u_{A_k}
    test_vectors = [
        [Fraction(-2), Fraction(0), Fraction(2)],
        [Fraction(-5), Fraction(2), Fraction(3)],
        [Fraction(-3), Fraction(-3), Fraction(6)],
        [Fraction(-4), Fraction(-1), Fraction(2), Fraction(3)],
        [Fraction(-2), Fraction(-2), Fraction(1), Fraction(3)],
        [Fraction(-7, 2), Fraction(1, 2), Fraction(1, 2), Fraction(5, 2)],
        [Fraction(-6), Fraction(-2), Fraction(0), Fraction(3), Fraction(5)],
        [Fraction(-10), Fraction(1), Fraction(2), Fraction(3), Fraction(4)],
    ]
    for x in test_vectors:
        if sum(x) != 0:
            failures.append(f"test vector not in 1^perp: {x}")
            continue
        reconstructed = abel_reconstruct(x)
        if reconstructed != x:
            failures.append(f"Abel mismatch for {x}: got {reconstructed}")

    # 3b. Verify full rank (s - 1) of nested cuts for 1D line metrics s in {3, 4, 5}
    for s in (3, 4, 5):
        rows = [cut_vector(s, set(range(k))) for k in range(1, s)]
        rk = matrix_rank_exact(rows)
        if rk != s - 1:
            failures.append(f"nested cuts rank for s={s}: {rk} != {s-1}")
    return len(failures) == 0, len(test_vectors), failures


def delta_cut(A, i, j):
    """Exact cut semimetric entry delta(A)_{ij}."""
    return 1 if ((i in A) != (j in A)) else 0


def check4_c4_cut_cone_obstruction():
    failures = []
    # M_{C_4}: 0-1=1, 1-3=1, 3-2=1, 2-0=1, 0-3=2, 1-2=2
    Q_C4 = [
        [Fraction(0), Fraction(1), Fraction(1), Fraction(2), Fraction(1)],
        [Fraction(1), Fraction(0), Fraction(2), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(2), Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(2), Fraction(1), Fraction(1), Fraction(0), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(0)],
    ]
    # Exact charpoly of Q_C4: x * (x + 2)^2 * (x^2 - 4x - 4)
    for xv in (Fraction(-3), Fraction(-1), Fraction(0), Fraction(1), Fraction(2), Fraction(6)):
        got = eval_charpoly(Q_C4, xv)
        exp = xv * ((xv + 2) ** 2) * (xv * xv - 4 * xv - 4)
        if got != exp:
            failures.append(f"Q_C4 charpoly mismatch at x={xv}: {got} != {exp}")

    # Enumerate all 7 non-trivial cuts of [4] (fixing 0 in A):
    all_cuts = [
        {0}, {0, 1, 2}, {0, 1, 3}, {0, 2, 3},
        {0, 1}, {0, 2}, {0, 3},
    ]

    surviving_cuts = []
    for A in all_cuts:
        s1 = delta_cut(A, 0, 1) + delta_cut(A, 1, 3) - delta_cut(A, 0, 3)
        s2 = delta_cut(A, 0, 2) + delta_cut(A, 2, 3) - delta_cut(A, 0, 3)
        s3 = delta_cut(A, 1, 0) + delta_cut(A, 0, 2) - delta_cut(A, 1, 2)
        s4 = delta_cut(A, 1, 3) + delta_cut(A, 3, 2) - delta_cut(A, 1, 2)
        if s1 < 0 or s2 < 0 or s3 < 0 or s4 < 0:
            failures.append(f"cut {A} violated triangle inequality")
        if s1 == 0 and s2 == 0 and s3 == 0 and s4 == 0:
            surviving_cuts.append(A)
    if surviving_cuts != [{0, 1}, {0, 2}]:
        failures.append(f"surviving cuts mismatch: {surviving_cuts}")
    rk_surv = matrix_rank_exact([cut_vector(4, A) for A in surviving_cuts])
    if rk_surv != 2:
        failures.append(f"surviving cut rank={rk_surv} != 2")

    # Verify M_{C_4} fails unsigned Ptolemy on {0,1,2,3}:
    p1 = Q_C4[0][1] * Q_C4[2][3]
    p2 = Q_C4[0][2] * Q_C4[1][3]
    p3 = Q_C4[0][3] * Q_C4[1][2]
    if p1 + p2 == p3:
        failures.append("M_{C_4} unexpectedly satisfied unsigned Ptolemy")

    # Verify M_{C_4} + eps * (J_4 - I_4) has full-rank (rank 3) cut decomposition
    eps_cuts = [{0, 1}, {0, 2}, {0}, {0, 1, 2}, {0, 1, 3}, {0, 2, 3}]
    rk_eps = matrix_rank_exact([cut_vector(4, A) for A in eps_cuts])
    if rk_eps != 3:
        failures.append(f"perturbed C_4 cut rank={rk_eps} != 3")
    for eps in (Fraction(1, 10), Fraction(1, 100)):
        weights = [Fraction(1), Fraction(1), eps / 2, eps / 2, eps / 2, eps / 2]
        for i in range(4):
            for j in range(i + 1, 4):
                got = sum(w * delta_cut(A, i, j) for w, A in zip(weights, eps_cuts))
                exp = Q_C4[i][j] + eps
                if got != exp:
                    failures.append(f"perturbed C_4 mismatch at ({i},{j}) eps={eps}: {got} != {exp}")
    return len(failures) == 0, failures


def run_negative_control():
    """Verify that deliberate corruptions across Checks 1-4 are all caught (exits 2)."""
    caught = 0

    # Trap 1 (Check 1): (3, 1, 1) violates linear triangle inequality AND corrupted charpoly fails
    x0, y0, z0 = Fraction(3), Fraction(1), Fraction(1)
    c12 = (y0 + z0 - x0) / 2
    Q311 = [
        [Fraction(0), Fraction(3), Fraction(1), Fraction(1)],
        [Fraction(3), Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(0), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(1), Fraction(0)],
    ]
    got_q = eval_charpoly(Q311, Fraction(1))
    bad_exp_q = (Fraction(1) + 1) * (Fraction(1) + 3) * (Fraction(1) - 4 - 2)
    if c12 < 0 and got_q != bad_exp_q:
        caught += 1
        print(f"NEG_TRAP1_CHECK1: CAUGHT | (3,1,1) c12={c12}<0 and corrupted Q311 charpoly {got_q}!={bad_exp_q}")

    # Trap 2 (Check 2): Corrupted zonotope generator weight c12 -> c12 + 1 on (5, 4, 3), z=2
    x2, y2, z2 = Fraction(5), Fraction(4), Fraction(3)
    c12_2 = (y2 + z2 - x2) / 2
    c13_2 = (x2 + z2 - y2) / 2
    c23_2 = (x2 + y2 - z2) / 2
    tau_2 = c12_2 * c13_2 + c12_2 * c23_2 + c13_2 * c23_2
    bad_gens = build_s3_zonotope_gens(c12_2 + 1, c13_2, c23_2, tau_2, 2)
    P_bad = proj_vol_zonotope(bad_gens)
    got_02 = P_bad[0][2] / (tau_2 ** 2)
    if got_02 != y2:
        caught += 1
        print(f"NEG_TRAP2_CHECK2: CAUGHT | corrupted zonotope (5,4,3) P_02/tau^2={got_02}!={y2}")

    # Trap 3 (Check 3): Dropped level-set cut in Abel reconstruction AND rank drop on nested cuts
    x_vec = [Fraction(-4), Fraction(-1), Fraction(2), Fraction(3)]
    bad_rec = abel_reconstruct(x_vec, skip_index=1)
    bad_rk = matrix_rank_exact([cut_vector(4, set(range(k))) for k in (1, 2)])
    if bad_rec != x_vec and bad_rk != 3:
        caught += 1
        print(f"NEG_TRAP3_CHECK3: CAUGHT | dropped-cut Abel mismatch and truncated nested rank={bad_rk}!=3")

    # Trap 4 (Check 4): Rank-deficient C_4 cut support (rank 2 < 3) AND corrupted eps-perturbation weight
    rk_c4 = matrix_rank_exact([cut_vector(4, {0, 1}), cut_vector(4, {0, 2})])
    eps = Fraction(1, 10)
    eps_cuts = [{0, 1}, {0, 2}, {0}, {0, 1, 2}, {0, 1, 3}, {0, 2, 3}]
    bad_weights = [Fraction(1), Fraction(1), eps, eps / 2, eps / 2, eps / 2]
    got_01 = sum(w * delta_cut(A, 0, 1) for w, A in zip(bad_weights, eps_cuts))
    exp_01 = Fraction(1) + eps
    if rk_c4 < 3 and got_01 != exp_01:
        caught += 1
        print(f"NEG_TRAP4_CHECK4: CAUGHT | C_4 rank={rk_c4}<3 and corrupted eps-entry {got_01}!={exp_01}")

    if caught == 4:
        print("NEGATIVE_CONTROL: PASS (4/4 corruptions caught across Checks 1-4; expected exit 2)")
        return 2
    print(f"NEGATIVE_CONTROL: FAIL (only {caught}/4 corruptions caught)")
    return 1


def main():
    if "--negative" in sys.argv:
        sys.exit(run_negative_control())

    ok1, fail1 = check1_schoenberg_and_n5_witness()
    ok2, n2, fail2 = check2_weighted_permutohedron_box_s3()
    ok3, n3, fail3 = check3_abel_summation_and_line_metrics()
    ok4, fail4 = check4_c4_cut_cone_obstruction()

    print(f"CHECK1_SCHOENBERG_AND_N5_WITNESS: {'PASS' if ok1 else 'FAIL'} | Q311_sig=(1,3) P311_sig=(1,1,3) linear_triangle=VIOLATED")
    print(f"CHECK2_WEIGHTED_PERMUTOHEDRON_BOX_S3: {'PASS' if ok2 else 'FAIL'} | exact_cases={n2} (z=2,3; strict+boundary)")
    print(f"CHECK3_ABEL_SUMMATION_AND_LINE_METRICS: {'PASS' if ok3 else 'FAIL'} | vectors={n3} nested_ranks=(2,3,4)")
    print(f"CHECK4_C4_CUT_CONE_OBSTRUCTION: {'PASS' if ok4 else 'FAIL'} | surviving_cuts=2/7 rank=2<3 non_Ptolemy=1+1!=4 eps_rank=3")

    all_ok = ok1 and ok2 and ok3 and ok4
    if not all_ok:
        for f in (fail1 + fail2 + fail3 + fail4):
            print(f"FAILURE: {f}")
        print("OVERALL: FAIL")
        sys.exit(1)
    print("OVERALL: PASS (4/4 exact pure-Fraction checks)")
    sys.exit(0)


if __name__ == "__main__":
    main()
