#!/usr/bin/env python3
"""Pure-rational exact verifier for:
Global Pentagonal Projection Bounds: Exact-Two Rigidity for Flat Bodies
and the Golden-Ratio Barrier for Three-Dimensional Bodies (Version 1.0.2).

Zero floating-point literals, zero float() calls, zero assert statements.
Compatible with Python 3.9+ and 3.12+ (standard library only).
"""

from fractions import Fraction
import itertools
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(2)


def require(cond, msg):
    if not cond:
        fail(msg)


# ---------------------------------------------------------------------------
# Exact arithmetic in Q(sqrt(5)): pairs (a, b) representing a + b*sqrt(5)
# ---------------------------------------------------------------------------

def q5_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def q5_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def q5_mul(x, y):
    return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def q5_inv(x):
    denom = x[0] * x[0] - 5 * x[1] * x[1]
    require(denom != 0, "Zero division in Q(sqrt(5))")
    return (x[0] / denom, -x[1] / denom)


def q5_div(x, y):
    return q5_mul(x, q5_inv(y))


def q5_gt_zero(x):
    a, b = x
    if a == 0 and b == 0:
        return False
    if a >= 0 and b >= 0:
        return True
    if a <= 0 and b <= 0:
        return False
    if a > 0 and b < 0:
        return a * a > 5 * b * b
    return 5 * b * b > a * a


def q5_ge_zero(x):
    return x == (Fraction(0), Fraction(0)) or q5_gt_zero(x)


def q5_gt(x, y):
    return q5_gt_zero(q5_sub(x, y))


# ---------------------------------------------------------------------------
# Pure-Fraction linear algebra & 3D exact convex hull volume (no floats)
# ---------------------------------------------------------------------------

def mat_inv(A):
    n = len(A)
    M = [
        [Fraction(A[i][j]) for j in range(n)]
        + [Fraction(1 if i == j else 0) for j in range(n)]
        for i in range(n)
    ]
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        require(piv != -1, "Singular matrix in mat_inv")
        M[col], M[piv] = M[piv], M[col]
        d = M[col][col]
        M[col] = [v / d for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][c] - f * M[col][c] for c in range(2 * n)]
    return [row[n:] for row in M]


