#!/usr/bin/env python3
"""Exact pure-integer stdlib verifier for coordinate boxes and fraction-free Bareiss-Fincke-Pohst certificates."""

from itertools import product
from math import isqrt


def gram_from_cols(cols):
    n = len(cols)
    m = len(cols[0])
    return [[sum(cols[i][t] * cols[j][t] for t in range(m)) for j in range(n)] for i in range(n)]


def det_bareiss(mat):
    n = len(mat)
    if n == 0:
        return 1
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    d_prev = 1
    for k in range(n - 1):
        piv = A[k][k]
        if piv == 0:
            return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                q, r = divmod(piv * A[i][j] - A[i][k] * A[k][j], d_prev)
                if r != 0:
                    raise ValueError("bareiss divisibility failed")
                A[i][j] = q
        d_prev = piv
    return A[n - 1][n - 1]


def bareiss_ldlt(G):
    n = len(G)
    A = [[G[i][j] for j in range(n)] for i in range(n)]
    d = [1] * (n + 1)
    M = [[0] * n for _ in range(n)]
    for k in range(n):
        d[k + 1] = A[k][k]
        if d[k + 1] <= 0:
            raise ValueError("non-positive-definite Gram matrix")
        for j in range(k, n):
            M[k][j] = A[k][j]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                q, r = divmod(A[k][k] * A[i][j] - A[i][k] * A[k][j], d[k])
                if r != 0:
                    raise ValueError("bareiss LDLT divisibility failed")
                A[i][j] = q
    return d, M


def box_limits_from_gram(G, R):
    n = len(G)
    Delta = det_bareiss(G)
    if Delta <= 0:
        raise ValueError("singular or non-positive-definite Gram matrix")
    lims = []
    for j in range(n):
        sub = [[G[r][c] for c in range(n) if c != j] for r in range(n) if r != j]
        Cjj = det_bareiss(sub)
        q, _ = divmod(R * Cjj, Delta)
        lims.append(isqrt(q))
    box_pts = 1
    for L in lims:
        box_pts *= (2 * L + 1)
    return Delta, lims, box_pts - 1


def quad_norm(G, z):
    n = len(G)
    return sum(z[i] * G[i][j] * z[j] for i in range(n) for j in range(n))


def enum_box_exact(G, R, lims):
    best = R + 1
    ties = []
    for z in product(*(range(-L, L + 1) for L in lims)):
        if not any(z):
            continue
        val = quad_norm(G, z)
        if val <= R:
            if val < best:
                best = val
                ties = [z]
            elif val == best:
                ties.append(z)
    return best, sorted(ties)


def enum_bareiss_ellipsoid(G, R):
    n = len(G)
    d, M = bareiss_ldlt(G)
    z = [0] * n
    visited = 0
    exact_div_ok = True
    best = R + 1
    ties = []

    def dfs(k, E):
        nonlocal visited, exact_div_ok, best, ties
        c = sum(M[k][j] * z[j] for j in range(k + 1, n))
        rhs = d[k] * E
        if rhs < 0:
            return
        s = isqrt(rhs)
        dk1 = d[k + 1]
        lo_q, lo_r = divmod(-s - c, dk1)
        lo = lo_q + (1 if lo_r > 0 else 0)
        hi, _ = divmod(s - c, dk1)
        for zk in range(lo, hi + 1):
            z[k] = zk
            Sk = dk1 * zk + c
            E_next, rem = divmod(rhs - Sk * Sk, dk1)
            if rem != 0:
                exact_div_ok = False
            if k == 0:
                if any(z):
                    visited += 1
                    norm = R - E_next
                    if norm < best:
                        best = norm
                        ties = [tuple(z)]
                    elif norm == best:
                        ties.append(tuple(z))
            else:
                dfs(k - 1, E_next)

    dfs(n - 1, d[n] * R)
    return visited, best, sorted(ties), exact_div_ok, d


