from fractions import Fraction


def make_asym_cross(a1, a2, short_cross=False):
    n = 4 + a1 + a2
    w_deg = -(a1 + 2) if short_cross else -(a2 + 2)
    deg = [-1, -1, -1] + [-(k + 1) for k in range(1, a1 + 1)] + [-(k + 1) for k in range(1, a2 + 1)] + [w_deg]
    c1 = [3 + k - 1 for k in range(1, a1 + 1)]
    c2 = [3 + a1 + k - 1 for k in range(1, a2 + 1)]
    w = 3 + a1 + a2
    brs = [(0, 1, c1[0], 1), (0, 2, c2[0], 1)]
    for k in range(a1 - 1):
        brs.append((0, c1[k], c1[k + 1], 1))
    for k in range(a2 - 1):
        brs.append((0, c2[k], c2[k + 1], 1))
    if not short_cross:
        brs.append((1, c2[a2 - 1], w, 1))
        for j in range(1, a1 + 1):
            s = -1 if (j % 2 == 1) else 1
            brs.append((c1[j - 1], c2[a2 - j - 1], w, s))
    else:
        brs.append((2, c1[a1 - 1], w, 1))
        for j in range(1, a1):
            s = -1 if (j % 2 == 1) else 1
            brs.append((c2[j - 1], c1[a1 - j - 1], w, s))
    return n, deg, brs