def mat_rank(A):
    m = len(A)
    n = len(A[0])
    M = [[Fraction(A[i][j]) for j in range(n)] for i in range(m)]
    r = 0
    for c in range(n):
        piv = -1
        for i in range(r, m):
            if M[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        M[r], M[piv] = M[piv], M[r]
        d = M[r][c]
        M[r] = [v / d for v in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [M[i][j] - f * M[r][j] for j in range(n)]
        r += 1
    return r


def sub3(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def cross3(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot3(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def convex_hull_2d_on_plane(fpts, nrm):
    """Exact pure-Fraction 2D convex hull (CCW) of coplanar 3D points."""
    p0 = fpts[0]
    u = None
    for p in fpts[1:]:
        d = sub3(p, p0)
        if d != (0, 0, 0):
            u = d
            break
    require(u is not None, "Degenerate coplanar facet")
    v = cross3(nrm, u)
    map2 = {}
    for p in fpts:
        d = sub3(p, p0)
        map2[(dot3(d, u), dot3(d, v))] = p
    pts2 = sorted(map2.keys())

    def cross2(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower = []
    for p in pts2:
        while len(lower) >= 2 and cross2(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts2):
        while len(upper) >= 2 and cross2(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull2 = lower[:-1] + upper[:-1]
    return [map2[q] for q in hull2]


def hull_vol_3d(pts):
    """Exact pure-Fraction 3D convex hull volume via facet enumeration + 2D hull."""
    pts = sorted(set(pts))
    n = len(pts)
    O = (
        sum(p[0] for p in pts) / n,
        sum(p[1] for p in pts) / n,
        sum(p[2] for p in pts) / n,
    )
    facets = {}
    for i, j, k in itertools.combinations(range(n), 3):
        nrm = cross3(sub3(pts[j], pts[i]), sub3(pts[k], pts[i]))
        if nrm == (0, 0, 0):
            continue
        d_out = dot3(nrm, sub3(pts[i], O))
        if d_out == 0:
            continue
        if d_out < 0:
            nrm = (-nrm[0], -nrm[1], -nrm[2])
        rhs = dot3(nrm, pts[i])
        if all(dot3(nrm, p) <= rhs for p in pts):
            on_face = frozenset(idx for idx, p in enumerate(pts) if dot3(nrm, p) == rhs)
            if on_face not in facets:
                facets[on_face] = (nrm, rhs)
    vol = Fraction(0)
    for on_face, (nrm, _rhs) in facets.items():
        fpts = convex_hull_2d_on_plane([pts[idx] for idx in on_face], nrm)
        p0 = fpts[0]
        for a, b in zip(fpts[1:-1], fpts[2:]):
            tvol = abs(dot3(sub3(p0, O), cross3(sub3(a, O), sub3(b, O)))) / 6
            vol += tvol
    return vol


# ---------------------------------------------------------------------------
# CHECK 1: Theorem 2.2 (dim K = 3 Golden-Ratio Ceiling & Remark 2.3)
# ---------------------------------------------------------------------------

def check_1_dim3_golden_ratio():
    phi = (Fraction(1, 2), Fraction(1, 2))
    one = (Fraction(1), Fraction(0))
    require(q5_mul(phi, phi) == q5_add(one, phi), "phi^2 != 1 + phi")

    configs = [
        [(1, 0), (1, 2), (-1, 3), (-3, 1), (-1, -3)],
        [(1, 0), (1, 1), (0, 1), (-2, 1), (-1, -3)],
        [(3, 1), (1, 4), (-2, 3), (-4, -1), (1, -3)],
        [(5, 0), (2, 5), (-4, 3), (-4, -3), (2, -5)],
        [(8, 0), (2, 8), (-6, 5), (-6, -5), (2, -8)],
        [(13, 0), (4, 12), (-10, 8), (-10, -8), (4, -12)],
        [(21, 0), (6, 20), (-17, 12), (-17, -12), (6, -20)],
    ]
    max_min_T = Fraction(0)
    for u in configs:
        P = [[Fraction(0)] * 5 for _ in range(5)]
        for i in range(5):
            for j in range(5):
                P[i][j] = Fraction(abs(u[i][0] * u[j][1] - u[i][1] * u[j][0]))
        E = [P[i][(i + 1) % 5] for i in range(5)]
        D = [P[i][(i + 2) % 5] for i in range(5)]
        require(all(x > 0 for x in E) and all(x > 0 for x in D), "Degenerate 2D config")
        T = [E[i] * D[(i + 2) % 5] / (D[i] * D[(i - 1) % 5]) for i in range(5)]
        for i in range(5):
            require(T[i] * T[(i + 2) % 5] <= 1 + T[(i + 1) % 5], "Plucker inequality failed")
        t_min = min(T)
        require(q5_gt(phi, (t_min, Fraction(0))), "Rational 2D config exceeded phi")
        if t_min > max_min_T:
            max_min_T = t_min

    W = [
        [Fraction(1), Fraction(1), Fraction(-1), Fraction(-3), Fraction(-1)],
        [Fraction(0), Fraction(2), Fraction(3), Fraction(1), Fraction(-3)],
    ]
    P_W = [
        [abs(W[0][i] * W[1][j] - W[0][j] * W[1][i]) for j in range(5)]
        for i in range(5)
    ]
    E_W = [P_W[i][(i + 1) % 5] for i in range(5)]
    D_W = [P_W[i][(i + 2) % 5] for i in range(5)]
    T_W = [E_W[i] * D_W[(i + 2) % 5] / (D_W[i] * D_W[(i - 1) % 5]) for i in range(5)]
    require(E_W == [Fraction(2), Fraction(5), Fraction(8), Fraction(10), Fraction(3)], "Remark 2.3 E mismatch")
    require(D_W == [Fraction(3), Fraction(7), Fraction(6), Fraction(1), Fraction(1)], "Remark 2.3 D mismatch")
    require(
        T_W == [Fraction(4), Fraction(5, 21), Fraction(4, 21), Fraction(5), Fraction(21)],
        "Remark 2.3 T mismatch",
    )
    require(min(T_W) == Fraction(4, 21), "Remark 2.3 min T mismatch")

    W01_inv = mat_inv([[W[0][0], W[0][1]], [W[1][0], W[1][1]]])
    basis = []
    for free_idx in (2, 3, 4):
        rhs = [-W[0][free_idx], -W[1][free_idx]]
        x0 = W01_inv[0][0] * rhs[0] + W01_inv[0][1] * rhs[1]
        x1 = W01_inv[1][0] * rhs[0] + W01_inv[1][1] * rhs[1]
        vec = [x0, x1, Fraction(0), Fraction(0), Fraction(0)]
        vec[free_idx] = Fraction(1)
        require(sum(W[0][k] * vec[k] for k in range(5)) == 0, "Not in ker W row 0")
        require(sum(W[1][k] * vec[k] for k in range(5)) == 0, "Not in ker W row 1")
        basis.append(vec)

    def det3(M):
        return (
            M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
        )

    ratios = set()
    for i, j in itertools.combinations(range(5), 2):
        keep = [k for k in range(5) if k != i and k != j]
        M3 = [[basis[r][c] for c in keep] for r in range(3)]
        vol_ij = abs(det3(M3)) / 6
        det_w = P_W[i][j]
        require(det_w > 0 and vol_ij > 0, "Zero minor in 3D Jacobian check")
        ratios.add(vol_ij / det_w)
    require(len(ratios) == 1, "3D orthogonal-complement Jacobian ratio not constant")
    jac_const = next(iter(ratios))
    print(
        f"CHECK_1_DIM3_GOLDEN_RATIO: PASS max_rational_minT={max_min_T} "
        f"rem23_minT={min(T_W)} jac_ratio={jac_const}"
    )


# ---------------------------------------------------------------------------
# CHECK 2: Theorem 3.2 & Lemma 4.1 (Metric/Cut Rigidity & Cone Sigma)
# ---------------------------------------------------------------------------

def check_2_metric_cut_rigidity():
    cuts = []
    for mask in range(0, 15):
        S = {0} | {k for k in range(1, 5) if (mask >> (k - 1)) & 1}
        cuts.append(S)
    require(len(cuts) == 15, "Expected 15 cuts on K_5")

    non_adj_cuts = []
    strict_cuts = []
    for S in cuts:
        E = [1 if len({i, (i + 1) % 5} & S) == 1 else 0 for i in range(5)]
        D = [1 if len({i, (i + 2) % 5} & S) == 1 else 0 for i in range(5)]
        surpluses = [D[(i + 1) % 5] + D[(i + 3) % 5] - E[i] for i in range(5)]
        require(all(s >= 0 for s in surpluses), "Cut violated triangle inequality")
        if all(s == 0 for s in surpluses):
            non_adj_cuts.append(S)
        else:
            strict_cuts.append(S)

    require(len(non_adj_cuts) == 5, "Expected exactly 5 zero-surplus non-adjacent cuts")
    require(len(strict_cuts) == 10, "Expected exactly 10 strict-surplus cuts")

    C_circ = [[0] * 5 for _ in range(5)]
    for i in range(5):
        C_circ[i][(i + 1) % 5] += 1
        C_circ[i][(i + 2) % 5] += 1
        C_circ[i][(i - 1) % 5] -= 2
    require(mat_rank(C_circ) == 4, "Circulant operator rank != 4")
    for row in C_circ:
        require(sum(row) == 0, "1_5 not in ker(C_circ)")

    nus = []
    for k in range(5):
        nu = [Fraction(3) if j in (k, (k + 2) % 5) else Fraction(-2) for j in range(5)]
        require(sum(nu) == 0, "nu_k not in 1^perp")
        for i in range(5):
            lhs = abs(nu[i] - nu[(i + 1) % 5])
            rhs = abs(nu[i] - nu[(i + 3) % 5]) + abs(nu[(i + 1) % 5] - nu[(i + 3) % 5])
            require(lhs == rhs, "nu_k failed triangle equality")
        nus.append(nu)
    require(mat_rank(nus) == 4, "Rank of {nu_0..nu_4} != 4")
    for j in range(5):
        require(sum(nus[k][j] for k in range(5)) == 0, "sum nu_k != 0")

    u_star = [Fraction(3), Fraction(-4), Fraction(3), Fraction(2), Fraction(-4)]
    require(sum(u_star) == 0, "u* not in 1^perp")
    require(len(set(u_star)) == 3, "u* should have 3 distinct coordinate values")
    for i in range(5):
        lhs = abs(u_star[i] - u_star[(i + 1) % 5])
        rhs = abs(u_star[i] - u_star[(i + 3) % 5]) + abs(u_star[(i + 1) % 5] - u_star[(i + 3) % 5])
        require(lhs == rhs, "u* failed triangle equality")
    sum_e = sum(abs(u_star[i] - u_star[(i + 1) % 5]) for i in range(5))
    sum_d = sum(abs(u_star[i] - u_star[(i + 2) % 5]) for i in range(5))
    require(sum_e == 28 and sum_d == 14 and sum_e == 2 * sum_d, "u* cyclic ratio != 2")

    U_rows = [[u_star[(j - k) % 5] for j in range(5)] for k in range(5)]
    require(mat_rank(U_rows) == 4, "Rank of cyclic shifts of u* != 4")

    verts_S = []
    for drop in range(5):
        M = [U_rows[k] for k in range(5) if k != drop] + [[Fraction(1)] * 5]
        rhs = [Fraction(1)] * 4 + [Fraction(0)]
        Minv = mat_inv(M)
        x = tuple(sum(Minv[r][c] * rhs[c] for c in range(5)) for r in range(5))
        require(sum(U_rows[drop][j] * x[j] for j in range(5)) < 1, "S_{u*} vertex invalid")
        verts_S.append(x)
    require(len(verts_S) == 5, "S_{u*} vertex count != 5")
    for i in range(5):
        keep_e = [k for k in range(5) if k not in (i, (i + 1) % 5)]
        keep_d = [k for k in range(5) if k not in (i, (i + 2) % 5)]
        Ei = hull_vol_3d([tuple(x[k] for k in keep_e) for x in verts_S])
        Di = hull_vol_3d([tuple(x[k] for k in keep_d) for x in verts_S])
        require(Ei == Fraction(175, 933) and Di == Fraction(175, 1866), "S_{u*} volume mismatch")

    verts_B = []
    for free in range(5):
        others = [k for k in range(5) if k != free]
        M = [U_rows[k] for k in others] + [[Fraction(1)] * 5]
        Minv = mat_inv(M)
        for signs in itertools.product([-1, 1], repeat=4):
            rhs = [Fraction(s) for s in signs] + [Fraction(0)]
            x = tuple(sum(Minv[r][c] * rhs[c] for c in range(5)) for r in range(5))
            val = sum(U_rows[free][j] * x[j] for j in range(5))
            if -1 <= val <= 1 and x not in verts_B:
                verts_B.append(x)
    require(len(verts_B) == 30, "B_{u*} vertex count != 30")
    E_B0 = hull_vol_3d([tuple(x[k] for k in (2, 3, 4)) for x in verts_B])
    D_B0 = hull_vol_3d([tuple(x[k] for k in (1, 3, 4)) for x in verts_B])
    require(E_B0 == Fraction(322, 4665) and D_B0 == Fraction(161, 4665), "B_{u*} volume mismatch")

    print(
        "CHECK_2_METRIC_CUT_RIGIDITY: PASS cuts_zero_surplus=5 cuts_strict=10 "
        f"circ_rank=4 nu_rank=4 S_u*_D=175/1866 B_u*_D={D_B0}"
    )


# ---------------------------------------------------------------------------
# CHECK 3: Theorem 4.2 (Cut-Normal Subfamily K(1, t) & Monotonicity)
# ---------------------------------------------------------------------------

def g_facet(t):
    """Normalized 3-volume of facet y_0 = -1 of K(1, t) via inclusion-exclusion."""
    coeffs = (1, -4, 6, -4, 1)
    s = Fraction(0)
    for k, c in enumerate(coeffs):
        val = Fraction(5) - k * (t + 1)
        if val > 0:
            s += c * val * val * val
    return s


def check_3_blaschke_moduli_family():
    A = [[1 if j in (k, (k + 2) % 5) else 0 for j in range(5)] for k in range(5)]
    Ainv = mat_inv(A)

    t_values = [
        (Fraction(1, 4), 5),
        (Fraction(1, 2), 20),
        (Fraction(2, 3), 10),
        (Fraction(1, 1), 30),
        (Fraction(5, 4), 30),
        (Fraction(3, 2), 10),
        (Fraction(2, 1), 20),
        (Fraction(3, 1), 20),
        (Fraction(4, 1), 5),
    ]
    results = []
    for t, expected_verts in t_values:
        a = Fraction(1)
        b = t
        verts_y = []
        for free in range(5):
            others = [k for k in range(5) if k != free]
            for signs in itertools.product([-a, b], repeat=4):
                y_free = -sum(signs)
                if -a <= y_free <= b:
                    y = [Fraction(0)] * 5
                    for idx, val in zip(others, signs):
                        y[idx] = val
                    y[free] = y_free
                    yt = tuple(y)
                    if yt not in verts_y:
                        verts_y.append(yt)
        require(len(verts_y) == expected_verts, f"Vertex count mismatch at t={t}: {len(verts_y)}")
        verts_x = [
            [sum(Ainv[r][c] * y[c] for c in range(5)) for r in range(5)]
            for y in verts_y
        ]
        for x in verts_x:
            require(sum(x) == 0, "Vertex not in 1^perp")

        E0 = hull_vol_3d([tuple(x[k] for k in (2, 3, 4)) for x in verts_x])
        D0 = hull_vol_3d([tuple(x[k] for k in (1, 3, 4)) for x in verts_x])
        require(E0 > 0 and D0 > 0, f"Non-positive volume at t={t}")
        require(E0 == 2 * D0, f"E0 != 2*D0 at t={t}: {E0} vs {D0}")
        expected_D = (g_facet(t) + t * t * t * g_facet(Fraction(1) / t)) / 6
        require(D0 == expected_D, f"Closed-form D mismatch at t={t}: {D0} vs {expected_D}")

        if t in (Fraction(1), Fraction(4)):
            for i in range(5):
                keep_e = [k for k in range(5) if k not in (i, (i + 1) % 5)]
                keep_d = [k for k in range(5) if k not in (i, (i + 2) % 5)]
                Ei = hull_vol_3d([tuple(x[k] for k in keep_e) for x in verts_x])
                Di = hull_vol_3d([tuple(x[k] for k in keep_d) for x in verts_x])
                require(Ei == E0 and Di == D0, f"Z_5 symmetry failed at t={t}")
        results.append((t, len(verts_y), E0, D0))

    for t_end in (Fraction(1), Fraction(3, 2)):
        q_val = 31 * t_end * t_end - 88 * t_end + 56
        require(q_val < 0, f"h'(t) not negative at t={t_end}")

    rec = {r[0]: r for r in results}
    require(rec[Fraction(1)][2] == Fraction(46, 3) and rec[Fraction(1)][3] == Fraction(23, 3), "K_0 volume mismatch")
    require(rec[Fraction(4)][2] == Fraction(125, 3) and rec[Fraction(4)][3] == Fraction(125, 6), "S(1,4) volume mismatch")
    require(rec[Fraction(2, 3)][3] == Fraction(625, 162), "K(1,2/3) volume mismatch")
    require(rec[Fraction(3, 2)][3] == Fraction(625, 48), "K(1,3/2) volume mismatch")
    print(
        "CHECK_3_BLASCHKE_MODULI_FAMILY: PASS "
        + " ".join(f"t={t}(v={v},D={d})" for t, v, _e, d in results)
    )


# ---------------------------------------------------------------------------
# CHECK 4: Theorem 5.1 (Three-Tier Ladder phi < 2 < phi^2 & Strict Witnesses)
# ---------------------------------------------------------------------------

def check_4_three_tier_ladder():
    phi = (Fraction(1, 2), Fraction(1, 2))
    two = (Fraction(2), Fraction(0))
    phi2 = (Fraction(3, 2), Fraction(1, 2))
    require(q5_gt(two, phi), "2 <= phi")
    require(q5_gt(phi2, two), "phi^2 <= 2")

    t1 = Fraction(17, 10)
    require(q5_gt((t1, Fraction(0)), phi) and t1 < 2, "t1 not in (phi, 2)")
    alpha = (t1 - 1) / 2
    beta = (2 - t1) / 2
    require(alpha > 0 and beta > 0, "Cut weights not positive for T=17/10")
    require(4 * alpha + 2 * beta == t1 and 2 * alpha + 2 * beta == 1, "Cut decomposition mismatch")

    t2 = Fraction(5, 2)
    require(t2 > 2 and q5_gt(phi2, (t2, Fraction(0))), "t2 not in (2, phi^2)")
    lam1 = q5_sub(
        q5_mul((t2, Fraction(0)), (Fraction(-1, 2), Fraction(1, 2))),
        (Fraction(1, 2), Fraction(1, 2)),
    )
    lam2 = q5_add(
        q5_mul((t2, Fraction(0)), (Fraction(-1, 2), Fraction(-1, 2))),
        (Fraction(-1, 2), Fraction(1, 2)),
    )
    require(q5_gt((Fraction(0), Fraction(0)), lam1), "C_5(5/2) lam1 not < 0")
    require(q5_gt((Fraction(0), Fraction(0)), lam2), "C_5(5/2) lam2 not < 0")
    weighted_sum = 5 * (2 - t2)
    require(weighted_sum == Fraction(-5, 2) and weighted_sum < 0, "Weighted sum not negative")

    print(f"CHECK_4_THREE_TIER_LADDER: PASS t1={t1}(alpha={alpha},beta={beta}) t2={t2}(W={weighted_sum}<0)")




# ---------------------------------------------------------------------------
# CHECK 5: Section 6 Open Question 3 (5D Parallelotope Exceeding Golden Ratio)
# ---------------------------------------------------------------------------

def check_5_dim5_exceeds_phi():
    B = [
        [106, 94, 31, -38, 31],
        [-200, -130, -134, 52, -134],
        [19, -70, 12, 28, -30],
        [164, 2, 41, -43, 2],
        [136, 89, 107, -35, 107],
    ]
    A = mat_inv(B)

    def det3(M):
        return (
            M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
        )

    P = [[Fraction(0)] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(i + 1, 5):
            rows = [r for r in range(5) if r != i and r != j]
            s = Fraction(0)
            for cols in itertools.combinations(range(5), 3):
                M3 = [[A[r][c] for c in cols] for r in rows]
                s += abs(det3(M3))
            P[i][j] = P[j][i] = 8 * s

    E = [P[i][(i + 1) % 5] for i in range(5)]
    D = [P[i][(i + 2) % 5] for i in range(5)]
    require(all(x > 0 for x in E) and all(x > 0 for x in D), "Non-positive parallelotope projection")
    T = [E[i] * D[(i + 2) % 5] / (D[i] * D[(i - 1) % 5]) for i in range(5)]
    min_T = min(T)
    expected = Fraction(277732122, 152381371)
    require(min_T == expected, f"5D parallelotope min T mismatch: {min_T}")
    require(min_T > Fraction(1822, 1000), "5D parallelotope min T not > 1.822")
    phi = (Fraction(1, 2), Fraction(1, 2))
    require(q5_gt((min_T, Fraction(0)), phi), "5D parallelotope min T not > phi")
    print(f"CHECK_5_DIM5_EXCEEDS_PHI: PASS minT={min_T} gt_1822_1000=True gt_phi=True")


def run_negative_control():
    """Deliberately feed C_5(5/2) into the flat-body global bound test; must reject (exit 2)."""
    t_bad = Fraction(5, 2)
    weighted_sum = 5 * (2 - t_bad)
    require(weighted_sum >= 0, f"C_5(5/2) violates flat-body bound: weighted_sum={weighted_sum} < 0")


def main():
    if "--negative" in sys.argv:
        run_negative_control()
        sys.exit(0)
    check_1_dim3_golden_ratio()
    check_2_metric_cut_rigidity()
    check_3_blaschke_moduli_family()
    check_4_three_tier_ladder()
    check_5_dim5_exceeds_phi()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