def verify_2d_original(u, v):
    a = u[0] * u[0] + u[1] * u[1]
    b = u[0] * v[0] + u[1] * v[1]
    c = v[0] * v[0] + v[1] * v[1]
    det = a * c - b * b
    if det <= 0:
        return False, 0, set()
    R = a if a <= c else c
    q1, _ = divmod(R * c, det)
    q2, _ = divmod(R * a, det)
    lim1, lim2 = isqrt(q1), isqrt(q2)

    inside = {}
    for x in range(-lim1, lim1 + 1):
        for y in range(-lim2, lim2 + 1):
            if x == 0 and y == 0:
                continue
            inside[(x, y)] = a * x * x + 2 * b * x * y + c * y * y
    opt = min(inside.values())
    shortest = {xy for xy, val in inside.items() if val == opt}

    wider_shortest = set()
    for x in range(-lim1 - 3, lim1 + 4):
        for y in range(-lim2 - 3, lim2 + 4):
            if x == 0 and y == 0:
                continue
            val = a * x * x + 2 * b * x * y + c * y * y
            # Pure-integer cross-multiplied Cauchy-Schwarz check: det * x^2 <= val * c, det * y^2 <= val * a
            if det * x * x > val * c or det * y * y > val * a:
                return False, opt, shortest
            if val <= opt:
                wider_shortest.add((x, y))
    if wider_shortest != shortest:
        return False, opt, shortest
    return True, opt, shortest


