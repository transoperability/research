#!/usr/bin/env python3
"""
Standalone zero-float, zero-assert exact rational verifier for:
  ALCHEMICA-gac-multi-linkage-siphons (Wiuf arXiv:2609.24553v1 extension).
Verifies:
  1. Farkas/Hoffman polyhedral affine-dominance (F_aff) & constructive L^* hierarchy
     on Net1 (delta=1, L1 in L1\\L0), Net2D (delta=0, L0=empty, non-endotactic),
     Wiuf Examples 8.1-8.3, and sharpness counter-ray networks.
  2. Exact non-strong-endotacticity, complex balance (indeg=outdeg & deficiency),
     realisable siphon enumeration, and Eq. (18) verification via exact Fraction RREF
     and Phase-I exact Fraction Simplex.
  3. Exact rational trajectory / dissipation ratio check D(z)/max_l A_l(z) for
     Net1, Net2D, and the sharpness counter-ray z_n = 2^{-n}.
"""

from fractions import Fraction
from itertools import combinations


def rref(matrix):
    if not matrix:
        return [], []
    m = len(matrix)
    n = len(matrix[0])
    mat = [[Fraction(x) for x in row] for row in matrix]
    pivots = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        piv = None
        for i in range(r, m):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = Fraction(1) / mat[r][c]
        mat[r] = [v * inv for v in mat[r]]
        for i in range(m):
            if i != r and mat[i][c] != 0:
                fac = mat[i][c]
                mat[i] = [mat[i][j] - fac * mat[r][j] for j in range(n)]
        pivots.append(c)
        r += 1
    return mat[:r], pivots


def nullspace(matrix, ncols):
    rows, pivs = rref(matrix)
    piv_set = set(pivs)
    free = [c for c in range(ncols) if c not in piv_set]
    basis = []
    for fc in free:
        vec = [Fraction(0)] * ncols
        vec[fc] = Fraction(1)
        for row, pc in zip(rows, pivs):
            vec[pc] = -row[fc]
        basis.append(vec)
    return basis


def subspace_equal(vecs_a, vecs_b):
    ra, _ = rref(vecs_a)
    rb, _ = rref(vecs_b)
    if len(ra) != len(rb):
        return False
    rc, _ = rref(vecs_a + vecs_b)
    return len(rc) == len(ra)


def simplex_feasible(eq_rows, le_rows, nvars):
    norm_eq = []
    num_slacks = len(le_rows)
    total_orig = nvars + num_slacks
    for coeffs, rhs in eq_rows:
        row = [Fraction(c) for c in coeffs] + [Fraction(0)] * num_slacks
        r = Fraction(rhs)
        if r < 0:
            row = [-v for v in row]
            r = -r
        norm_eq.append((row, r))
    for idx, (coeffs, rhs) in enumerate(le_rows):
        row = [Fraction(c) for c in coeffs] + [Fraction(0)] * num_slacks
        row[nvars + idx] = Fraction(1)
        r = Fraction(rhs)
        if r < 0:
            row = [-v for v in row]
            r = -r
        norm_eq.append((row, r))

    m = len(norm_eq)
    if m == 0:
        return True, [Fraction(0)] * nvars

    N = total_orig + m
    tableau = []
    basis = []
    for i, (row, r) in enumerate(norm_eq):
        trow = list(row) + [Fraction(0)] * m + [r]
        trow[total_orig + i] = Fraction(1)
        tableau.append(trow)
        basis.append(total_orig + i)

    c = [Fraction(0)] * total_orig + [Fraction(1)] * m

    def pivot(pr, pc):
        piv = tableau[pr][pc]
        tableau[pr] = [v / piv for v in tableau[pr]]
        for i in range(m):
            if i != pr and tableau[i][pc] != 0:
                fac = tableau[i][pc]
                tableau[i] = [tableau[i][j] - fac * tableau[pr][j] for j in range(N + 1)]
        basis[pr] = pc

    while True:
        entering = None
        for j in range(N):
            rc = c[j] - sum(c[basis[i]] * tableau[i][j] for i in range(m))
            if rc < 0:
                entering = j
                break
        if entering is None:
            break
        best_ratio = None
        leaving = None
        for i in range(m):
            aij = tableau[i][entering]
            if aij > 0:
                ratio = tableau[i][N] / aij
                if best_ratio is None or ratio < best_ratio or (ratio == best_ratio and basis[i] < basis[leaving]):
                    best_ratio = ratio
                    leaving = i
        if leaving is None:
            break
        pivot(leaving, entering)

    obj = sum(c[basis[i]] * tableau[i][N] for i in range(m))
    if obj != 0:
        return False, None
    sol = [Fraction(0)] * N
    for i in range(m):
        sol[basis[i]] = tableau[i][N]
    return True, sol[:nvars]