def make_asym_self(a1, a2, mode="dual"):
    c1 = [3 + k - 1 for k in range(1, a1 + 1)]
    c2 = [3 + a1 + k - 1 for k in range(1, a2 + 1)]
    brs = [(0, 1, c1[0], 1), (0, 2, c2[0], 1)]
    for k in range(a1 - 1):
        brs.append((0, c1[k], c1[k + 1], 1))
    for k in range(a2 - 1):
        brs.append((0, c2[k], c2[k + 1], 1))
    if mode == "dual":
        n = 5 + a1 + a2
        deg = (
            [-1, -1, -1]
            + [-(k + 1) for k in range(1, a1 + 1)]
            + [-(k + 1) for k in range(1, a2 + 1)]
            + [-(a1 + 2), -(a2 + 2)]
        )
        w1, w2 = 3 + a1 + a2, 4 + a1 + a2
        brs.append((1, c1[a1 - 1], w1, 1))
        brs.append((2, c2[a2 - 1], w2, 1))
        for j in range(1, (a1 + 1) // 2):
            if j < a1 - j:
                brs.append((c1[j - 1], c1[a1 - j - 1], w1, -1 if (j % 2 == 1) else 1))
        for j in range(1, (a2 + 1) // 2):
            if j < a2 - j:
                brs.append((c2[j - 1], c2[a2 - j - 1], w2, -1 if (j % 2 == 1) else 1))
    elif mode == "short":
        n = 4 + a1 + a2
        deg = (
            [-1, -1, -1]
            + [-(k + 1) for k in range(1, a1 + 1)]
            + [-(k + 1) for k in range(1, a2 + 1)]
            + [-(a1 + 2)]
        )
        w1 = 3 + a1 + a2
        brs.append((1, c1[a1 - 1], w1, 1))
        for j in range(1, (a1 + 1) // 2):
            if j < a1 - j:
                brs.append((c1[j - 1], c1[a1 - j - 1], w1, -1 if (j % 2 == 1) else 1))
    elif mode == "long":
        n = 4 + a1 + a2
        deg = (
            [-1, -1, -1]
            + [-(k + 1) for k in range(1, a1 + 1)]
            + [-(k + 1) for k in range(1, a2 + 1)]
            + [-(a2 + 2)]
        )
        w2 = 3 + a1 + a2
        brs.append((2, c2[a2 - 1], w2, 1))
        for j in range(1, (a2 + 1) // 2):
            if j < a2 - j:
                brs.append((c2[j - 1], c2[a2 - j - 1], w2, -1 if (j % 2 == 1) else 1))
    else:
        raise ValueError("Unknown mode")
    return n, deg, brs


def build_br(brs):
    br = {}
    for i, j, k, c in brs:
        br[(i, j)] = br.get((i, j), []) + [(Fraction(c), k)]
        br[(j, i)] = br.get((j, i), []) + [(Fraction(-c), k)]
    return br


def count_jacobi_fails(n, br):
    fails = 0
    for x in range(n):
        for y in range(x + 1, n):
            for z in range(y + 1, n):
                res = {}
                for p, q, r in ((x, y, z), (y, z, x), (z, x, y)):
                    for c1, m in br.get((q, r), []):
                        for c2, k in br.get((p, m), []):
                            res[k] = res.get(k, Fraction(0)) + c1 * c2
                if any(v != 0 for v in res.values()):
                    fails = fails + 1
    return fails


def rref_nullity(rows, ncols):
    mat = [list(r) for r in rows]
    piv = 0
    for col in range(ncols):
        sel = None
        for r in range(piv, len(mat)):
            if mat[r][col] != 0:
                sel = r
                break
        if sel is None:
            continue
        mat[piv], mat[sel] = mat[sel], mat[piv]
        inv = Fraction(1, 1) * Fraction(mat[piv][col].denominator, mat[piv][col].numerator)
        mat[piv] = [x * inv for x in mat[piv]]
        for r in range(len(mat)):
            if r != piv and mat[r][col] != 0:
                f = mat[r][col]
                mat[r] = [mat[r][c] - f * mat[piv][c] for c in range(ncols)]
        piv = piv + 1
    return ncols - piv


def compute_dims(n, deg, br):
    g0_vars = [
        (i, j)
        for j in range(n)
        for i in range(n)
        if deg[i] == deg[j] and not (deg[i] == -1 and ((i == 0) != (j == 0)))
    ]
    var_idx = {v: idx for idx, v in enumerate(g0_vars)}
    rows = []
    for x in range(n):
        for y in range(x + 1, n):
            td = deg[x] + deg[y]
            for k in range(n):
                if deg[k] != td:
                    continue
                row = [Fraction(0)] * len(g0_vars)
                for c, m in br.get((x, y), []):
                    if (k, m) in var_idx:
                        idx = var_idx[(k, m)]
                        row[idx] = row[idx] + c
                for i in range(n):
                    if (i, x) in var_idx:
                        for c, m in br.get((i, y), []):
                            if m == k:
                                idx = var_idx[(i, x)]
                                row[idx] = row[idx] - c
                for i in range(n):
                    if (i, y) in var_idx:
                        for c, m in br.get((x, i), []):
                            if m == k:
                                idx = var_idx[(i, y)]
                                row[idx] = row[idx] - c
                if any(row):
                    rows.append(row)
    d0 = rref_nullity(rows, len(g0_vars))

    phi_vars = []
    for x in range(n):
        if deg[x] == -1:
            for (i, j) in g0_vars:
                phi_vars.append(("D", x, i, j))
        else:
            for i in range(n):
                if deg[i] == deg[x] + 1:
                    phi_vars.append(("M", x, i))
    p_idx = {v: idx for idx, v in enumerate(phi_vars)}
    prows = []
    for x in range(n):
        if deg[x] == -1:
            for r in rows:
                prow = [Fraction(0)] * len(phi_vars)
                for idx, val in enumerate(r):
                    if val != 0:
                        i, j = g0_vars[idx]
                        pcol = p_idx[("D", x, i, j)]
                        prow[pcol] = prow[pcol] + val
                prows.append(prow)
    for x in range(n):
        for y in range(x + 1, n):
            td = deg[x] + deg[y] + 1
            if td >= 0:
                continue
            for k in range(n):
                if deg[k] != td:
                    continue
                prow = [Fraction(0)] * len(phi_vars)
                for c, m in br.get((x, y), []):
                    if ("M", m, k) in p_idx:
                        pcol = p_idx[("M", m, k)]
                        prow[pcol] = prow[pcol] + c
                if deg[x] == -1:
                    if (k, y) in var_idx:
                        pcol = p_idx[("D", x, k, y)]
                        prow[pcol] = prow[pcol] - 1
                else:
                    for i in range(n):
                        if ("M", x, i) in p_idx:
                            for c, m in br.get((i, y), []):
                                if m == k:
                                    pcol = p_idx[("M", x, i)]
                                    prow[pcol] = prow[pcol] - c
                if deg[y] == -1:
                    if (k, x) in var_idx:
                        pcol = p_idx[("D", y, k, x)]
                        prow[pcol] = prow[pcol] + 1
                else:
                    for i in range(n):
                        if ("M", y, i) in p_idx:
                            for c, m in br.get((x, i), []):
                                if m == k:
                                    pcol = p_idx[("M", y, i)]
                                    prow[pcol] = prow[pcol] - c
                if any(prow):
                    prows.append(prow)
    d1 = rref_nullity(prows, len(phi_vars))
    return d0, d1


def verify_weighted_phi_e(a1, a2, mode="dual"):
    n, deg, brs = make_asym_self(a1, a2, mode=mode)
    br = build_br(brs)
    c1 = [3 + k - 1 for k in range(1, a1 + 1)]
    c2 = [3 + a1 + k - 1 for k in range(1, a2 + 1)]
    phi_e_map = {0: Fraction(-2), 1: Fraction(a1), 2: Fraction(a2)}
    phi_m = {}
    for k in range(1, a1 + 1):
        phi_e_map[c1[k - 1]] = Fraction(a1 - 2 * k)
        target = 1 if k == 1 else c1[k - 2]
        phi_m[c1[k - 1]] = (Fraction(k * (a1 - k + 1)), target)
    for k in range(1, a2 + 1):
        phi_e_map[c2[k - 1]] = Fraction(a2 - 2 * k)
        target = 2 if k == 1 else c2[k - 2]
        phi_m[c2[k - 1]] = (Fraction(k * (a2 - k + 1)), target)
    if mode == "dual":
        phi_e_map[3 + a1 + a2] = Fraction(0)
        phi_m[3 + a1 + a2] = (Fraction(0), c1[a1 - 1])
        phi_e_map[4 + a1 + a2] = Fraction(0)
        phi_m[4 + a1 + a2] = (Fraction(0), c2[a2 - 1])
    elif mode == "short":
        phi_e_map[3 + a1 + a2] = Fraction(0)
        phi_m[3 + a1 + a2] = (Fraction(0), c1[a1 - 1])
    else:
        phi_e_map[3 + a1 + a2] = Fraction(0)
        phi_m[3 + a1 + a2] = (Fraction(0), c2[a2 - 1])

    for x in range(n):
        for y in range(x + 1, n):
            lhs = {}
            for c, m in br.get((x, y), []):
                if m in phi_m:
                    cm, tm = phi_m[m]
                    if cm != 0:
                        lhs[tm] = lhs.get(tm, Fraction(0)) + c * cm
            rhs = {}
            if deg[x] == -1:
                if x == 0:
                    rhs[y] = rhs.get(y, Fraction(0)) + phi_e_map[y]
            else:
                cx, tx = phi_m[x]
                if cx != 0:
                    for c, m in br.get((tx, y), []):
                        rhs[m] = rhs.get(m, Fraction(0)) + cx * c
            if deg[y] == -1:
                if y == 0:
                    rhs[x] = rhs.get(x, Fraction(0)) - phi_e_map[x]
            else:
                cy, ty = phi_m[y]
                if cy != 0:
                    for c, m in br.get((x, ty), []):
                        rhs[m] = rhs.get(m, Fraction(0)) + cy * c
            keys = set(lhs.keys()) | set(rhs.keys())
            for k in keys:
                if lhs.get(k, Fraction(0)) != rhs.get(k, Fraction(0)):
                    return False
    return True


def verify_long_only_shear_and_psi(a1, a2):
    n, deg, brs = make_asym_self(a1, a2, mode="long")
    br = build_br(brs)
    c1 = [3 + k - 1 for k in range(1, a1 + 1)]
    c2 = [3 + a1 + k - 1 for k in range(1, a2 + 1)]

    # Shear derivation T in g0: v2 -> v1, c2_k -> c1_k (k <= a1), else 0
    T = {2: 1}
    for k in range(1, a1 + 1):
        T[c2[k - 1]] = c1[k - 1]

    for x in range(n):
        for y in range(x + 1, n):
            lhs = {}
            for c, m in br.get((x, y), []):
                if m in T:
                    lhs[T[m]] = lhs.get(T[m], Fraction(0)) + c
            rhs = {}
            if x in T:
                for c, m in br.get((T[x], y), []):
                    rhs[m] = rhs.get(m, Fraction(0)) + c
            if y in T:
                for c, m in br.get((x, T[y]), []):
                    rhs[m] = rhs.get(m, Fraction(0)) + c
            for k in set(lhs.keys()) | set(rhs.keys()):
                if lhs.get(k, Fraction(0)) != rhs.get(k, Fraction(0)):
                    return False

    # Prolongation element psi in g1: psi(e) = T, psi(c2_k) = k * c1_{k-1} (1 <= k <= a1+1, c1_0=v1), else 0
    psi_m = {}
    for k in range(1, a1 + 2):
        target = 1 if k == 1 else c1[k - 2]
        psi_m[c2[k - 1]] = (Fraction(k), target)

    for x in range(n):
        for y in range(x + 1, n):
            lhs = {}
            for c, m in br.get((x, y), []):
                if m in psi_m:
                    cm, tm = psi_m[m]
                    lhs[tm] = lhs.get(tm, Fraction(0)) + c * cm
            rhs = {}
            if deg[x] == -1:
                if x == 0 and y in T:
                    rhs[T[y]] = rhs.get(T[y], Fraction(0)) + Fraction(1)
            else:
                if x in psi_m:
                    cx, tx = psi_m[x]
                    for c, m in br.get((tx, y), []):
                        rhs[m] = rhs.get(m, Fraction(0)) + cx * c
            if deg[y] == -1:
                if y == 0 and x in T:
                    rhs[T[x]] = rhs.get(T[x], Fraction(0)) - Fraction(1)
            else:
                if y in psi_m:
                    cy, ty = psi_m[y]
                    for c, m in br.get((x, ty), []):
                        rhs[m] = rhs.get(m, Fraction(0)) + cy * c
            for k in set(lhs.keys()) | set(rhs.keys()):
                if lhs.get(k, Fraction(0)) != rhs.get(k, Fraction(0)):
                    return False
    return True


def main():
    cross_long = 0
    cross_short = 0
    self_short_dual_pass = 0
    self_long_pass = 0
    self_even_fail = 0
    phi_e_checks = 0
    shear_psi_checks = 0

    for a1, a2 in ((2, 3), (2, 4), (3, 4), (3, 5), (4, 5)):
        n, deg, brs = make_asym_cross(a1, a2, short_cross=False)
        br = build_br(brs)
        if count_jacobi_fails(n, br) == 0:
            raise RuntimeError("Long cross failed")
        cross_long = cross_long + 1

        n2, deg2, brs2 = make_asym_cross(a1, a2, short_cross=True)
        br2 = build_br(brs2)
        if count_jacobi_fails(n2, br2) == 0:
            raise RuntimeError("Short cross failed")
        cross_short = cross_short + 1

    short_dual_cases = [(a1, a2, m) for a1, a2 in ((3, 5), (3, 7), (5, 7)) for m in ("dual", "short")] + [(3, 4, "short")]
    for a1, a2, mode in short_dual_cases:
        n, deg, brs = make_asym_self(a1, a2, mode=mode)
        br = build_br(brs)
        if count_jacobi_fails(n, br) != 0 or compute_dims(n, deg, br) != (3, 1):
            raise RuntimeError("Asym short/dual pass failed")
        if not verify_weighted_phi_e(a1, a2, mode=mode):
            raise RuntimeError("Weighted phi_e failed")
        self_short_dual_pass = self_short_dual_pass + 1
        phi_e_checks = phi_e_checks + 1

    long_only_cases = [(2, 3), (2, 5), (3, 5), (3, 7), (4, 5), (5, 7)]
    for a1, a2 in long_only_cases:
        n, deg, brs = make_asym_self(a1, a2, mode="long")
        br = build_br(brs)
        if count_jacobi_fails(n, br) != 0 or compute_dims(n, deg, br) != (4, 2):
            raise RuntimeError("Asym long-only pass failed")
        if not verify_weighted_phi_e(a1, a2, mode="long"):
            raise RuntimeError("Long-only weighted phi_e failed")
        if not verify_long_only_shear_and_psi(a1, a2):
            raise RuntimeError("Long-only shear/psi failed")
        self_long_pass = self_long_pass + 1
        phi_e_checks = phi_e_checks + 1
        shear_psi_checks = shear_psi_checks + 1

    fail_cases = [(2, 3, "short"), (2, 4, "short"), (4, 5, "short"), (3, 4, "dual"), (3, 4, "long")]
    for a1, a2, mode in fail_cases:
        n, deg, brs = make_asym_self(a1, a2, mode=mode)
        br = build_br(brs)
        if count_jacobi_fails(n, br) == 0:
            raise RuntimeError("Asym even self fail control failed")
        self_even_fail = self_even_fail + 1

    print(
        "ASYM_CHAINS_VERIFIED"
        f" cross_long={cross_long}"
        f" cross_short={cross_short}"
        f" self_short_dual={self_short_dual_pass}"
        f" self_long={self_long_pass}"
        f" self_even_fail={self_even_fail}"
        f" phi_e={phi_e_checks}"
        f" shear_psi={shear_psi_checks}"
    )


if __name__ == "__main__":
    main()
