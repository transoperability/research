from fractions import Fraction


def make_single_chain(a, sign_override=None):
    n = a + 3
    deg = [-1, -1] + [-(k + 1) for k in range(1, a + 1)] + [-(a + 2)]
    brs = [(0, 1, 2, 1)]
    for k in range(1, a):
        brs.append((0, k + 1, k + 2, 1))
    brs.append((1, a + 1, a + 2, 1))
    for j in range(1, (a + 1) // 2):
        if j < a - j:
            if sign_override is not None and j == 1:
                s = sign_override
            else:
                s = -1 if (j % 2 == 1) else 1
            brs.append((j + 1, a - j + 1, a + 2, s))
    return n, deg, brs


def make_two_chain_offdiag(a, sigma, sign_override=None):
    n = 2 * a + 4
    deg = [-1, -1, -1] + [-(k + 1) for k in range(1, a + 1) for _ in (1, 2)] + [-(a + 2)]
    brs = [(0, 1, 3, 1), (0, 2, 4, 1)]
    for k in range(1, a):
        brs.append((0, 3 + 2 * (k - 1), 3 + 2 * k, 1))
        brs.append((0, 4 + 2 * (k - 1), 4 + 2 * k, 1))
    w = 2 * a + 3
    brs.append((1, 4 + 2 * (a - 1), w, 1))
    brs.append((2, 3 + 2 * (a - 1), w, sigma))
    for j in range(1, a):
        if sign_override is not None and j == 1:
            s = sign_override
        else:
            s = -1 if (j % 2 == 1) else 1
        brs.append((3 + 2 * (j - 1), 4 + 2 * (a - j - 1), w, s))
    return n, deg, brs


def make_two_chain_diag(a):
    n = 2 * a + 4
    deg = [-1, -1, -1] + [-(k + 1) for k in range(1, a + 1) for _ in (1, 2)] + [-(a + 2)]
    brs = [(0, 1, 3, 1), (0, 2, 4, 1)]
    for k in range(1, a):
        brs.append((0, 3 + 2 * (k - 1), 3 + 2 * k, 1))
        brs.append((0, 4 + 2 * (k - 1), 4 + 2 * k, 1))
    w = 2 * a + 3
    brs.append((1, 3 + 2 * (a - 1), w, 1))
    for j in range(1, (a + 1) // 2):
        if j < a - j:
            s = -1 if (j % 2 == 1) else 1
            brs.append((3 + 2 * (j - 1), 3 + 2 * (a - j - 1), w, s))
    return n, deg, brs


def build_bracket_dict(brackets):
    br = {}
    for i, j, k, c in brackets:
        br[(i, j)] = br.get((i, j), []) + [(Fraction(c), k)]
        br[(j, i)] = br.get((j, i), []) + [(Fraction(-c), k)]
    return br


def count_jacobi_failures(n, br):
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


def compute_g0_g1_dims(n, deg, br):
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


def verify_universal_phi_e(a, two_chain, sigma, diag=False):
    if not two_chain:
        n, deg, brs = make_single_chain(a)
        phi_e_map = {0: Fraction(-2, a), 1: Fraction(1, 1)}
        for k in range(1, a + 1):
            phi_e_map[k + 1] = Fraction(a - 2 * k, a)
        phi_e_map[a + 2] = Fraction(0, 1)
        phi_m = {}
        for k in range(1, a + 1):
            coeff = Fraction(k * (a - k + 1), a)
            target = 1 if k == 1 else k
            phi_m[k + 1] = (coeff, target)
        phi_m[a + 2] = (Fraction(0, 1), a + 1)
    else:
        n, deg, brs = make_two_chain_diag(a) if diag else make_two_chain_offdiag(a, sigma)
        phi_e_map = {0: Fraction(-2, a), 1: Fraction(1, 1), 2: Fraction(1, 1)}
        for k in range(1, a + 1):
            val = Fraction(a - 2 * k, a)
            phi_e_map[3 + 2 * (k - 1)] = val
            phi_e_map[4 + 2 * (k - 1)] = val
        phi_e_map[2 * a + 3] = Fraction(0, 1)
        phi_m = {}
        for k in range(1, a + 1):
            coeff = Fraction(k * (a - k + 1), a)
            idx1 = 3 + 2 * (k - 1)
            idx2 = 4 + 2 * (k - 1)
            t1 = 1 if k == 1 else 3 + 2 * (k - 2)
            t2 = 2 if k == 1 else 4 + 2 * (k - 2)
            phi_m[idx1] = (coeff, t1)
            phi_m[idx2] = (coeff, t2)
        phi_m[2 * a + 3] = (Fraction(0, 1), 3 + 2 * (a - 1))

    br = build_bracket_dict(brs)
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


def main():
    single_checks = 0
    two_offdiag_checks = 0
    two_diag_checks = 0
    phi_e_checks = 0
    neg_controls = 0

    for a in (2, 3, 4, 5, 6, 7, 8, 9):
        n, deg, brs = make_single_chain(a)
        br = build_bracket_dict(brs)
        jf = count_jacobi_failures(n, br)
        d0, d1 = compute_g0_g1_dims(n, deg, br)
        if a % 2 == 0:
            if jf == 0 or d0 != 2 or d1 != 0:
                raise RuntimeError("Single even failed")
        else:
            exp_d1 = 2 if a == 3 else 1
            if jf != 0 or d0 != 2 or d1 != exp_d1:
                raise RuntimeError("Single odd failed")
            if not verify_universal_phi_e(a, False, 0):
                raise RuntimeError("Single phi_e failed")
            phi_e_checks = phi_e_checks + 1
        single_checks = single_checks + 1

    for a in (2, 3, 4, 5, 6):
        good_sigma = -1 if (a % 2 == 0) else 1
        for sigma in (-1, 1):
            n, deg, brs = make_two_chain_offdiag(a, sigma)
            br = build_bracket_dict(brs)
            jf = count_jacobi_failures(n, br)
            d0, d1 = compute_g0_g1_dims(n, deg, br)
            if sigma == good_sigma:
                exp_d0 = 5 if sigma == -1 else 3
                exp_d1 = 3 if a == 2 else 1
                if jf != 0 or d0 != exp_d0 or d1 != exp_d1:
                    raise RuntimeError("TwoChain good failed")
                if not verify_universal_phi_e(a, True, sigma):
                    raise RuntimeError("TwoChain phi_e failed")
                phi_e_checks = phi_e_checks + 1
            else:
                if jf == 0 or d0 != 3 or d1 != 0:
                    raise RuntimeError("TwoChain bad failed")
            two_offdiag_checks = two_offdiag_checks + 1

    for a in (2, 3, 4, 5, 7):
        n, deg, brs = make_two_chain_diag(a)
        br = build_bracket_dict(brs)
        jf = count_jacobi_failures(n, br)
        d0, d1 = compute_g0_g1_dims(n, deg, br)
        if a % 2 == 0:
            if jf == 0 or d0 != 4 or d1 != 0:
                raise RuntimeError("Diag even failed")
        else:
            if jf != 0 or d0 != 4 or d1 != 1:
                raise RuntimeError("Diag odd failed")
            if not verify_universal_phi_e(a, True, 0, diag=True):
                raise RuntimeError("Diag phi_e failed")
            phi_e_checks = phi_e_checks + 1
        two_diag_checks = two_diag_checks + 1

    n1, deg1, brs1 = make_single_chain(3, sign_override=1)
    br_n1 = build_bracket_dict(brs1)
    if count_jacobi_failures(n1, br_n1) == 0 or compute_g0_g1_dims(n1, deg1, br_n1) != (2, 0):
        raise RuntimeError("Neg ctrl 1 failed")
    neg_controls = neg_controls + 1

    n2, deg2, brs2 = make_two_chain_offdiag(2, -1, sign_override=1)
    br_n2 = build_bracket_dict(brs2)
    if count_jacobi_failures(n2, br_n2) == 0 or compute_g0_g1_dims(n2, deg2, br_n2) != (5, 0):
        raise RuntimeError("Neg ctrl 2 failed")
    neg_controls = neg_controls + 1

    print(
        "JACOBI_COMPLETION_VERIFIED"
        f" single={single_checks}"
        f" two_offdiag={two_offdiag_checks}"
        f" two_diag={two_diag_checks}"
        f" phi_e={phi_e_checks}"
        f" neg_ctrl={neg_controls}"
    )


if __name__ == "__main__":
    main()