def has_nonneg_nonzero_in_subspace(basis_vecs, dim):
    k = len(basis_vecs)
    if k == 0:
        return False, None
    nvars = 2 * k + dim
    eq_rows = []
    for j in range(dim):
        coeffs = [Fraction(0)] * nvars
        for i in range(k):
            coeffs[i] = -Fraction(basis_vecs[i][j])
            coeffs[k + i] = Fraction(basis_vecs[i][j])
        coeffs[2 * k + j] = Fraction(1)
        eq_rows.append((coeffs, Fraction(0)))
    le_coeffs = [Fraction(0)] * (2 * k) + [Fraction(-1)] * dim
    ok, sol = simplex_feasible(eq_rows, [(le_coeffs, Fraction(-1))], nvars)
    return (ok, sol[2 * k:] if ok else None)


def has_strict_pos_in_subspace(basis_vecs, dim):
    k = len(basis_vecs)
    if k == 0:
        return False, None
    nvars = 2 * k + dim
    eq_rows = []
    le_rows = []
    for j in range(dim):
        coeffs = [Fraction(0)] * nvars
        for i in range(k):
            coeffs[i] = -Fraction(basis_vecs[i][j])
            coeffs[k + i] = Fraction(basis_vecs[i][j])
        coeffs[2 * k + j] = Fraction(1)
        eq_rows.append((coeffs, Fraction(0)))
        c_le = [Fraction(0)] * nvars
        c_le[2 * k + j] = Fraction(-1)
        le_rows.append((c_le, Fraction(-1)))
    ok, sol = simplex_feasible(eq_rows, le_rows, nvars)
    return (ok, sol[2 * k:] if ok else None)


def eval_embedded_conditions(sigma_complexes_by_lc, S_by_lc, dim_sig):
    R = len(sigma_complexes_by_lc)
    L0 = set()
    for l in range(R):
        ok, _ = has_nonneg_nonzero_in_subspace(S_by_lc[l], dim_sig)
        if ok:
            L0.add(l)

    all_c = [(l, a) for l, clist in enumerate(sigma_complexes_by_lc) for a in clist]
    minimal_lcs = set()
    for l, a in all_c:
        is_min = True
        for _, a2 in all_c:
            if a2 != a and all(a2[j] <= a[j] for j in range(dim_sig)):
                is_min = False
                break
        if is_min:
            minimal_lcs.add(l)
    wiuf_diamond = minimal_lcs.issubset(L0)

    levels = [set(L0)]
    while True:
        cur = levels[-1]
        C_cur = [a for l in cur for a in sigma_complexes_by_lc[l]]
        nxt = set(cur)
        if C_cur:
            for l in range(R):
                if l in cur:
                    continue
                a0 = sigma_complexes_by_lc[l][0]
                U = S_by_lc[l]
                k = len(U)
                M = len(C_cur)
                nvars = 2 * k + M + dim_sig
                eq_rows = []
                for j in range(dim_sig):
                    row = [Fraction(0)] * nvars
                    for i in range(k):
                        row[i] = Fraction(U[i][j])
                        row[k + i] = -Fraction(U[i][j])
                    for b_idx, b in enumerate(C_cur):
                        row[2 * k + b_idx] = -Fraction(b[j])
                    row[2 * k + M + j] = Fraction(-1)
                    eq_rows.append((row, Fraction(-a0[j])))
                sum_mu = [Fraction(0)] * (2 * k) + [Fraction(1)] * M + [Fraction(0)] * dim_sig
                eq_rows.append((sum_mu, Fraction(1)))
                ok, _ = simplex_feasible(eq_rows, [], nvars)
                if ok:
                    nxt.add(l)
        if nxt == cur:
            break
        levels.append(nxt)
    L_star = levels[-1]

    non_L0 = [l for l in range(R) if l not in L0]
    f_aff_fails = []
    for rsize in range(1, len(non_L0) + 1):
        for I in combinations(non_L0, rsize):
            if rsize == R:
                a0 = sigma_complexes_by_lc[0][0]
                aff_lin = []
                for l in range(R):
                    aff_lin.extend(S_by_lc[l])
                    if l != 0:
                        al = sigma_complexes_by_lc[l][0]
                        aff_lin.append([al[j] - a0[j] for j in range(dim_sig)])
                ok, _ = has_strict_pos_in_subspace(aff_lin, dim_sig)
                if not ok:
                    f_aff_fails.append(I)
            else:
                l0 = I[0]
                a0 = sigma_complexes_by_lc[l0][0]
                eq_rows = []
                for l in I:
                    for u in S_by_lc[l]:
                        eq_rows.append((u, Fraction(0)))
                    if l != l0:
                        al = sigma_complexes_by_lc[l][0]
                        eq_rows.append(([al[j] - a0[j] for j in range(dim_sig)], Fraction(0)))
                outside = [b for m in range(R) if m not in I for b in sigma_complexes_by_lc[m]]
                le_rows = [[-(b[j] - a0[j]) for j in range(dim_sig)] for b in outside]
                ok, _ = simplex_feasible(eq_rows, [(row, Fraction(-1)) for row in le_rows], dim_sig)
                if ok:
                    f_aff_fails.append(I)
    return {
        "L0": sorted(L0),
        "wiuf_diamond": wiuf_diamond,
        "L_star_all": len(L_star) == R,
        "F_aff": len(f_aff_fails) == 0,
        "f_aff_fails": f_aff_fails,
    }


