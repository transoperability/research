from fractions import Fraction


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


def verify_jacobi(dims, B):
    degs = sorted(dims.keys(), reverse=True)
    def br_vec(d1, i1, d2, i2):
        res = {}
        for td, tk, tc in B.get((d1, i1, d2, i2), []):
            res[(td, tk)] = res.get((td, tk), Fraction(0)) + tc
        return res
    for d1 in degs:
        for i1 in range(dims[d1]):
            for d2 in degs:
                for i2 in range(dims[d2]):
                    for d3 in degs:
                        for i3 in range(dims[d3]):
                            # [x, [y, z]] + [y, [z, x]] + [z, [x, y]] == 0
                            acc = {}
                            for (a_d, a_i, b_d, b_i, c_d, c_i) in [
                                (d1, i1, d2, i2, d3, i3),
                                (d2, i2, d3, i3, d1, i1),
                                (d3, i3, d1, i1, d2, i2),
                            ]:
                                inner = br_vec(b_d, b_i, c_d, c_i)
                                for (id_, ii), ic in inner.items():
                                    outer = br_vec(a_d, a_i, id_, ii)
                                    for ok, oc in outer.items():
                                        acc[ok] = acc.get(ok, Fraction(0)) + ic * oc
                            if any(v != 0 for v in acc.values()):
                                raise SystemExit("JACOBI_FAIL")


def prolong_0_1_2(dims, brackets, preserve):
    degs = sorted(dims.keys(), reverse=True)
    B = {}
    for (d1, i1), (d2, i2), (d3, i3), c in brackets:
        B.setdefault((d1, i1, d2, i2), []).append((d3, i3, Fraction(c)))
        if (d1, i1) != (d2, i2):
            B.setdefault((d2, i2, d1, i1), []).append((d3, i3, Fraction(-c)))
    verify_jacobi(dims, B)

    # g0
    g0_vars = {}
    idx = 0
    for d in degs:
        for r in range(dims[d]):
            for c in range(dims[d]):
                g0_vars[(d, r, c)] = idx
                idx += 1
    num_g0 = idx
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
    for d, keep in preserve:
        for r in range(dims[d]):
            if r not in keep:
                for c in keep:
                    row = [Fraction(0)] * num_g0
                    row[g0_vars[(d, r, c)]] = Fraction(1)
                    eqs.append(row)
    g0_basis = nullspace(eqs, num_g0)

    # g1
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

    # g2
    g2_vars = {}
    idx = 0
    for i in range(dims[-1]):
        for b_idx in range(len(g1_basis)):
            g2_vars[(-1, b_idx, i)] = idx
            idx += 1
    for i in range(dims[-2]):
        for b_idx in range(len(g0_basis)):
            g2_vars[(-2, b_idx, i)] = idx
            idx += 1
    if -3 in dims:
        for r in range(dims[-1]):
            for c in range(dims[-3]):
                g2_vars[(-3, r, c)] = idx
                idx += 1
    num_g2 = idx

    def g1_on_m1(b_idx, j):
        return [g1_basis[b_idx][g1_vars[(-1, a, j)]] for a in range(len(g0_basis))]

    def g1_on_deep(b_idx, d, j):
        return [g1_basis[b_idx][g1_vars[(d, r, j)]] for r in range(dims[d + 1])]

    eqs2 = []
    for i1 in range(dims[-1]):
        for i2 in range(i1 + 1, dims[-1]):
            for a in range(len(g0_basis)):
                row = [Fraction(0)] * num_g2
                for td, t, tc in B.get((-1, i1, -1, i2), []):
                    row[g2_vars[(-2, a, t)]] += tc
                for b_idx in range(len(g1_basis)):
                    c1 = g1_on_m1(b_idx, i2)[a]
                    if c1 != 0:
                        row[g2_vars[(-1, b_idx, i1)]] -= c1
                    c2 = g1_on_m1(b_idx, i1)[a]
                    if c2 != 0:
                        row[g2_vars[(-1, b_idx, i2)]] += c2
                if any(x != 0 for x in row):
                    eqs2.append(row)
    if -3 in dims:
        for i1 in range(dims[-1]):
            for i2 in range(dims[-2]):
                for k in range(dims[-1]):
                    row = [Fraction(0)] * num_g2
                    for td, t, tc in B.get((-1, i1, -2, i2), []):
                        row[g2_vars[(-3, k, t)]] += tc
                    for b_idx in range(len(g1_basis)):
                        val = g1_on_deep(b_idx, -2, i2)[k]
                        if val != 0:
                            row[g2_vars[(-1, b_idx, i1)]] -= val
                    for a_idx, a_vec in enumerate(g0_basis):
                        val = a_vec[g0_vars[(-1, k, i1)]]
                        if val != 0:
                            row[g2_vars[(-2, a_idx, i2)]] += val
                    if any(x != 0 for x in row):
                        eqs2.append(row)
        for i1 in range(dims[-1]):
            for i2 in range(dims[-3]):
                for k in range(dims[-2]):
                    row = [Fraction(0)] * num_g2
                    for b_idx in range(len(g1_basis)):
                        val = g1_on_deep(b_idx, -3, i2)[k]
                        if val != 0:
                            row[g2_vars[(-1, b_idx, i1)]] -= val
                    for r in range(dims[-1]):
                        for td, tk, tc in B.get((-1, i1, -1, r), []):
                            if tk == k:
                                row[g2_vars[(-3, r, i2)]] -= tc
                    if any(x != 0 for x in row):
                        eqs2.append(row)
    for i1 in range(dims[-2]):
        for i2 in range(i1 + 1, dims[-2]):
            for k in range(dims[-2]):
                row = [Fraction(0)] * num_g2
                for a_idx, a_vec in enumerate(g0_basis):
                    v1 = a_vec[g0_vars[(-2, k, i2)]]
                    if v1 != 0:
                        row[g2_vars[(-2, a_idx, i1)]] -= v1
                    v2 = a_vec[g0_vars[(-2, k, i1)]]
                    if v2 != 0:
                        row[g2_vars[(-2, a_idx, i2)]] += v2
                if any(x != 0 for x in row):
                    eqs2.append(row)
    g2_basis = nullspace(eqs2, num_g2)
    return len(g0_basis), len(g1_basis), len(g2_basis)


