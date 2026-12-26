#!/usr/bin/env python3
"""Exact rational (pure-Fraction) verification suite for:
  Even-Cycle Ptolemaic Rigidity: Alternating-Ratio Barriers, Ellipsoid
  Universality, and Universal Parallelotope Escape in All Even Dimensions.

Pure Fraction / integer arithmetic only (zero float literals, zero float calls,
zero assert statements). Supports --negative mode (exits with code 2 on a
deliberately inverted barrier claim evaluated on the computed witness).
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(2)


def check(cond, msg):
    if not cond:
        fail(msg)


def det_exact(M):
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


def rank_exact(M):
    rows = [[Fraction(x) for x in r] for r in M]
    m = len(rows)
    n = len(rows[0])
    rk = 0
    for c in range(n):
        piv = None
        for r in range(rk, m):
            if rows[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][c]
        rows[rk] = [x / pv for x in rows[rk]]
        for r in range(m):
            if r != rk and rows[r][c] != 0:
                fac = rows[r][c]
                rows[r] = [rows[r][j] - fac * rows[rk][j] for j in range(n)]
        rk += 1
    return rk


def inertia_symmetric_exact(M):
    """Exact inertia (n_pos, n_zero, n_neg) of a symmetric Fraction matrix
    via Bunch-Kaufman-style 1x1 and 2x2 congruence reduction."""
    n = len(M)
    A = [row[:] for row in M]
    pos = 0
    neg = 0
    zero = 0
    active = list(range(n))
    while active:
        piv = None
        for idx in active:
            if A[idx][idx] != 0:
                piv = idx
                break
        if piv is not None:
            d = A[piv][piv]
            if d > 0:
                pos += 1
            else:
                neg += 1
            rest = [idx for idx in active if idx != piv]
            inv_d = Fraction(1) / d
            for r in rest:
                if A[r][piv] != 0:
                    fac = A[r][piv] * inv_d
                    for c in rest:
                        A[r][c] -= fac * A[piv][c]
            for r in rest:
                A[r][piv] = Fraction(0)
                A[piv][r] = Fraction(0)
            A[piv][piv] = Fraction(0)
            active = rest
            continue
        pair = None
        for i_pos in range(len(active)):
            u = active[i_pos]
            for j_pos in range(i_pos + 1, len(active)):
                v = active[j_pos]
                if A[u][v] != 0:
                    pair = (u, v)
                    break
            if pair is not None:
                break
        if pair is None:
            zero += len(active)
            break
        u, v = pair
        b = A[u][v]
        pos += 1
        neg += 1
        rest = [idx for idx in active if idx != u and idx != v]
        inv_b = Fraction(1) / b
        for r in rest:
            aru = A[r][u]
            arv = A[r][v]
            if aru != 0 or arv != 0:
                for c in rest:
                    A[r][c] -= inv_b * (aru * A[v][c] + arv * A[u][c])
        for r in rest:
            A[r][u] = Fraction(0)
            A[u][r] = Fraction(0)
            A[r][v] = Fraction(0)
            A[v][r] = Fraction(0)
        A[u][v] = Fraction(0)
        A[v][u] = Fraction(0)
        active = rest
    return (pos, zero, neg)


def alpha_pow_2k_exact(P):
    """Return alpha(P)^{2k} = (prod P_{2r, 2r+1}) / (prod P_{2r+1, 2r+2})."""
    n = len(P)
    k = n // 2
    num = Fraction(1)
    den = Fraction(1)
    for r in range(k):
        num *= P[2 * r][(2 * r + 1) % n]
        den *= P[2 * r + 1][(2 * r + 2) % n]
    return num / den


def R_m_sq_exact(P, alpha_sq):
    """Given exact alpha^2 = alpha_sq (when rational), return list of R_m^{(2k)}(P)^2."""
    n = len(P)
    res = []
    for m in range(n):
        fac = alpha_sq if (m % 2 == 0) else (Fraction(1) / alpha_sq)
        val = fac * (P[m][(m + 2) % n] * P[(m + 1) % n][(m + 3) % n]) / (
            P[m][(m + 1) % n] * P[(m + 2) % n][(m + 3) % n]
        )
        res.append(val)
    return res


def check_all_ptolemy(P):
    """Return (all_hold, first_violation_quadruple_or_None, excess)."""
    n = len(P)
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                for d in range(c + 1, n):
                    lhs = P[a][c] * P[b][d]
                    rhs = P[a][b] * P[c][d] + P[a][d] * P[b][c]
                    if lhs > rhs:
                        return (False, (a, b, c, d), lhs - rhs)
    return (True, None, Fraction(0))


def check_all_triangle(P):
    n = len(P)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            for l in range(n):
                if l == i or l == j:
                    continue
                if P[i][j] > P[i][l] + P[l][j]:
                    return False
    return True


def count_triangle_violations(P):
    n = len(P)
    cnt = 0
    for i in range(n):
        for j in range(i + 1, n):
            for l in range(n):
                if l != i and l != j and P[i][j] > P[i][l] + P[l][j]:
                    cnt += 1
    return cnt


def proj_area_matrix_exact(V):
    """Exact projection-area matrix for a zonotope whose generators are the columns of V."""
    n = len(V)
    m = len(V[0])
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
    return P


def proj_area_matrix_int(G):
    """Exact integer projection-area matrix for an integer generator matrix G."""
    n = len(G)
    m = len(G[0])
    P = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            s = 0
            for a in range(m):
                for b in range(a + 1, m):
                    det = G[i][a] * G[j][b] - G[i][b] * G[j][a]
                    s += det if det >= 0 else -det
            P[i][j] = s
            P[j][i] = s
    return P


def sixth_root_bracket(frac_val, scale):
    """Pure-integer binary search for k/scale <= frac_val^(1/6) < (k+1)/scale."""
    num = frac_val.numerator * (scale ** 6)
    den = frac_val.denominator
    target = num // den
    lo = 0
    hi = 10 * scale
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** 6 <= target:
            lo = mid
        else:
            hi = mid
    a_lo = Fraction(lo, scale)
    a_hi = Fraction(lo + 1, scale)
    check(a_lo ** 6 <= frac_val < a_hi ** 6, "Sixth-root bracket failed")
    return a_lo, a_hi


def matmul_int(X, Y):
    m = len(X)
    p = len(X[0])
    q = len(Y[0])
    return [
        [sum(X[i][k] * Y[k][j] for k in range(p)) for j in range(q)]
        for i in range(m)
    ]


def build_alternating_cycle_metric(k, alpha):
    """Shortest-path metric on 2k-cycle with alternating edge lengths alpha, 1/alpha."""
    n = 2 * k
    edges = [alpha if (i % 2 == 0) else (Fraction(1) / alpha) for i in range(n)]
    total = sum(edges, Fraction(0))
    D = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            d1 = sum(edges[i:j], Fraction(0))
            d2 = total - d1
            d = d1 if d1 <= d2 else d2
            D[i][j] = d
            D[j][i] = d
    return D


def build_inscribed_alternating_sq(k, alpha_sq, two_cos_pi_over_k):
    """Build exact squared chord matrix H = R_{2k}(alpha)^2 for k=2, 3."""
    c_sq = alpha_sq + Fraction(1) / alpha_sq + two_cos_pi_over_k
    if k == 2:
        H = [[Fraction(0) for _ in range(4)] for _ in range(4)]
        for i in range(4):
            for j in range(4):
                if i == j:
                    continue
                step = (j - i) % 4
                if step == 2:
                    H[i][j] = c_sq
                elif (step == 1 and i % 2 == 0) or (step == 3 and i % 2 == 1):
                    H[i][j] = alpha_sq
                else:
                    H[i][j] = Fraction(1) / alpha_sq
        return H
    if k == 3:
        d3_sq = alpha_sq + Fraction(1) / alpha_sq + Fraction(2)
        H = [[Fraction(0) for _ in range(6)] for _ in range(6)]
        for i in range(6):
            for j in range(6):
                if i == j:
                    continue
                step = (j - i) % 6
                if step in (2, 4):
                    H[i][j] = c_sq
                elif step == 3:
                    H[i][j] = d3_sq
                elif (step == 1 and i % 2 == 0) or (step == 5 and i % 2 == 1):
                    H[i][j] = alpha_sq
                else:
                    H[i][j] = Fraction(1) / alpha_sq
        return H
    fail("Unsupported k for rational H")


def run_all(negative_mode=False):
    print("=== Even-Cycle Ptolemaic Rigidity: Exact Rational Verification ===")

    # 1. Exact Lorentzian-cone sharpness & inscribed 2k-gon rigidity for k=2, 3
    print("\n[1] Inscribed alternating 2k-gon & Lorentzian-cone sharpness (k=2, 3):")
    for k, two_cos in [(2, Fraction(0)), (3, Fraction(1))]:
        n = 2 * k
        for alpha in [Fraction(1), Fraction(3, 2), Fraction(2)]:
            a2 = alpha * alpha
            H = build_inscribed_alternating_sq(k, a2, two_cos)
            D_diag = [Fraction(i + 2, i + 1) for i in range(n)]
            H_scaled = [[D_diag[i] * D_diag[j] * H[i][j] for j in range(n)] for i in range(n)]
            check(alpha_pow_2k_exact(H_scaled) == alpha_pow_2k_exact(H), "alpha invariance failed")
            R_H_sq = R_m_sq_exact(H_scaled, a2 * a2)
            target_H = a2 + Fraction(1) / a2 + two_cos
            for m in range(n):
                check(R_H_sq[m] == target_H * target_H, "H barrier equality failed")
            iner = inertia_symmetric_exact(H_scaled)
            check(iner[0] == 1, "H must be Lorentzian (n_+=1)")
            print(
                f"  n={n}, alpha={alpha}: alpha(H)={a2}, R_m(H)={target_H}, "
                f"inertia(H)={iner} [PASS]"
            )

    # 2. Exact rational cyclic 2k-gons on S^1 (via stereographic projection)
    print("\n[2] Rational cyclic 2k-gons on S^1 (k=2, 3, 4):")
    for k, ts in [
        (2, [Fraction(0), Fraction(1), Fraction(3), Fraction(7)]),
        (3, [Fraction(0), Fraction(1), Fraction(2), Fraction(4), Fraction(7), Fraction(11)]),
        (4, [Fraction(0), Fraction(1), Fraction(2), Fraction(3), Fraction(5), Fraction(8), Fraction(12), Fraction(17)]),
    ]:
        n = 2 * k
        P = [[abs(ts[i] - ts[j]) for j in range(n)] for i in range(n)]
        ok_pt, _, _ = check_all_ptolemy(P)
        check(ok_pt, "Cyclic 2k-gon must be Ptolemaic")
        eq_count = 0
        for a in range(n):
            for b in range(a + 1, n):
                for c in range(b + 1, n):
                    for d in range(c + 1, n):
                        check(P[a][c] * P[b][d] == P[a][b] * P[c][d] + P[a][d] * P[b][c], "Cyclic Ptolemy eq failed")
                        eq_count += 1
        print(f"  n={n}: all {eq_count} cyclic quadruples satisfy exact Ptolemy equality [PASS]")

    # 3. Full-dimensional ellipsoids E_A in R^{2k} (Veronese + strict rank-2 rigidity)
    print("\n[3] Full-dimensional ellipsoids E_A in R^{2k} (k=2, 3, 4):")
    for k, two_cos_lb in [
        (2, Fraction(0)),
        (3, Fraction(1)),
        (4, Fraction(1414213, 1000000)),
    ]:
        n = 2 * k
        A = [[Fraction(0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            A[i][i] = Fraction(7)
            A[i][(i + 1) % n] = Fraction(2)
            A[i][(i - 1) % n] = Fraction(2)
            if k >= 3:
                A[i][(i + 2) % n] = Fraction(1)
                A[i][(i - 2) % n] = Fraction(1)
        iner_A = inertia_symmetric_exact(A)
        check(iner_A == (n, 0, 0), f"A must be PD for n={n}")
        Q = [[Fraction(0) if i == j else (A[i][i] * A[j][j] - A[i][j] * A[i][j]) for j in range(n)] for i in range(n)]
        iner_Q = inertia_symmetric_exact(Q)
        check(iner_Q[0] == 1, f"Q = P(E_A)^2 must be Lorentzian (n_+=1) for n={n}")
        R_sq = Q[0][2] / Q[0][1]
        barrier_sq_lb = Fraction(2) + two_cos_lb
        check(R_sq < barrier_sq_lb, f"Full-dim ellipsoid must be strictly below barrier for n={n}")
        print(
            f"  n={n} (rank {n}): inertia(A)={iner_A}, inertia(P^2)={iner_Q}, "
            f"R^2={R_sq} < 2+2cos(pi/{k}) (>={barrier_sq_lb}) [PASS]"
        )

    # 4. Alternating 2k-cycle metric sharpness & strict Ptolemy violation
    print("\n[4] Alternating 2k-cycle metric barrier alpha + alpha^-1 (k=2, 3, 4, 5):")
    for k in [2, 3, 4, 5]:
        n = 2 * k
        for alpha in [Fraction(1), Fraction(3, 2)]:
            D = build_alternating_cycle_metric(k, alpha)
            check(check_all_triangle(D), "Cycle metric triangle inequality failed")
            a2 = alpha * alpha
            R_sq = R_m_sq_exact(D, a2)
            target_sq = (alpha + Fraction(1) / alpha) ** 2
            for m in range(n):
                check(R_sq[m] == target_sq, "Cycle metric barrier equality failed")
            ok_pt, quad, viol = check_all_ptolemy(D)
            check(not ok_pt, "Alternating cycle metric must violate Ptolemy")
            print(
                f"  n={n:2d}, alpha={str(alpha):>3s}: R_m^2={R_sq[0]} == (alpha+1/alpha)^2, "
                f"Ptolemy violated at {quad} by {viol} [PASS]"
            )

    # 5. Universal even-dimensional parallelotope escape Z_{2k}(eps)
    print("\n[5] Universal full-dimensional 2k-parallelotope escape (k=2, 3, 4, 5):")
    check(Fraction(1414214, 1000000) ** 2 > Fraction(2), "sqrt(2) upper bound check failed")
    check((Fraction(2) * Fraction(1618034, 1000000) - Fraction(1)) ** 2 > Fraction(5), "phi upper bound check failed")

    two_cos_ubs = {
        2: Fraction(0),
        3: Fraction(1),
        4: Fraction(1414214, 1000000),
        5: Fraction(1618034, 1000000),
    }

    for k in [2, 3, 4, 5]:
        n = 2 * k
        eps = Fraction(1, 100 * k * k)
        z = [min(j, n - j) for j in range(n)]
        V = [
            [
                Fraction(1) + eps * z[(j - i) % n] - (eps * eps if i == j else Fraction(0))
                for j in range(n)
            ]
            for i in range(n)
        ]
        det_V = det_exact(V)
        check(det_V != 0, f"V_{n}(eps) must be nonsingular")
        P = proj_area_matrix_exact(V)
        check(alpha_pow_2k_exact(P) == Fraction(1), "Circulant parallelotope must have alpha=1")
        R_val = P[0][2] / P[0][1]
        R_sq = R_val * R_val
        barrier_sq_ub = Fraction(2) + two_cos_ubs[k]
        check(R_sq > barrier_sq_ub, f"Parallelotope Z_{n}(eps) must exceed barrier")
        ok_pt, quad, viol = check_all_ptolemy(P)
        check(not ok_pt, f"Parallelotope Z_{n}(eps) must violate Ptolemy")
        P_sq = [[P[i][j] * P[i][j] for j in range(n)] for i in range(n)]
        iner_Psq = inertia_symmetric_exact(P_sq)
        check(iner_Psq[0] >= 2, f"Expected n_+(P^2) >= 2 for n={n}, got {iner_Psq}")
        gini_lim = Fraction(2) - Fraction(2, k * k)
        scaled_R = (R_val.numerator * 1000000) // R_val.denominator
        dec_R = f"{scaled_R // 1000000}.{scaled_R % 1000000:06d}"
        print(
            f"  n={n:2d} (k={k}, eps=1/{100*k*k}): det!=0, R={R_val} (~{dec_R}), "
            f"Gini={gini_lim}, R^2 > {barrier_sq_ub}, inertia(P^2)={iner_Psq}, "
            f"Ptolemy violated at {quad} [PASS]"
        )

    # 6. Pure-rational certificate for 2 - 2/k^2 > 2*cos(pi/(2k)) for ALL k >= 2
    print("\n[6] Universal analytic escape certificate 2 - 2/k^2 > 2cos(pi/(2k)) (all k >= 2):")
    pi_lb = Fraction(314, 100)
    pi_ub = Fraction(315, 100)
    margin = (pi_lb * pi_lb) / Fraction(8) - (pi_ub ** 4) / Fraction(384 * 4)
    check(margin > Fraction(1), "Universal Taylor escape certificate failed")
    print(f"  Exact rational lower bound on k^2(1 - cos(pi/(2k))) for all k >= 2: {margin} > 1 [PASS]")

    # 7. Codimension-two 4-dimensional parallelotope counterexample in R^6 (Remark 6.2)
    print("\n[7] Codimension-two 4-dim parallelotope counterexample in R^6 (k=3, eps=1/1000):")
    eps_c2 = Fraction(1, 1000)
    z6 = [0, 1, 2, 3, 2, 1]
    V6 = [
        [Fraction(1) + eps_c2 * z6[(j - i) % 6] - (eps_c2 * eps_c2 if i == j else Fraction(0)) for j in range(6)]
        for i in range(6)
    ]
    c2_cols = [0, 1, 2, 4]
    G64 = [[V6[i][c] for c in c2_cols] for i in range(6)]
    rk = rank_exact(G64)
    check(rk == 4, f"Expected rank 4 for codim-2 generator, got {rk}")
    P_c2 = proj_area_matrix_exact(G64)
    a6_c2 = alpha_pow_2k_exact(P_c2)
    check(a6_c2 == Fraction(1), f"Expected alpha^6 == 1, got {a6_c2}")
    R2_c2 = R_m_sq_exact(P_c2, Fraction(1))
    min_R2_c2 = min(R2_c2)
    check(min_R2_c2 == Fraction(196770932336014995, 64312492266027994), "Unexpected exact min R^2")
    check(min_R2_c2 > Fraction(3), "Codim-2 parallelotope must exceed barrier sqrt(3)")
    pt_viols = 0
    for a in range(6):
        for b in range(a + 1, 6):
            for c in range(b + 1, 6):
                for d in range(c + 1, 6):
                    if P_c2[a][c] * P_c2[b][d] > P_c2[a][b] * P_c2[c][d] + P_c2[a][d] * P_c2[b][c]:
                        pt_viols += 1
    check(pt_viols == 11, f"Expected 11 cyclic Ptolemy violations, got {pt_viols}")
    print(f"  rank={rk}, alpha^6={a6_c2}, min R_m^2={min_R2_c2} > 3, Ptolemy violations={pt_viols} [PASS]")

    # 8. Exact discrete second-difference and rational-cosine DFT check for z^(2k) (Theorem 6.1(a))
    print("\n[8] Triangular-wave second difference & exact rational DFT modes (Theorem 6.1(a)):")
    for k in (2, 3, 4, 5):
        n = 2 * k
        z = [min(j, n - j) for j in range(n)]
        for j in range(n):
            d2 = z[(j + 1) % n] + z[(j - 1) % n] - 2 * z[j]
            exp_d2 = 2 if j == 0 else (-2 if j == k else 0)
            check(d2 == exp_d2, f"Second difference mismatch at k={k}, j={j}")
    rational_modes = [
        (2, 1, Fraction(0), Fraction(-2)),
        (3, 1, Fraction(1, 2), Fraction(-4)),
        (3, 3, Fraction(-1), Fraction(-1)),
        (4, 2, Fraction(0), Fraction(0)),
        (5, 5, Fraction(-1), Fraction(-1)),
    ]
    for k, s, cos_val, exp_zhat in rational_modes:
        n = 2 * k
        z = [min(j, n - j) for j in range(n)]
        c_prev, c_curr = Fraction(1), cos_val
        zhat_direct = Fraction(z[0]) * c_prev + Fraction(z[1]) * c_curr
        for j in range(2, n):
            c_next = 2 * cos_val * c_curr - c_prev
            zhat_direct += Fraction(z[j]) * c_next
            c_prev, c_curr = c_curr, c_next
        formula_val = Fraction(0) if s % 2 == 0 else Fraction(-2, 1) / (Fraction(1) - cos_val)
        check(zhat_direct == exp_zhat and formula_val == exp_zhat, f"DFT mismatch at (k={k}, s={s}): {zhat_direct} vs {formula_val}")
        print(f"  k={k}, s={s}: direct DFT={zhat_direct}, formula(0 if s even else -1/sin^2(pi*s/(2k)))={formula_val} [PASS]")

    # 9. Exact shifted first-order determinant expansion in Theorem 6.1(b)
    print("\n[9] Shifted first-order expansion V_ia V_jb - V_ib V_ja = eps*(y_{a-j}^(d) - y_{b-j}^(d)) + O(eps^2):")
    for k in (2, 3, 4, 5):
        n = 2 * k
        z = [min(j, n - j) for j in range(n)]
        pairs_checked = 0
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                d = (j - i) % n
                for a in range(n):
                    for b in range(a + 1, n):
                        true_c1 = (z[(a - i) % n] + z[(b - j) % n]) - (z[(b - i) % n] + z[(a - j) % n])
                        y_aj = z[(a - j + d) % n] - z[(a - j) % n]
                        y_bj = z[(b - j + d) % n] - z[(b - j) % n]
                        check(true_c1 == y_aj - y_bj, f"First-order coeff mismatch at k={k}, i={i}, j={j}, a={a}, b={b}")
                        pairs_checked += 1
        print(f"  k={k} (n={n}): all {pairs_checked} ordered (i!=j) x unordered {{a,b}} pairs match exactly [PASS]")

    # 10. Flat-body triangle-inequality counterexample (R^4) & metric-barrier counterexamples (R^6, Proposition 5.2(ii))
    print("\n[10] Flat-body triangle violation (R^4) & R^6 metric-barrier counterexamples (Proposition 5.2(ii)):")
    V_tri = [
        [Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(1)],
        [Fraction(1, 100), Fraction(1, 50)],
        [Fraction(1, 100), Fraction(1, 25)],
    ]
    check(rank_exact(V_tri) == 2, "R^4 flat body must have rank 2")
    P_tri = proj_area_matrix_exact(V_tri)
    for i in range(4):
        for j in range(4):
            if i != j:
                check(P_tri[i][j] > 0, "R^4 flat body must have strictly positive off-diagonal P")
    check(P_tri[0][1] == Fraction(1), "Expected P01 = 1")
    check(P_tri[0][2] + P_tri[2][1] == Fraction(3, 100), "Expected P02 + P21 = 3/100")
    check(P_tri[0][1] > P_tri[0][2] + P_tri[2][1], "Expected strict triangle violation P01 > P02 + P21")
    ok_pt_tri, _, _ = check_all_ptolemy(P_tri)
    check(ok_pt_tri, "2-dimensional body in R^4 must be Ptolemaic (Proposition 5.2(i))")
    print(f"  R^4 dim-2 flat zonotope: all P_ij > 0, P_01={P_tri[0][1]} > P_02+P_21={P_tri[0][2]+P_tri[2][1]}, Ptolemaic=True [PASS]")

    A_ce = [
        [-243004, 11138, 3646, -1571],
        [234236, -2158, 8504, -370],
        [-211052, -2516, -7076, -483],
        [245023, 10150, -2195, -567],
        [217688, 7535, -6303, 599],
        [183182, -7893, -3765, -2120],
    ]
    B_ce = [
        [59427, 1543, 35487, -62907, 35346],
        [-17598, -14469, -27906, 18637, 91405],
        [27043, 29077, -86536, -28611, -10776],
        [-11979, 94566, 21759, 12674, 16722],
    ]
    G_flat = matmul_int(A_ce, B_ce)
    S_pert = 10 ** 6
    G_full = [
        [S_pert * G_flat[i][j] for j in range(5)] + [1 if i == k else 0 for k in range(6)]
        for i in range(6)
    ]

    last_flat_cert = None
    for label, G_mat, exp_rk in [
        ("K_flat (G = A B)", G_flat, 4),
        ("K_full ([10^6 G | I_6])", G_full, 6),
    ]:
        rk_g = rank_exact(G_mat)
        check(rk_g == exp_rk, f"Expected rank {exp_rk} for {label}, got {rk_g}")
        P_int = proj_area_matrix_int(G_mat)
        for i in range(6):
            for j in range(6):
                if i != j:
                    check(P_int[i][j] > 0, f"Off-diagonal P must be positive for {label}")
        tri_v = count_triangle_violations(P_int)
        check(tri_v == 6, f"Expected 6 triangle violations for {label}, got {tri_v}")
        a6 = Fraction(
            P_int[0][1] * P_int[2][3] * P_int[4][5],
            P_int[1][2] * P_int[3][4] * P_int[5][0],
        )
        a_lo, a_hi = sixth_root_bracket(a6, 10 ** 12)
        check(a_lo > Fraction(1), f"Expected alpha > 1 for {label}")
        # Since x -> x + 1/x is strictly increasing on (1, inf), alpha + 1/alpha < a_hi + 1/a_hi
        rhs_ub = a_hi + Fraction(1) / a_hi
        rhs_ub_sq = rhs_ub * rhs_ub
        lb_sqs = []
        for m in range(6):
            Qm = Fraction(
                P_int[m][(m + 2) % 6] * P_int[(m + 1) % 6][(m + 3) % 6],
                P_int[m][(m + 1) % 6] * P_int[(m + 2) % 6][(m + 3) % 6],
            )
            if m % 2 == 0:
                lb_sq = a_lo * a_lo * Qm
            else:
                lb_sq = (Fraction(1) / (a_hi * a_hi)) * Qm
            lb_sqs.append(lb_sq)
        min_lb_sq = min(lb_sqs)
        check(min_lb_sq > rhs_ub_sq, f"Metric-barrier violation failed for {label}")
        if exp_rk == 4:
            last_flat_cert = (min_lb_sq, rhs_ub_sq)
        print(
            f"  R^6 {label}: rank={rk_g}, P_ij>0, tri_viols={tri_v}, "
            f"alpha in [{a_lo}, {a_hi}), min_m R_m^2 > (a_hi+1/a_hi)^2 [PASS]"
        )

    # 11. Exact R^6 counterexample: 2-D coordinate projection-area matrix with n_+(P) = 2 (Section 1)
    print("\n[11] Exact R^6 non-Lorentzian 2-D projection-area counterexample (Section 1):")
    verts_r6 = [
        (0, 0, 0, -1, -1, -1),
        (0, -1, 0, 0, 0, 0),
        (-1, -1, 0, 0, 0, 0),
        (0, 0, 1, 0, -1, 0),
        (0, 0, 1, -1, 0, 0),
        (-1, 0, 0, 0, 0, 0),
    ]

    def _hull_area_2d_exact(pts):
        pts = sorted(set(pts))
        if len(pts) < 3:
            return Fraction(0)
        def _cross(o, a, b):
            return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
        lower = []
        for pt in pts:
            while len(lower) >= 2 and _cross(lower[-2], lower[-1], pt) <= 0:
                lower.pop()
            lower.append(pt)
        upper = []
        for pt in reversed(pts):
            while len(upper) >= 2 and _cross(upper[-2], upper[-1], pt) <= 0:
                upper.pop()
            upper.append(pt)
        hull = lower[:-1] + upper[:-1]
        twice = 0
        for idx in range(len(hull)):
            x1, y1 = hull[idx]
            x2, y2 = hull[(idx + 1) % len(hull)]
            twice += x1 * y2 - x2 * y1
        return Fraction(abs(twice), 2)

    P_r6 = [[Fraction(0)] * 6 for _ in range(6)]
    for i in range(6):
        for j in range(6):
            if i != j:
                P_r6[i][j] = _hull_area_2d_exact([(v[i], v[j]) for v in verts_r6])
    h = Fraction(1, 2)
    exp_P_r6 = [
        [Fraction(0), Fraction(1), h, h, h, h],
        [Fraction(1), Fraction(0), h, h, h, h],
        [h, h, Fraction(0), Fraction(1), Fraction(1), h],
        [h, h, Fraction(1), Fraction(0), Fraction(1), h],
        [h, h, Fraction(1), Fraction(1), Fraction(0), h],
        [h, h, h, h, h, Fraction(0)],
    ]
    check(P_r6 == exp_P_r6, "R^6 counterexample P(K) mismatch")
    X_r6 = [
        [Fraction(6), Fraction(6), Fraction(-3), Fraction(-3), Fraction(-3), Fraction(2)],
        [Fraction(4), Fraction(4), Fraction(4), Fraction(4), Fraction(4), Fraction(3)],
    ]
    G_r6 = [
        [sum(X_r6[a][i] * P_r6[i][j] * X_r6[b][j] for i in range(6) for j in range(6)) for b in range(2)]
        for a in range(2)
    ]
    check(G_r6 == [[Fraction(24), Fraction(73, 2)], [Fraction(73, 2), Fraction(284)]], "R^6 Gram matrix mismatch")
    det_G_r6 = G_r6[0][0] * G_r6[1][1] - G_r6[0][1] * G_r6[1][0]
    check(G_r6[0][0] > 0 and det_G_r6 == Fraction(21935, 4) > 0, "R^6 Gram matrix not positive definite")
    iner_r6 = inertia_symmetric_exact(P_r6)
    check(iner_r6 == (2, 0, 4), f"Expected inertia (2, 0, 4) for R^6 counterexample, got {iner_r6}")
    print(f"  R^6 polytope K: all P_ij in {{1/2, 1}}, Gram=[[24, 73/2], [73/2, 284]] (det=21935/4 > 0), inertia={iner_r6} [PASS]")

    # 12. Negative-mode intentional corruption test on computed witness
    if negative_mode:
        print("\n[12] Negative-mode test: asserting inverted metric barrier on computed R^6 rank-4 witness...")
        min_lb_sq, rhs_ub_sq = last_flat_cert
        check(min_lb_sq <= rhs_ub_sq, "Negative-mode check triggered as expected on K_flat witness")

    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    run_all(negative_mode=neg)