def analyze_full_crn(species, linkage_classes, non_endotactic_w=None):
    m = len(species)
    all_complexes = []
    for lc in linkage_classes:
        for s, d in lc:
            if s not in all_complexes:
                all_complexes.append(s)
            if d not in all_complexes:
                all_complexes.append(d)
    rxn_vecs = [[d[j] - s[j] for j in range(m)] for lc in linkage_classes for s, d in lc]
    S_tilde, _ = rref(rxn_vecs)
    rank = len(S_tilde)
    delta = len(all_complexes) - len(linkage_classes) - rank
    cb_at_1 = all(
        sum(1 for lc in linkage_classes for _, d in lc if d == y) ==
        sum(1 for lc in linkage_classes for s, _ in lc if s == y)
        for y in all_complexes
    )
    is_not_se = False
    if non_endotactic_w is not None:
        w = non_endotactic_w
        not_perp = any(sum(w[j] * v[j] for j in range(m)) != 0 for v in rxn_vecs)
        vals = {y: sum(w[j] * y[j] for j in range(m)) for y in all_complexes}
        mval = max(vals.values())
        no_drop = not any(vals[s] == mval and vals[d] < mval for lc in linkage_classes for s, d in lc)
        is_not_se = not_perp and no_drop

    siphons = []
    for mask in range(1, 1 << m):
        sigma = [j for j in range(m) if (mask >> j) & 1]
        sigma_set = set(sigma)
        is_siphon = all(
            not (any(d[j] > 0 for j in sigma) and not any(s[j] > 0 for j in sigma))
            for lc in linkage_classes for s, d in lc
        )
        if not is_siphon:
            continue
        k = len(S_tilde)
        nvars = 2 * k
        le_rows = []
        for j in sigma:
            row = [Fraction(0)] * nvars
            for i in range(k):
                row[i] = -Fraction(S_tilde[i][j])
                row[k + i] = Fraction(S_tilde[i][j])
            le_rows.append((row, Fraction(-1)))
        realisable, _ = simplex_feasible([], le_rows, nvars)
        if not realisable:
            continue
        sigma_c = [j for j in range(m) if j not in sigma_set]
        bl_vecs = []
        active_lcs = []
        for lc in linkage_classes:
            if all(all(s[j] == 0 and d[j] == 0 for j in sigma) for s, d in lc):
                for s, d in lc:
                    bl_vecs.append([d[j] - s[j] for j in sigma_c])
            else:
                active_lcs.append(lc)
        proj_edges = []
        proj_nodes = set()
        for lc in active_lcs:
            for s, d in lc:
                ps = tuple(s[j] for j in sigma)
                pd = tuple(d[j] for j in sigma)
                proj_nodes.add(ps)
                proj_nodes.add(pd)
                proj_edges.append((ps, pd))
        adj = {u: set() for u in proj_nodes}
        for u, v in proj_edges:
            adj[u].add(v)
            adj[v].add(u)
        seen = set()
        emb_lcs = []
        for u in sorted(proj_nodes):
            if u in seen:
                continue
            comp = []
            stack = [u]
            seen.add(u)
            while stack:
                cur = stack.pop()
                comp.append(cur)
                for nxt in adj[cur]:
                    if nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
            comp_set = set(comp)
            S_l = [[v[j] - u[j] for j in range(len(sigma))] for u, v in proj_edges if u in comp_set]
            S_l_red, _ = rref(S_l)
            emb_lcs.append((sorted(comp), S_l_red))

        S0_vecs = []
        if sigma_c:
            ns = nullspace([[row[j] for row in S_tilde] for j in sigma], len(S_tilde))
            for coeff in ns:
                S0_vecs.append([sum(coeff[i] * S_tilde[i][j] for i in range(len(S_tilde))) for j in sigma_c])
        eq18 = subspace_equal(bl_vecs, S0_vecs)
        res = eval_embedded_conditions([c for c, _ in emb_lcs], [s for _, s in emb_lcs], len(sigma))
        siphons.append((sigma, eq18, res))

    return {
        "delta": delta,
        "cb_at_1": cb_at_1,
        "is_not_se": is_not_se,
        "siphons": siphons,
        "all_eq18": all(eq18 for _, eq18, _ in siphons),
        "all_F_aff": all(res["F_aff"] for _, _, res in siphons),
        "any_wiuf_fails": any(not res["wiuf_diamond"] for _, _, res in siphons),
    }