def main():
    checks = 0
    fails = 0
    positive_checks = 0
    rejection_checks = 0

    def rec(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    # Check 1 (Positive control 1): All 496 nonsingular 2D bases with entries in [-2, 2]
    vectors = tuple(product(range(-2, 3), repeat=2))
    cases_2d = 0
    all_2d_ok = True
    for u, v in product(vectors, repeat=2):
        if u[0] * v[1] == u[1] * v[0]:
            continue
        ok, _, _ = verify_2d_original(u, v)
        if not ok:
            all_2d_ok = False
        cases_2d += 1
    pc1 = all_2d_ok and cases_2d == 496
    rec(pc1)
    if pc1:
        positive_checks += 1

    # Check 2 (Positive control 2): Printed 2D example ((2,1), (1,3))
    ok_ex, opt_ex, ties_ex = verify_2d_original((2, 1), (1, 3))
    G_ex = gram_from_cols(((2, 1), (1, 3)))
    vis_ex, opt_ell_ex, ties_ell_ex, div_ex, _ = enum_bareiss_ellipsoid(G_ex, 5)
    pc2 = (
        ok_ex
        and opt_ex == 5
        and ties_ex == {(1, 0), (-1, 0), (1, -1), (-1, 1)}
        and vis_ex == 4
        and opt_ell_ex == 5
        and set(ties_ell_ex) == ties_ex
        and div_ex
    )
    rec(pc2)
    if pc2:
        positive_checks += 1

    # Check 3: Boundary case k = 0 (B_0 = I_2 at R = 1): half-widths (1, 1), 8 box nonzero, 4 ellipsoid nonzero
    G0 = gram_from_cols(((1, 0), (0, 1)))
    Delta0, lims0, box_nz0 = box_limits_from_gram(G0, 1)
    opt_b0, ties_b0 = enum_box_exact(G0, 1, lims0)
    vis0, opt_e0, ties_e0, div_ok0, _ = enum_bareiss_ellipsoid(G0, 1)
    k0_ok = (
        Delta0 == 1
        and lims0 == [1, 1]
        and box_nz0 == 8
        and vis0 == 4
        and opt_b0 == 1
        and opt_e0 == 1
        and len(ties_b0) == 4
        and ties_b0 == ties_e0
        and div_ok0
    )
    rec(k0_ok)

    # Check 4: Unimodular skew family B_k = [[1, k], [0, 1]] for positive integers k in {1, 5, 10, 50}
    skew_ok = True
    for k in (1, 5, 10, 50):
        Gk = gram_from_cols(((1, 0), (k, 1)))
        Delta, lims, box_nz = box_limits_from_gram(Gk, 1)
        vis, opt, ties, div_ok, _ = enum_bareiss_ellipsoid(Gk, 1)
        if not (Delta == 1 and lims == [k, 1] and box_nz == 6 * k + 2 and vis == 4 and opt == 1 and len(ties) == 4 and div_ok):
            skew_ok = False
    rec(skew_ok)

    # Checks 5-9: Root lattices A2, A3, A4, D4, and skewed D4 (box == ellipsoid exact agreement)
    D4 = ((1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 1, 1))
    U = ((1, 2, 3, 1), (0, 1, 2, 1), (0, 0, 1, 2), (0, 0, 0, 1))
    D4_skew = tuple(
        tuple(sum(D4[r][t] * U[r][c] for r in range(4)) for t in range(4))
        for c in range(4)
    )
    specs = [
        ("A2", gram_from_cols(((1, -1, 0), (0, 1, -1))), 2, 3, 8, 6, 2, 6),
        ("A3", gram_from_cols(((1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1))), 2, 4, 26, 12, 2, 12),
        ("A4", gram_from_cols(((1, -1, 0, 0, 0), (0, 1, -1, 0, 0), (0, 0, 1, -1, 0), (0, 0, 0, 1, -1))), 2, 5, 80, 20, 2, 20),
        ("D4", gram_from_cols(D4), 2, 4, 134, 24, 2, 24),
        ("D4_skew", gram_from_cols(D4_skew), 2, 4, 944, 24, 2, 24),
    ]
    for _, G, R, exp_det, exp_box, exp_ell, exp_opt, exp_kiss in specs:
        Delta, lims, box_nz = box_limits_from_gram(G, R)
        opt_b, ties_b = enum_box_exact(G, R, lims)
        vis_e, opt_e, ties_e, div_ok, _ = enum_bareiss_ellipsoid(G, R)
        rec(
            Delta == exp_det
            and box_nz == exp_box
            and vis_e == exp_ell
            and opt_b == exp_opt
            and opt_e == exp_opt
            and len(ties_b) == exp_kiss
            and ties_b == ties_e
            and div_ok
        )

    # Check 10: E8 Cartan Gram matrix (det=1, box=30,405,374 vs Bareiss ellipsoid=240, exact kissing=240)
    G_E8 = [[2 if i == j else 0 for j in range(8)] for i in range(8)]
    for u_i, v_i in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7)):
        G_E8[u_i][v_i] = -1
        G_E8[v_i][u_i] = -1
    Delta8, lims8, box_nz8 = box_limits_from_gram(G_E8, 2)
    vis8, opt8, ties8, div8, d8 = enum_bareiss_ellipsoid(G_E8, 2)
    e8_ok = (
        Delta8 == 1
        and d8 == [1, 2, 3, 4, 5, 6, 7, 8, 1]
        and lims8 == [2, 5, 7, 6, 4, 3, 2, 4]
        and box_nz8 == 30405374
        and vis8 == 240
        and opt8 == 2
        and len(ties8) == 240
        and div8
    )
    rec(e8_ok)

    # Check 11 (Negative control 1): Shrinking D4 box limit 2->1 misses shortest vectors
    G_D4 = gram_from_cols(D4)
    _, ties_shrunk = enum_box_exact(G_D4, 2, [1, 1, 1, 1])
    nc1 = len(ties_shrunk) < 24
    rec(nc1)
    if nc1:
        rejection_checks += 1

    # Check 12 (Negative control 2): Singular Gram matrix is rejected
    nc2 = False
    try:
        bareiss_ldlt([[2, 2], [2, 2]])
    except ValueError:
        nc2 = True
    rec(nc2)
    if nc2:
        rejection_checks += 1

    # Check 13 (Negative control 3): Indefinite Gram matrix is rejected
    nc3 = False
    try:
        bareiss_ldlt([[1, 2], [2, 1]])
    except ValueError:
        nc3 = True
    rec(nc3)
    if nc3:
        rejection_checks += 1

    status = "LATTICE_BOX_PASS" if fails == 0 else "LATTICE_BOX_FAIL"
    print(
        f"{status} checks={checks} fails={fails} "
        f"bases2d={cases_2d} example={opt_ex}/{len(ties_ex)} "
        f"k0={lims0[0]}x{lims0[1]}/{box_nz0}_vs_{vis0} "
        f"d4_skew=944_vs_24 e8_box={box_nz8}_vs_ell={vis8}_kiss={len(ties8)} "
        f"positive_checks={positive_checks} rejection_checks={rejection_checks}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
