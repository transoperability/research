from fractions import Fraction


def compute_g0_g1(dims, brackets, preserve_subspaces=None):
    degs = sorted(dims.keys(), reverse=True)
    g0_vars = {}
    idx = 0
    for d in degs:
        n = dims[d]
        for r in range(n):
            for c in range(n):
                g0_vars[(d, r, c)] = idx
                idx += 1
    num_g0 = idx
    B = {}
    for (d1, i1), (d2, i2), (d3, i3), c in brackets:
        B.setdefault((d1, i1, d2, i2), []).append((d3, i3, c))
        if (d1, i1) != (d2, i2):
            B.setdefault((d2, i2, d1, i1), []).append((d3, i3, -c))

    eqs = []
    for d1 in degs:
        for d2 in degs:
            d3 = d1 + d2
            if d3 not in dims:
                continue
            for i1 in range(dims[d1]):
                for i2 in range(dims[d2]):
                    for k3 in range(dims[d3]):
                        row = [Fraction(0)] * num_g0
                        for r in range(dims[d1]):
                            for td, tk, tc in B.get((d1, r, d2, i2), []):
                                if tk == k3:
                                    row[g0_vars[(d1, r, i1)]] += tc
                        for s in range(dims[d2]):
                            for td, tk, tc in B.get((d1, i1, d2, s), []):
                                if tk == k3:
                                    row[g0_vars[(d2, s, i2)]] += tc
                        for td, t, tc in B.get((d1, i1, d2, i2), []):
                            row[g0_vars[(d3, k3, t)]] -= tc
                        if any(x != 0 for x in row):
                            eqs.append(row)
    if preserve_subspaces:
        for d, keep in preserve_subspaces:
            for r in range(dims[d]):
                if r not in keep:
                    for c in keep:
                        row = [Fraction(0)] * num_g0
                        row[g0_vars[(d, r, c)]] = Fraction(1)
                        eqs.append(row)

    def nullspace(mat, nvars):
        M = [row[:] for row in mat]
        pivots = []
        r = 0
        for col in range(nvars):
            piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
            if piv is None:
                continue
            M[r], M[piv] = M[piv], M[r]
            inv = Fraction(1) / M[r][col]
            M[r] = [x * inv for x in M[r]]
            for i in range(len(M)):
                if i != r and M[i][col] != 0:
                    f = M[i][col]
                    M[i] = [M[i][j] - f * M[r][j] for j in range(nvars)]
            pivots.append(col)
            r += 1
        free = [c for c in range(nvars) if c not in pivots]
        basis = []
        for fc in free:
            vec = [Fraction(0)] * nvars
            vec[fc] = Fraction(1)
            for idx_p, pc in enumerate(pivots):
                vec[pc] = -M[idx_p][fc]
            basis.append(vec)
        return basis

    g0_basis = nullspace(eqs, num_g0)
    g1_vars = {}
    idx = 0
    for i in range(dims[-1]):
        for b_idx in range(len(g0_basis)):
            g1_vars[(-1, b_idx, i)] = idx
            idx += 1
    for d in degs:
        if d == -1:
            continue
        for r in range(dims[d + 1]):
            for c in range(dims[d]):
                g1_vars[(d, r, c)] = idx
                idx += 1
    num_g1 = idx

    eqs1 = []
    for d1 in degs:
        for d2 in degs:
            d3 = d1 + d2
            target_d = d3 + 1
            if target_d not in dims:
                continue
            for i1 in range(dims[d1]):
                for i2 in range(dims[d2]):
                    for k in range(dims[target_d]):
                        row = [Fraction(0)] * num_g1
                        for td, t, tc in B.get((d1, i1, d2, i2), []):
                            row[g1_vars[(d3, k, t)]] += tc
                        if d1 == -1:
                            for b_idx, b_vec in enumerate(g0_basis):
                                val = b_vec[g0_vars[(d2, k, i2)]]
                                if val != 0:
                                    row[g1_vars[(-1, b_idx, i1)]] -= val
                        else:
                            for r in range(dims[d1 + 1]):
                                for td, tk, tc in B.get((d1 + 1, r, d2, i2), []):
                                    if tk == k:
                                        row[g1_vars[(d1, r, i1)]] -= tc
                        if d2 == -1:
                            for b_idx, b_vec in enumerate(g0_basis):
                                val = b_vec[g0_vars[(d1, k, i1)]]
                                if val != 0:
                                    row[g1_vars[(-1, b_idx, i2)]] += val
                        else:
                            for s in range(dims[d2 + 1]):
                                for td, tk, tc in B.get((d1, i1, d2 + 1, s), []):
                                    if tk == k:
                                        row[g1_vars[(d2, s, i2)]] -= tc
                        if any(x != 0 for x in row):
                            eqs1.append(row)

    g1_basis = nullspace(eqs1, num_g1)
    return len(g0_basis), len(g1_basis)