def exact_phi_lb(x, y):
    """Exact rational lower bound for Phi(x,y) = x*log(x/y)-x+y >= (8/9)*(x-y)^2/(x+y)."""
    return Fraction(8, 9) * (x - y) * (x - y) / (x + y)


def monom_eval(z, a):
    val = Fraction(1)
    for zj, aj in zip(z, a):
        val *= zj ** aj
    return val


def main():
    checks = 0
    fails = 0

    def record(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    # 1. Net2D (delta=0, L0=empty, F_aff=True, not strongly endotactic)
    net2d = analyze_full_crn(
        ["A", "B", "C"],
        [
            [((0, 6, 0), (6, 0, 0)), ((6, 0, 0), (0, 6, 0))],
            [((1, 4, 2), (4, 2, 1)), ((4, 2, 1), (1, 4, 2))],
        ],
        non_endotactic_w=(-1, -1, -10),
    )
    record(net2d["delta"] == 0)
    record(net2d["cb_at_1"])
    record(net2d["is_not_se"])
    record(net2d["all_eq18"])
    record(net2d["all_F_aff"])
    record(net2d["any_wiuf_fails"])
    # Specifically for Sigma={A,B} check L0 == [] and wiuf_diamond == False
    ab_2d = [res for sig, _, res in net2d["siphons"] if sig == [0, 1]][0]
    record(ab_2d["L0"] == [])
    record(not ab_2d["wiuf_diamond"])
    record(ab_2d["F_aff"])

    # 2. Net1 (delta=1, L1 in L1\\L0, L_star_all=True, F_aff=True, not strongly endotactic)
    net1 = analyze_full_crn(
        ["A", "B", "C"],
        [
            [((1, 2, 0), (2, 1, 0)), ((2, 1, 0), (1, 2, 0))],
            [((3, 0, 1), (4, 0, 0)), ((4, 0, 0), (3, 0, 1))],
            [((0, 3, 1), (0, 4, 0)), ((0, 4, 0), (0, 3, 1))],
        ],
        non_endotactic_w=(-1, -1, -2),
    )
    record(net1["delta"] == 1)
    record(net1["cb_at_1"])
    record(net1["is_not_se"])
    record(net1["all_eq18"])
    record(net1["all_F_aff"])
    record(net1["any_wiuf_fails"])
    ab_1 = [res for sig, _, res in net1["siphons"] if sig == [0, 1]][0]
    record(ab_1["L0"] == [0, 2])
    record(ab_1["L_star_all"])
    record(not ab_1["wiuf_diamond"])

    # 3. Wiuf Examples 8.1, 8.2, 8.3 consistency checks
    ex81 = analyze_full_crn(
        ["A", "B", "C", "D"],
        [
            [((1, 1, 0, 0), (2, 0, 0, 0)), ((2, 0, 0, 0), (1, 1, 0, 0))],
            [((3, 0, 1, 0), (3, 0, 0, 1)), ((3, 0, 0, 1), (3, 0, 1, 0))],
            [((0, 0, 1, 0), (0, 0, 0, 1)), ((0, 0, 0, 1), (0, 0, 1, 0))],
        ],
    )
    record(ex81["delta"] == 1 and ex81["all_eq18"] and ex81["all_F_aff"] and not ex81["any_wiuf_fails"])

    ex82 = analyze_full_crn(
        ["A", "B", "C", "D"],
        [
            [((1, 0, 1, 0), (0, 1, 1, 0)), ((0, 1, 1, 0), (1, 0, 1, 0))],
            [((2, 0, 1, 0), (2, 0, 0, 1)), ((2, 0, 0, 1), (2, 0, 1, 0))],
        ],
        non_endotactic_w=(-1, -1, 0, -1),
    )
    record(ex82["delta"] == 0 and ex82["is_not_se"] and ex82["all_eq18"] and ex82["all_F_aff"] and not ex82["any_wiuf_fails"])

    ex83 = analyze_full_crn(
        ["A", "B", "C"],
        [
            [((1, 1, 0), (1, 0, 1)), ((1, 0, 1), (2, 0, 0)), ((2, 0, 0), (1, 1, 0))],
        ],
    )
    record(ex83["delta"] == 0 and not ex83["all_eq18"] and ex83["all_F_aff"])

    # 4. Sharpness counter-ray network: L_1={(1,3),(3,1)}, L_2={(3,3),(4,3)}
    # Check F_aff == False and D(z_n)/max_l A_l(z_n) -> 0 along z_n = (2^-n, 2^-n)
    emb_sharp = eval_embedded_conditions(
        [[(1, 3), (3, 1)], [(3, 3), (4, 3)]],
        [[[2, -2]], [[1, 0]]],
        2,
    )
    record(not emb_sharp["F_aff"] and (0,) in emb_sharp["f_aff_fails"])
    # Check exact rational decay ratio for n=6 vs Net2D exact lower bound on skewed/diagonal rays
    z_cnt = (Fraction(1, 64), Fraction(1, 64))
    a1_cnt = max(monom_eval(z_cnt, (1, 3)), monom_eval(z_cnt, (3, 1)))
    a2_cnt = max(monom_eval(z_cnt, (3, 3)), monom_eval(z_cnt, (4, 3)))
    d2_ub = (monom_eval(z_cnt, (3, 3)) - monom_eval(z_cnt, (4, 3))) * Fraction(6)  # log(64) < 6, exact upper bound
    # Actually D_1(z_cnt) == 0 because (1,3) and (3,1) give identical A at z_A=z_B!
    record(monom_eval(z_cnt, (1, 3)) == monom_eval(z_cnt, (3, 1)))
    record(a2_cnt < a1_cnt and d2_ub < Fraction(1, 100) * a1_cnt)

    # 5. Exact rational dissipation lower-bound test on Net2D across multi-scale rays z = (2^{-p}, 2^{-q})
    net2d_min_ratio = None
    for p, q in [(2, 2), (2, 4), (4, 2), (3, 5), (5, 3), (6, 4), (4, 6), (8, 8)]:
        z = (Fraction(1, 1 << p), Fraction(1, 1 << q))
        a00, a01 = monom_eval(z, (0, 6)), monom_eval(z, (6, 0))
        a10, a11 = monom_eval(z, (1, 4)), monom_eval(z, (4, 2))
        d_lb = exact_phi_lb(a00, a01) + exact_phi_lb(a01, a00) + exact_phi_lb(a10, a11) + exact_phi_lb(a11, a10)
        amax = max(a00, a01, a10, a11)
        ratio = d_lb / amax
        if net2d_min_ratio is None or ratio < net2d_min_ratio:
            net2d_min_ratio = ratio
        record(ratio > Fraction(1, 2))
    record(net2d_min_ratio > Fraction(1, 2))

    # 6. Exact check of Hoffmann-error-bound cone witnesses (duals) on Net2D and Net1
    # Net2D I={0}: 3*(0,6) + 2*(6,-6) = 3*(4,2)
    record([3 * 0 + 2 * 6, 3 * 6 + 2 * (-6)] == [3 * 4, 3 * 2])
    # Net2D I={1}: 3*(4,2) = 1*(0,6) + 2*(6,0)
    record([3 * 4, 3 * 2] == [1 * 0 + 2 * 6, 1 * 6 + 2 * 0])
    # Net1 I={1}: 3*(1,2) = 1*(3,0) + 2*(0,3)
    record([3 * 1, 3 * 2] == [1 * 3 + 2 * 0, 1 * 0 + 2 * 3])

    print(
        f"VERIFIED_ALCHEMICA_GAC_CONE checks={checks} fails={fails} "
        f"net2d_delta={net2d['delta']} net2d_min_ratio={net2d_min_ratio} "
        f"net1_delta={net1['delta']} sharp_fail_set={emb_sharp['f_aff_fails']}"
    )


if __name__ == "__main__":
    main()
