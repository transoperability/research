"""Pure-rational verifier for zonoid Lorentzianity, K_{p,q} separation, and n=4 collapse.

Zero-float compliance: zero float literals, zero float() calls, zero assert statements.
Compatible with Python 3.9+ standard library only.
"""

from fractions import Fraction
import sys


def exact_cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull_area_2d(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return Fraction(0)
    lower = []
    for p in pts:
        while len(lower) >= 2 and exact_cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and exact_cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]
    twice_area = Fraction(0)
    k = len(hull)
    for idx in range(k):
        x1, y1 = hull[idx]
        x2, y2 = hull[(idx + 1) % k]
        twice_area += x1 * y2 - x2 * y1
    return abs(twice_area) / Fraction(2)


def zono_projection_matrix(V):
    n = len(V)
    m = len(V[0])
    P = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            s = Fraction(0)
            for a in range(m):
                for b in range(a + 1, m):
                    det = V[i][a] * V[j][b] - V[i][b] * V[j][a]
                    s += abs(det)
            P[i][j] = s
            P[j][i] = s
    return P


def bareiss_det(M):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    sign = 1
    for k in range(n):
        pivot = -1
        for r in range(k, n):
            if A[r][k] != 0:
                pivot = r
                break
        if pivot == -1:
            return Fraction(0)
        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            sign = -sign
        piv_val = A[k][k]
        for r in range(k + 1, n):
            factor = A[r][k] / piv_val
            for c in range(k, n):
                A[r][c] -= factor * A[k][c]
    det = Fraction(sign)
    for k in range(n):
        det *= A[k][k]
    return det


def positive_eigenvalue_count(M):
    """Exact count of positive eigenvalues of a symmetric rational matrix via LDL^T / Sylvester or Sturm."""
    # Exact congruence reduction (symmetric Gaussian elimination with 1x1 and 2x2 pivots)
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    pos = 0
    neg = 0
    zero = 0
    i = 0
    while i < n:
        # Look for nonzero diagonal pivot in [i..n-1]
        piv = -1
        for r in range(i, n):
            if A[r][r] != 0:
                piv = r
                break
        if piv != -1:
            if piv != i:
                A[i], A[piv] = A[piv], A[i]
                for r in range(n):
                    A[r][i], A[r][piv] = A[r][piv], A[r][i]
            d = A[i][i]
            if d > 0:
                pos += 1
            else:
                neg += 1
            for r in range(i + 1, n):
                f = A[r][i] / d
                if f != 0:
                    for c in range(i + 1, n):
                        A[r][c] -= f * A[i][c]
                    A[r][i] = Fraction(0)
                    A[i][r] = Fraction(0)
            i += 1
        else:
            # All remaining diagonal entries are 0; look for nonzero off-diagonal
            found = None
            for r in range(i, n):
                for c in range(r + 1, n):
                    if A[r][c] != 0:
                        found = (r, c)
                        break
                if found is not None:
                    break
            if found is None:
                zero += n - i
                break
            r, c = found
            # Move (r, c) to (i, i+1)
            if r != i:
                A[i], A[r] = A[r], A[i]
                for k in range(n):
                    A[k][i], A[k][r] = A[k][r], A[k][i]
                if c == i:
                    c = r
            if c != i + 1:
                A[i + 1], A[c] = A[c], A[i + 1]
                for k in range(n):
                    A[k][i + 1], A[k][c] = A[k][c], A[k][i + 1]
            # 2x2 hyperbolic pivot [[0, b], [b, 0]] has inertia (1, 1)
            b = A[i][i + 1]
            pos += 1
            neg += 1
            # Schur complement: A_{rr'} -= (A_{r,i}*A_{i+1,r'} + A_{r,i+1}*A_{i,r'}) / b
            for r1 in range(i + 2, n):
                u1 = A[r1][i]
                v1 = A[r1][i + 1]
                for c1 in range(i + 2, n):
                    u2 = A[i][c1]
                    v2 = A[i + 1][c1]
                    A[r1][c1] -= (u1 * v2 + v1 * u2) / b
            i += 2
    return (pos, neg, zero)