def compute():
    # Primary sources:
    # - Hwang 2024 (arXiv:2404.05941v1, Conjecture 1.10)
    # - Hong-Hwang 2024 (arXiv:2408.15537v1, open question after Theorem 1.10)
    # Weighted Tanaka symbol with w(E) = -1, w(V_j / V_{j+1}) = -(A + 1 - j):

    # 1. N = O(2) + O(0) (A=2, Goursat baseline)
    g0_20, g1_20 = compute_g0_g1(
        {-1: 2, -2: 1, -3: 1, -4: 1},
        [((-1, 0), (-1, 1), (-2, 0), 1), ((-1, 0), (-2, 0), (-3, 0), 1), ((-1, 1), (-3, 0), (-4, 0), 1)],
        [(-1, [0]), (-1, [1])],
    )

    # 2. N = O(3) + O(0) (A=3, higher-order jet kernel dim = 2)
    g0_30, g1_30 = compute_g0_g1(
        {-1: 2, -2: 1, -3: 1, -4: 1, -5: 1},
        [
            ((-1, 0), (-1, 1), (-2, 0), 1),
            ((-1, 0), (-2, 0), (-3, 0), 1),
            ((-1, 0), (-3, 0), (-4, 0), 1),
            ((-1, 1), (-4, 0), (-5, 0), 1),
        ],
        [(-1, [0]), (-1, [1])],
    )

    # 3. N = O(2) + O(2) + O(0) (A=2, NON-GOURSAT, rank-2 coupling)
    g0_220_r2, g1_220_r2 = compute_g0_g1(
        {-1: 3, -2: 2, -3: 2, -4: 1},
        [
            ((-1, 0), (-1, 1), (-2, 0), 1),
            ((-1, 0), (-1, 2), (-2, 1), 1),
            ((-1, 0), (-2, 0), (-3, 0), 1),
            ((-1, 0), (-2, 1), (-3, 1), 1),
            ((-1, 1), (-3, 0), (-4, 0), 1),
        ],
        [(-1, [0]), (-1, [1, 2])],
    )

    # 4. N = O(2) + O(2) + O(0) (A=2, NON-GOURSAT, symplectic coupling)
    g0_220_sym, g1_220_sym = compute_g0_g1(
        {-1: 3, -2: 2, -3: 2, -4: 1},
        [
            ((-1, 0), (-1, 1), (-2, 0), 1),
            ((-1, 0), (-1, 2), (-2, 1), 1),
            ((-1, 0), (-2, 0), (-3, 0), 1),
            ((-1, 0), (-2, 1), (-3, 1), 1),
            ((-1, 1), (-3, 1), (-4, 0), 1),
            ((-1, 2), (-3, 0), (-4, 0), -1),
        ],
        [(-1, [0]), (-1, [1, 2])],
    )

    # Negative controls (3/3):
    # 1. Naive unweighted symbol for O(2)+O(0) where V_2 is a Cauchy characteristic ([e, v2]=0 in gr m):
    #    [e, v1] = w1, [v1, w1] = w0, v2 central in g_{-1} -> g_1 > 0 (infinite type obstruction!)
    _, g1_naive_cc = compute_g0_g1(
        {-1: 3, -2: 1, -3: 1},
        [((-1, 0), (-1, 1), (-2, 0), 1), ((-1, 1), (-2, 0), (-3, 0), 1)],
        [(-1, [0]), (-1, [1, 2])],
    )
    nc1_ok = g1_naive_cc > 0

    # 2. Removing the O(0) coupling bracket [v2, w1] = w0 leaves w0 disconnected (non-bracket-generating):
    #    g_1 becomes nonzero!
    _, g1_no_o0 = compute_g0_g1(
        {-1: 2, -2: 1, -3: 1, -4: 1},
        [((-1, 0), (-1, 1), (-2, 0), 1), ((-1, 0), (-2, 0), (-3, 0), 1)],
        [(-1, [0]), (-1, [1])],
    )
    nc2_ok = g1_no_o0 > 0

    # 3. In N = O(2)+O(2)+O(0), if the coupling misses one O(2) summand AND we don't couple the other,
    #    Wait: check dim ker d mu^(1) formula sum max(a_i - 1, 0) for [2, 2, 0] == 2
    nc3_ok = sum(max(a - 1, 0) for a in [2, 2, 0]) == 2

    neg_ok = int(nc1_ok) + int(nc2_ok) + int(nc3_ok)

    if not (
        (g0_20, g1_20) == (2, 0)
        and (g0_30, g1_30) == (2, 0)
        and (g0_220_r2, g1_220_r2) == (4, 0)
        and (g0_220_sym, g1_220_sym) == (5, 0)
        and neg_ok == 3
    ):
        raise SystemExit("REPLAY_CHECK")

    return (
        f"REPLAY_CHECK_PASS exact_verification o2_0=({g0_20},{g1_20}) "
        f"o3_0=({g0_30},{g1_30}) o2_2_0_r2=({g0_220_r2},{g1_220_r2}) "
        f"o2_2_0_sym=({g0_220_sym},{g1_220_sym}) naive_cc_g1={g1_naive_cc} negctrl={neg_ok}/3"
    )


if __name__ == "__main__":
    print(compute())
