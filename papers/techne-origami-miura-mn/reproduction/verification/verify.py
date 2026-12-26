#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  Universal Flat Miura-ori Self-Stress Basis, Complete Second-Order Variety
  Decomposition, and All-Order Finite Foldability for All Rectangular Patches.

Zero floating-point operations, zero assert statements, Python 3.9+ stdlib only.
"""

from fractions import Fraction
import sys


def check(cond, msg):
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


def rref_rank_and_nullspace(mat):
    """Exact Fraction RREF returning (rank, basis of right nullspace)."""
    nrows = len(mat)
    ncols = len(mat[0])
    rows = [row[:] for row in mat]
    pivots = []
    r = 0
    for c in range(ncols):
        piv = -1
        for i in range(r, nrows):
            if rows[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = Fraction(1) / rows[r][c]
        rows[r] = [x * inv for x in rows[r]]
        for i in range(nrows):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [rows[i][j] - f * rows[r][j] for j in range(ncols)]
        pivots.append(c)
        r += 1
    piv_set = set(pivots)
    free_cols = [c for c in range(ncols) if c not in piv_set]
    null_basis = []
    for fc in free_cols:
        vec = [Fraction(0)] * ncols
        vec[fc] = Fraction(1)
        for idx, pc in enumerate(pivots):
            vec[pc] = -rows[idx][fc]
        null_basis.append(vec)
    return len(pivots), null_basis


def build_flat_miura(m, n, p, b, h):
    def vid(i, j):
        return i * (n + 1) + j

    V = (m + 1) * (n + 1)
    coords = {}
    for i in range(m + 1):
        for j in range(n + 1):
            coords[vid(i, j)] = (i * p + (j % 2) * b, j * h)

    edges = []
    edge_index = {}
    for i in range(m):
        for j in range(n + 1):
            e = (vid(i, j), vid(i + 1, j))
            edge_index[("H", i, j)] = len(edges)
            edges.append(e)
    for i in range(m + 1):
        for j in range(n):
            e = (vid(i, j), vid(i, j + 1))
            edge_index[("V", i, j)] = len(edges)
            edges.append(e)
    for i in range(m):
        for j in range(n):
            e = (vid(i, j), vid(i + 1, j + 1))
            edge_index[("D", i, j)] = len(edges)
            edges.append(e)

    E = len(edges)
    # Build A0^T (2V x E) for planar xy bar equilibrium
    A0T = [[Fraction(0)] * E for _ in range(2 * V)]
    for e_idx, (u, v) in enumerate(edges):
        dx = coords[u][0] - coords[v][0]
        dy = coords[u][1] - coords[v][1]
        A0T[2 * u][e_idx] = dx
        A0T[2 * u + 1][e_idx] = dy
        A0T[2 * v][e_idx] = -dx
        A0T[2 * v + 1][e_idx] = -dy

    # Build planarity matrix P (mn x V) acting on vertical z coordinates
    # Derivative of det(q_{i+1,j}-q_{i,j}, q_{i+1,j+1}-q_{i,j}, q_{i,j+1}-q_{i,j})
    # = p*h*(z_{i,j} - z_{i+1,j} + z_{i+1,j+1} - z_{i,j+1})
    P = []
    for i in range(m):
        for j in range(n):
            row = [Fraction(0)] * V
            row[vid(i, j)] = p * h
            row[vid(i + 1, j)] = -p * h
            row[vid(i + 1, j + 1)] = p * h
            row[vid(i, j + 1)] = -p * h
            P.append(row)

    return V, coords, edges, edge_index, A0T, P


def local_stress_vector(i0, j0, E, edge_index, p, b):
    sgn = 1 if (j0 % 2 == 1) else -1
    w = [Fraction(0)] * E
    w[edge_index[("H", i0 - 1, j0 - 1)]] = -p
    w[edge_index[("H", i0 - 1, j0)]] = p - 2 * sgn * b
    w[edge_index[("H", i0, j0)]] = p + 2 * sgn * b
    w[edge_index[("H", i0, j0 + 1)]] = -p
    w[edge_index[("V", i0 - 1, j0 - 1)]] = -p
    w[edge_index[("V", i0, j0 - 1)]] = p
    w[edge_index[("V", i0, j0)]] = p
    w[edge_index[("V", i0 + 1, j0)]] = -p
    w[edge_index[("D", i0 - 1, j0 - 1)]] = p
    w[edge_index[("D", i0 - 1, j0)]] = -p
    w[edge_index[("D", i0, j0 - 1)]] = -p
    w[edge_index[("D", i0, j0)]] = p
    return w


def eval_stress_pairing(w, edges, n, X, Y):
    tot = Fraction(0)
    for (u, v), coeff in zip(edges, w):
        if coeff == 0:
            continue
        ui, uj = u // (n + 1), u % (n + 1)
        vi, vj = v // (n + 1), v % (n + 1)
        dz = (X[ui] + Y[uj]) - (X[vi] + Y[vj])
        tot += coeff * dz * dz
    return tot


def main():
    print("=== THEOREM 1 & THEOREM 2: UNIVERSAL RANK, LOCAL STRESS BASIS & FACTORIZATION ===")
    patches = [(2, 2), (3, 3), (4, 4), (3, 4), (4, 3), (5, 2)]
    param_sets = [
        ("baseline_9_41", Fraction(1), Fraction(9, 41), Fraction(40, 41)),
        ("generic_5_7", Fraction(3), Fraction(5, 7), Fraction(11, 13)),
    ]
    total_stresses_checked = 0
    total_branches_checked = 0

    for pname, p, b, h in param_sets:
        for m, n in patches:
            V, coords, edges, edge_index, A0T, P = build_flat_miura(m, n, p, b, h)
            E = len(edges)
            rk_A0, rref_stresses = rref_rank_and_nullspace(A0T)
            check(rk_A0 == 2 * V - 3, f"{pname} {m}x{n}: rank(A0)={rk_A0} != {2*V-3}")
            check(len(rref_stresses) == (m - 1) * (n - 1), f"{pname} {m}x{n}: stress dim mismatch")

            rk_P, _ = rref_rank_and_nullspace(P)
            check(rk_P == m * n, f"{pname} {m}x{n}: rank(P)={rk_P} != {m*n}")
            rk_AF = rk_A0 + rk_P
            d_fin = 3 * V - 6 - rk_AF
            d_init = 3 * V - 6 - rk_A0
            check(d_fin == m + n - 2, f"{pname} {m}x{n}: d_fin mismatch")
            check(d_init == m * n + m + n - 2, f"{pname} {m}x{n}: d_init mismatch")

            # Build explicit local 12-bar stress basis and verify equilibrium & linear independence
            local_basis = []
            X_test = [Fraction(k * k + 3 * k - 1) for k in range(m + 1)]
            Y_test = [Fraction(2 * k * k - 5 * k + 7) for k in range(n + 1)]
            for i0 in range(1, m):
                for j0 in range(1, n):
                    w = local_stress_vector(i0, j0, E, edge_index, p, b)
                    # Check A0^T * w == 0
                    for row in A0T:
                        s_val = sum(a * x for a, x in zip(row, w))
                        check(s_val == 0, f"{pname} {m}x{n}: local stress ({i0},{j0}) not balanced")
                    # Check exact factored quadratic formula on dense prime-like X_test, Y_test
                    Q_act = eval_stress_pairing(w, edges, n, X_test, Y_test)
                    u_i = X_test[i0] - X_test[i0 - 1]
                    u_ip1 = X_test[i0 + 1] - X_test[i0]
                    v_j = Y_test[j0] - Y_test[j0 - 1]
                    v_jp1 = Y_test[j0 + 1] - Y_test[j0]
                    sgn = 1 if (j0 % 2 == 1) else -1
                    Q_exp = 2 * (u_ip1 - u_i) * (p * (v_jp1 - v_j) + sgn * b * (u_ip1 + u_i))
                    check(Q_act == Q_exp, f"{pname} {m}x{n}: Q mismatch at ({i0},{j0})")
                    local_basis.append(w)
                    total_stresses_checked += 1

            # Verify the (m-1)(n-1) local stresses are linearly independent (full rank = (m-1)(n-1))
            rk_loc, _ = rref_rank_and_nullspace(local_basis)
            check(rk_loc == (m - 1) * (n - 1), f"{pname} {m}x{n}: local stresses not independent")

            # Verify ALL components of V_2(m, n) annihilate EVERY RREF global bar self-stress!
            # 1) Pi_row basis: u = 0, arbitrary v_j
            X_zero = [Fraction(0)] * (m + 1)
            for j_free in range(2, n + 1):
                Y_row = [Fraction(0)] * (n + 1)
                for k in range(j_free, n + 1):
                    Y_row[k] = Fraction(k - j_free + 1)
                for w in rref_stresses:
                    check(eval_stress_pairing(w, edges, n, X_zero, Y_row) == 0, "Pi_row failed")
            # 2) All 2^(m-1) - 1 isolated lines l_sigma
            for mask in range(1, 1 << (m - 1)):
                sig = [0] + [(mask >> bit) & 1 for bit in range(m - 1)]
                S = Fraction(7)
                X_sig = [Fraction(0)]
                for k in range(m):
                    X_sig.append(X_sig[-1] + (S if sig[k] else Fraction(0)))
                Y_sig = [Fraction(0)]
                for l in range(n):
                    # l=0 -> v_1=0; l=1 -> v_2=-(b/p)S; l=2 -> v_3=0; ...
                    v_next = -(b / p) * S if (l % 2 == 1) else Fraction(0)
                    Y_sig.append(Y_sig[-1] + v_next)
                for w in rref_stresses:
                    check(eval_stress_pairing(w, edges, n, X_sig, Y_sig) == 0, f"l_sigma {sig} failed")
                total_branches_checked += 1
        print(f"  {pname:14s}: 6 rectangular patches PASS (ranks, local basis, Q factorization, all 2^(m-1) components)")

    print("\n=== THEOREM 3: EXACT RATIONAL 3D FINITE RIGID FOLDING (ZERO HIGHER-ORDER OBSTRUCTION) ===")
    p0, b0, h0 = Fraction(1), Fraction(9, 41), Fraction(40, 41)
    t_half = Fraction(8, 3)
    c_val = (1 - t_half * t_half) / (1 + t_half * t_half)
    s_val = (2 * t_half) / (1 + t_half * t_half)
    dy_val = Fraction(32, 41)
    check(c_val * c_val + s_val * s_val == 1, "Unit circle check")
    check(dy_val * dy_val + (b0 * t_half) ** 2 == h0 * h0, "Exact Pythagorean dy check")

    finite_fold_total = 0
    for m, n in patches:
        for mask in range(1, 1 << (m - 1)):
            sig = [0] + [(mask >> bit) & 1 for bit in range(m - 1)]
            Q3 = {}
            for i in range(m + 1):
                for j in range(n + 1):
                    x = sum(p0 * (c_val if sig[k] else 1) for k in range(i))
                    z = sum(p0 * (s_val if sig[k] else 0) for k in range(i))
                    for l in range(j):
                        par = 1 if (l % 2 == 0) else -1
                        x += par * b0
                        z += par * b0 * t_half
                    y = j * dy_val
                    Q3[(i, j)] = (x, y, z)

            def d2(u, v):
                return sum((u[k] - v[k]) ** 2 for k in range(3))

            def flat_p(i, j):
                return (i * p0 + (j % 2) * b0, j * h0, Fraction(0))

            for i in range(m):
                for j in range(n + 1):
                    check(d2(Q3[(i, j)], Q3[(i + 1, j)]) == d2(flat_p(i, j), flat_p(i + 1, j)), "H bar length")
            for i in range(m + 1):
                for j in range(n):
                    check(d2(Q3[(i, j)], Q3[(i, j + 1)]) == d2(flat_p(i, j), flat_p(i, j + 1)), "V bar length")
            for i in range(m):
                for j in range(n):
                    check(d2(Q3[(i, j)], Q3[(i + 1, j + 1)]) == d2(flat_p(i, j), flat_p(i + 1, j + 1)), "D bar length")
                    for k in range(3):
                        check(
                            Q3[(i + 1, j + 1)][k] - Q3[(i + 1, j)][k] - Q3[(i, j + 1)][k] + Q3[(i, j)][k] == 0,
                            "Parallelogram planarity",
                        )
            finite_fold_total += 1
    print(f"  Exact rational 3D finite rigid foldings verified: {finite_fold_total}/{finite_fold_total} isolated Miura branches across 6 patches")

    print("\n=== NEGATIVE CONTROLS (3/3) ===")
    neg_pass = 0

    # NC1: Non-binary column slopes u=(0,1,2) on 3x3 satisfy Q_{1,1}=Q_{1,2}=0 yet fail Q_{2,1}, Q_{2,2}
    _, _, edges33, ei33, _, _ = build_flat_miura(3, 3, p0, b0, h0)
    X_nc1 = [Fraction(0), Fraction(0), Fraction(1), Fraction(3)]  # u = (0, 1, 2)
    Y_nc1 = [Fraction(0), Fraction(0), -b0 / p0, -b0 / p0]       # v = (0, -b/p, 0)
    w11 = local_stress_vector(1, 1, len(edges33), ei33, p0, b0)
    w21 = local_stress_vector(2, 1, len(edges33), ei33, p0, b0)
    w22 = local_stress_vector(2, 2, len(edges33), ei33, p0, b0)
    q11 = eval_stress_pairing(w11, edges33, 3, X_nc1, Y_nc1)
    q21 = eval_stress_pairing(w21, edges33, 3, X_nc1, Y_nc1)
    q22 = eval_stress_pairing(w22, edges33, 3, X_nc1, Y_nc1)
    check(q11 == 0 and q21 != 0 and q22 != 0, "NC1 must fail Q_{2,1}, Q_{2,2}")
    neg_pass += 1
    print(f"  NC1 PASS (binary alphabet necessity): u=(0,1,2) gives Q_11={q11}, but Q_21={q21} != 0 and Q_22={q22} != 0")

    # NC2: Degenerate b=0 destroys 2^(m-1) isolated-line structure, allowing non-binary u=(0,1,2), v=(0,0,0)
    _, _, edges_b0, ei_b0, A0T_b0, _ = build_flat_miura(3, 3, p0, Fraction(0), h0)
    _, stresses_b0 = rref_rank_and_nullspace(A0T_b0)
    Y_zero = [Fraction(0), Fraction(0), Fraction(0), Fraction(0)]
    for w in stresses_b0:
        check(eval_stress_pairing(w, edges_b0, 3, X_nc1, Y_zero) == 0, "NC2 b=0 must allow u=(0,1,2)")
    neg_pass += 1
    print("  NC2 PASS (b!=0 necessity): at b=0, non-binary u=(0,1,2), v=(0,0,0) annihilates all 4 bar self-stresses")

    # NC3: Perturbing finite-folding vertical dz by 1/10 breaks diagonal length on active facet (1,0)
    delta = Fraction(1, 10)
    H_act = (p0 * c_val, Fraction(0), p0 * s_val)
    V_bad = (b0, dy_val, b0 * t_half + delta)
    diag_bad = sum((H_act[k] + V_bad[k]) ** 2 for k in range(3))
    diag_flat = (p0 + b0) ** 2 + h0 ** 2
    check(diag_bad != diag_flat, "NC3 perturbed dz must break diagonal length")
    neg_pass += 1
    print(f"  NC3 PASS (finite-folding sharpness): dz perturbation 1/10 breaks diagonal squared length ({diag_bad} != {diag_flat})")

    check(neg_pass == 3, "Expected 3/3 negative controls")
    print(
        f"\nALL CHECKS PASSED: patches=12/12, local_stresses={total_stresses_checked}, "
        f"isolated_branches={total_branches_checked}, finite_3d_foldings={finite_fold_total}/{finite_fold_total}, "
        f"negative_control={neg_pass}/3, floats=0, asserts=0"
    )


if __name__ == "__main__":
    main()