def build_Kpq_polytope_vertices(p, q):
    """Vertices of K_{p,q}^{conv} = conv(([0,2]^p x {0}^q) U ({0}^p x [0,2]^q)) in R^{p+q}."""
    n = p + q
    verts = []
    # Cube on first p coordinates
    for mask in range(1 << p):
        v = [Fraction(2) if ((mask >> i) & 1) else Fraction(0) for i in range(p)] + [Fraction(0)] * q
        verts.append(tuple(v))
    # Cube on last q coordinates
    for mask in range(1 << q):
        v = [Fraction(0)] * p + [Fraction(2) if ((mask >> j) & 1) else Fraction(0) for j in range(q)]
        verts.append(tuple(v))
    return sorted(set(verts))


def polytope_projection_matrix(verts, n):
    P = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            proj = [(v[i], v[j]) for v in verts]
            area = convex_hull_area_2d(proj)
            P[i][j] = area
            P[j][i] = area
    return P


def run_all(negative=False):
    failures = []

    # ------------------------------------------------------------------
    # CHECK 1: Dual mixed-volume identity & Lorentzian inertia for zonotopes
    # ------------------------------------------------------------------
    # Test explicit 5D and 6D full-dimensional zonotopes: verify P_{ij}(Z) equals
    # the exact sum over (m-2)-subsets of coordinate basis segments in R^m,
    # and verify exact Sylvester inertia has pos <= 1.
    V_samples = [
        (
            "Z5_asym_6gen",
            [
                [Fraction(3), Fraction(1), Fraction(0), Fraction(2), Fraction(-1), Fraction(1)],
                [Fraction(1), Fraction(4), Fraction(1), Fraction(-1), Fraction(2), Fraction(0)],
                [Fraction(0), Fraction(2), Fraction(3), Fraction(1), Fraction(0), Fraction(-2)],
                [Fraction(-1), Fraction(0), Fraction(2), Fraction(3), Fraction(1), Fraction(1)],
                [Fraction(2), Fraction(-1), Fraction(1), Fraction(0), Fraction(3), Fraction(2)],
            ],
        ),
        (
            "Z6_full_7gen",
            [
                [Fraction(2), Fraction(1), Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(1)],
                [Fraction(0), Fraction(2), Fraction(1), Fraction(0), Fraction(1), Fraction(0), Fraction(-1)],
                [Fraction(1), Fraction(0), Fraction(2), Fraction(1), Fraction(0), Fraction(1), Fraction(0)],
                [Fraction(0), Fraction(1), Fraction(0), Fraction(2), Fraction(1), Fraction(0), Fraction(1)],
                [Fraction(1), Fraction(0), Fraction(1), Fraction(0), Fraction(2), Fraction(1), Fraction(-1)],
                [Fraction(0), Fraction(1), Fraction(0), Fraction(1), Fraction(0), Fraction(2), Fraction(1)],
            ],
        ),
    ]
    for name, V in V_samples:
        P = zono_projection_matrix(V)
        n = len(V)
        m = len(V[0])
        # Independently recompute P_{0,1} via exact m x m determinants with (m-2) unit basis vectors
        mv_sum = Fraction(0)
        for a in range(m):
            for b in range(a + 1, m):
                # Build m x m matrix with rows V[0], V[1], and e_c for c not in {a, b}
                mat = [list(V[0]), list(V[1])]
                for c in range(m):
                    if c != a and c != b:
                        row = [Fraction(1) if k == c else Fraction(0) for k in range(m)]
                        mat.append(row)
                mv_sum += abs(bareiss_det(mat))
        if mv_sum != P[0][1]:
            failures.append(f"Mixed-volume identity mismatch for {name}: {mv_sum} != {P[0][1]}")
        inertia = positive_eigenvalue_count(P)
        if inertia[0] > 1:
            failures.append(f"Zonotope {name} failed Lorentzian inertia: {inertia}")
        print(f"[CHECK 1] {name} (n={n}, m={m}): P01={P[0][1]} == dual_MV={mv_sum}, inertia={inertia} (LORENTZIAN OK)")

    # ------------------------------------------------------------------
    # CHECK 2: Exact polytope realization of 2*d_{K_{p,q}} and signature (2, n-2)
    # ------------------------------------------------------------------
    kpq_cases = [(2, 2), (2, 3), (2, 4), (3, 3)]
    for p, q in kpq_cases:
        n = p + q
        verts = build_Kpq_polytope_vertices(p, q)
        P = polytope_projection_matrix(verts, n)
        # Expected: 2 * d_{K_{p,q}} -> 4 inside A or B, 2 across A and B
        ok = True
        for i in range(n):
            for j in range(n):
                if i == j:
                    exp = Fraction(0)
                elif (i < p and j < p) or (i >= p and j >= p):
                    exp = Fraction(4)
                else:
                    exp = Fraction(2)
                if P[i][j] != exp:
                    ok = False
        if not ok:
            failures.append(f"K_{{{p},{q}}}^conv projection matrix mismatch")
        inertia = positive_eigenvalue_count(P)
        expected_pos = 1 if (p == 2 and q == 2) else 2
        if negative and (p == 2 and q == 3):
            # Negative control: falsely claim K_{2,3} is Lorentzian (pos <= 1)
            expected_pos = 1
        if inertia[0] != expected_pos:
            failures.append(f"K_{{{p},{q}}} inertia mismatch: got {inertia}, expected pos={expected_pos}")
        # Check every 4x4 principal submatrix of K_{2,3} is Lorentzian
        if p == 2 and q == 3:
            sub4_ok = True
            for drop in range(5):
                idx = [k for k in range(5) if k != drop]
                sub = [[P[r][c] for c in idx] for r in idx]
                sub_in = positive_eigenvalue_count(sub)
                if sub_in[0] > 1:
                    sub4_ok = False
            if not sub4_ok:
                failures.append("K_{2,3} 4x4 principal submatrix failed Lorentzian check")
        print(f"[CHECK 2] K_{{{p},{q}}}^conv (n={n}, |V|={len(verts)}): P == 2*d_{{K_{{{p},{q}}}}}, inertia={inertia}")

    # ------------------------------------------------------------------
    # CHECK 3: S_2 x S_q exact phase diagram & rational non-cut metric M_{2,3}(5/3, 9/5, 1)
    # ------------------------------------------------------------------
    a_w, b_w, c_w = Fraction(5, 3), Fraction(9, 5), Fraction(1)
    pent_excess = a_w + Fraction(3) * b_w - Fraction(6) * c_w
    inv_w = (a_w * b_w) / (c_w * c_w)
    if pent_excess <= 0 or inv_w != Fraction(3):
        failures.append(f"M_{{2,3}}(5/3,9/5,1) witness invariant check failed: excess={pent_excess}, inv={inv_w}")
    # Verify exact triangle inequalities (in Met_5)
    if not (a_w <= 2 * c_w and b_w <= 2 * c_w):
        failures.append("M_{2,3}(5/3,9/5,1) failed metric check")
    # Verify exact symmetry-breaking scaling d = (9/5, 9/10, 1, 1, 1) puts it into CUT_5 via 3 cuts
    d_scale = [b_w / c_w, b_w / (Fraction(2) * c_w), Fraction(1), Fraction(1), Fraction(1)]
    M_w = [[Fraction(0) for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for j in range(5):
            if i == j:
                continue
            if i < 2 and j < 2:
                M_w[i][j] = a_w
            elif i >= 2 and j >= 2:
                M_w[i][j] = b_w
            else:
                M_w[i][j] = c_w
    DM_w = [[d_scale[i] * d_scale[j] * M_w[i][j] for j in range(5)] for i in range(5)]
    cuts_3 = [{0, 2}, {0, 3}, {0, 4}]
    C_sum = [[Fraction(0) for _ in range(5)] for _ in range(5)]
    for S in cuts_3:
        for i in range(5):
            for j in range(5):
                if (i in S) != (j in S):
                    C_sum[i][j] += b_w / Fraction(2)
    if DM_w != C_sum:
        failures.append("M_{2,3}(5/3,9/5,1) cut decomposition mismatch")
    # Verify full-dimensional 9-generator cut-lift zonotope approximating M_{2,3}(5/3,9/5,1) at L=100
    L = Fraction(100)
    cols = [[L] * 5]
    for S in cuts_3:
        cols.append([b_w / Fraction(2) if i in S else Fraction(0) for i in range(5)])
    for r in range(5):
        cols.append([Fraction(1, 10000) if i == r else Fraction(0) for i in range(5)])
    # Apply inverse diagonal scaling D^{-1} to rows so P(Z)/L -> M_w
    V_lift = [[cols[col][row] / d_scale[row] for col in range(len(cols))] for row in range(5)]
    P_lift = zono_projection_matrix(V_lift)
    max_err = Fraction(0)
    for i in range(5):
        for j in range(5):
            err = abs(P_lift[i][j] / L - M_w[i][j])
            if err > max_err:
                max_err = err
    if max_err >= Fraction(1, 20):
        failures.append(f"Cut-lift zonotope error too large: {max_err}")
    lift_inertia = positive_eigenvalue_count(P_lift)
    if lift_inertia[0] > 1:
        failures.append(f"Cut-lift zonotope failed Lorentzian check: {lift_inertia}")
    print(f"[CHECK 3a] M_{{2,3}}(5/3,9/5,1): ab/c^2={inv_w}, pent_excess={pent_excess}, 3-cut exact=True, L=100 max_err={max_err}, inertia={lift_inertia}")

    # Verify general S_2 x S_q formula for q = 2, 3, 4, 5 at both boundary and interior rational t
    for q in [2, 3, 4, 5]:
        n = q + 2
        t_max = Fraction(2 * q, q - 1)
        t_mid = Fraction(2 * (q - 2), q - 1)
        # Test boundary t = t_max and interior t = t_max / 2
        test_ts = [t_max, t_max / Fraction(2)]
        for t in test_ts:
            # Take a = t, b = 1, c = 1
            a_q, b_q, c_q = t, Fraction(1), Fraction(1)
            if t >= t_mid:
                r_param = Fraction(q - 1)
                lam = (r_param * b_q) / (Fraction(2) * c_q)
                mu = b_q / (Fraction(2) * c_q)
                w1 = (Fraction(q - 1) * t - Fraction(2 * (q - 2))) / Fraction(4)
                w2 = Fraction(1) - w1
                if w1 < 0 or w2 < 0:
                    failures.append(f"Negative convex weight for q={q}, t={t}: w1={w1}, w2={w2}")
                # Build cut sum: (b_q/2) * (w1 * sum_{j>=2} delta_{0,j} + w2 * ((q-2)*delta_{0} + sum_{j>=2} delta_{j}))
                C_q = [[Fraction(0) for _ in range(n)] for _ in range(n)]
                for j_b in range(2, n):
                    S1 = {0, j_b}
                    S2 = {j_b}
                    for i in range(n):
                        for j in range(n):
                            if (i in S1) != (j in S1):
                                C_q[i][j] += (b_q / Fraction(2)) * w1
                            if (i in S2) != (j in S2):
                                C_q[i][j] += (b_q / Fraction(2)) * w2
                for i in range(n):
                    for j in range(n):
                        if (i == 0) != (j == 0):
                            C_q[i][j] += (b_q / Fraction(2)) * w2 * Fraction(q - 2)
            else:
                r_param = Fraction(2) / (Fraction(2) - t)
                lam = (r_param * b_q) / (Fraction(2) * c_q)
                mu = b_q / (Fraction(2) * c_q)
                if r_param <= 1:
                    failures.append(f"Invalid r_param for q={q}, t={t}: {r_param}")
                C_q = [[Fraction(0) for _ in range(n)] for _ in range(n)]
                for i in range(n):
                    for j in range(n):
                        if (i == 0) != (j == 0):
                            C_q[i][j] += (b_q / Fraction(2)) * (r_param - Fraction(1))
                for j_b in range(2, n):
                    for i in range(n):
                        for j in range(n):
                            if (i == j_b) != (j == j_b):
                                C_q[i][j] += b_q / Fraction(2)
            d_q = [lam, mu] + [Fraction(1)] * q
            for i in range(n):
                for j in range(n):
                    if i == j:
                        m_ij = Fraction(0)
                    elif i < 2 and j < 2:
                        m_ij = a_q
                    elif i >= 2 and j >= 2:
                        m_ij = b_q
                    else:
                        m_ij = c_q
                    if d_q[i] * d_q[j] * m_ij != C_q[i][j]:
                        failures.append(f"S_2 x S_{q} cut mismatch at t={t}, ({i},{j})")
    print("[CHECK 3b] S_2 x S_q constructive DCUT_{q+2} identity verified for q=2,3,4,5 (boundary & interior)")

    # ------------------------------------------------------------------
    # CHECK 4: n=4 collapse — Heron factorization & 4th-root diagonal scaling
    # ------------------------------------------------------------------
    # Witness 1 (strict interior): d=(1,2,3,4), (sqrt X, sqrt Y, sqrt Z)=(3,4,5)
    # Witness 2 (degenerate boundary): d=(1,1,2,3), (sqrt X, sqrt Y, sqrt Z)=(2,3,5)
    n4_cases = [
        ("n4_interior_345", [Fraction(1), Fraction(2), Fraction(3), Fraction(4)], (Fraction(3), Fraction(4), Fraction(5)), Fraction(-1)),
        ("n4_boundary_235", [Fraction(1), Fraction(1), Fraction(2), Fraction(3)], (Fraction(2), Fraction(3), Fraction(5)), Fraction(0)),
    ]
    for label, d4, (sX, sY, sZ), expected_sign in n4_cases:
        M4 = [
            [Fraction(0), sX, sY, sZ],
            [sX, Fraction(0), sZ, sY],
            [sY, sZ, Fraction(0), sX],
            [sZ, sY, sX, Fraction(0)],
        ]
        P4 = [[M4[i][j] / (d4[i] * d4[j]) for j in range(4)] for i in range(4)]
        a, b, c = P4[0][1], P4[0][2], P4[0][3]
        d_e, e_e, f_e = P4[1][2], P4[1][3], P4[2][3]
        X, Y, Z = a * f_e, b * e_e, c * d_e
        det_exact = bareiss_det(P4)
        heron = X * X + Y * Y + Z * Z - Fraction(2) * (X * Y + X * Z + Y * Z)
        if det_exact != heron:
            failures.append(f"{label}: det {det_exact} != Heron {heron}")
        if expected_sign < 0 and not (det_exact < 0):
            failures.append(f"{label}: expected det < 0, got {det_exact}")
        if expected_sign == 0 and det_exact != 0:
            failures.append(f"{label}: expected det == 0, got {det_exact}")
        # Verify 4th powers of d4 match formulas def/(abc), bcf/(ade), ace/(bdf), abd/(cef)
        ratios = [
            (d_e * e_e * f_e) / (a * b * c),
            (b * c * f_e) / (a * d_e * e_e),
            (a * c * e_e) / (b * d_e * f_e),
            (a * b * d_e) / (c * e_e * f_e),
        ]
        # Note: d4 is unique up to overall scaling lambda; check ratios[k] * (d4[0]^4 / ratios[0]) == d4[k]^4
        for k in range(4):
            if ratios[k] * (d4[0] ** 4) != ratios[0] * (d4[k] ** 4):
                failures.append(f"{label}: 4th-root scaling formula mismatch at k={k}")
        in4 = positive_eigenvalue_count(P4)
        if in4[0] > 1:
            failures.append(f"{label}: failed Lorentzian inertia {in4}")
        print(f"[CHECK 4] {label}: det(P4)={det_exact} == Heron, 4th-root scaling OK, inertia={in4}")

    if failures:
        for msg in failures:
            print(f"FAIL: {msg}")
        return 2
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    neg_flag = "--negative" in sys.argv
    sys.exit(run_all(negative=neg_flag))