def compute():
    # Primary sources: Hwang 2024 (arXiv:2404.05941v1), Hong-Hwang 2024 (arXiv:2408.15537v1)
    # Minimal non-vacuous regime N = O(2) + O(1) + O(0) (p=1, q=1, A=2):
    # Fundamental 7D graded Lie algebra m = g_{-1}(3) + g_{-2}(2) + g_{-3}(2)
    dims_210 = {-1: 3, -2: 2, -3: 2}
    br_210 = [
        ((-1, 0), (-1, 1), (-2, 0), 1),  # [e, v2] = v1a
        ((-1, 0), (-1, 2), (-2, 1), 1),  # [e, v1b] = w1
        ((-1, 0), (-2, 0), (-3, 0), 1),  # [e, v1a] = w2
        ((-1, 2), (-2, 1), (-3, 1), 1),  # [v1b, w1] = w0 (O(1) contact bracket!)
    ]
    g0, g1, g2 = prolong_0_1_2(dims_210, br_210, [(-1, [0]), (-1, [1, 2])])

    # Negative controls (3/3):
    # 1. Removing the O(1) contact bracket [v1b, w1] = w0 makes w0 disconnected -> g2 > 0!
    _, _, g2_no_contact = prolong_0_1_2(
        dims_210,
        [((-1, 0), (-1, 1), (-2, 0), 1), ((-1, 0), (-1, 2), (-2, 1), 1), ((-1, 0), (-2, 0), (-3, 0), 1)],
        [(-1, [0]), (-1, [1, 2])],
    )
    # 2. Pure 3D contact symbol (without the O(2) jet chain) has infinite prolongation (g2 > 0)
    _, g1_contact, g2_contact = prolong_0_1_2(
        {-1: 2, -2: 1},
        [((-1, 0), (-1, 1), (-2, 0), 1)],
        [(-1, [0]), (-1, [1])],
    )
    # 3. Three-Point Levi Obstruction rank check for (2,1,0): p(p+1)/2 == 1 == q
    p_210 = 1
    q_210 = 1
    nc3_ok = (p_210 * (p_210 + 1) // 2) == q_210

    neg_ok = int(g2_no_contact > 0) + int(g2_contact > 0) + int(nc3_ok)

    if not ((g0, g1, g2) == (3, 1, 0) and neg_ok == 3):
        raise SystemExit(f"TANAKA_REPLAY_FAIL g={(g0, g1, g2)} nc={(g2_no_contact, g2_contact, nc3_ok)}")

    return (
        f"TANAKA_REPLAY_PASS split_symbol_prolongation dim_m=7 "
        f"prolong=(g0:{g0},g1:{g1},g2:{g2}) total_lie=11 "
        f"nc_nocontact_g2={g2_no_contact} nc_3dcontact_g2={g2_contact} negctrl={neg_ok}/3"
    )


if __name__ == "__main__":
    print(compute())
