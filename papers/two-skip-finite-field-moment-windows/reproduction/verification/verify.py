"""Pure-integer exact finite-field verifier for SELF-24898629-H3 (1.0.0)."""

import ast
import itertools
import json
from pathlib import Path


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def mod_red(a, p):
    _, r = divmod(a, p)
    return r


def mod_pow(base, exp, p):
    res = 1
    b = mod_red(base, p)
    e = exp
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = mod_red(res * b, p)
        b = mod_red(b * b, p)
    return res


def mod_inv(a, p):
    x = mod_red(a, p)
    require(x != 0, "Zero has no modular inverse")
    return mod_pow(x, p - 2, p)


def elem_sym(vals, p):
    m = len(vals)
    e = [0] * (m + 1)
    e[0] = 1
    for v in vals:
        for k in range(m, 0, -1):
            e[k] = mod_red(e[k] + v * e[k - 1], p)
    return e


def get_e(e_arr, idx, lim):
    if 0 <= idx <= lim:
        return e_arr[idx]
    return 0


def poly_from_roots(roots, p):
    c = [1]
    for r in roots:
        nc = [0] * (len(c) + 1)
        for i, v in enumerate(c):
            nc[i] = mod_red(nc[i] - r * v, p)
            nc[i + 1] = mod_red(nc[i + 1] + v, p)
        c = nc
    return c


def det_mod(mat, p):
    n = len(mat)
    A = [row[:] for row in mat]
    det = 1
    for i in range(n):
        piv = -1
        for r in range(i, n):
            if mod_red(A[r][i], p) != 0:
                piv = r
                break
        if piv == -1:
            return 0
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = mod_red(-det, p)
        val = mod_red(A[i][i], p)
        det = mod_red(det * val, p)
        inv = mod_inv(val, p)
        for r in range(i + 1, n):
            if mod_red(A[r][i], p) != 0:
                fac = mod_red(A[r][i] * inv, p)
                for c in range(i, n):
                    A[r][c] = mod_red(A[r][c] - fac * A[i][c], p)
    return det


def rank_mod(mat, p):
    A = [row[:] for row in mat]
    rows = len(A)
    cols = len(A[0])
    rk = 0
    for c in range(cols):
        piv = -1
        for r in range(rk, rows):
            if mod_red(A[r][c], p) != 0:
                piv = r
                break
        if piv == -1:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = mod_inv(A[rk][c], p)
        for r in range(rk + 1, rows):
            if mod_red(A[r][c], p) != 0:
                fac = mod_red(A[r][c] * inv, p)
                for k in range(c, cols):
                    A[r][k] = mod_red(A[r][k] - fac * A[rk][k], p)
        rk += 1
    return rk


def find_min_weight(mat, p):
    m = len(mat)
    n = len(mat[0])
    for w in range(1, n + 1):
        for cols in itertools.combinations(range(n), w):
            sub = [[mat[r][c] for c in cols] for r in range(m)]
            if rank_mod(sub, p) < w:
                return w
    return n + 1


def ast_audit(path):
    tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    divs = fdivs = mods = floats = rcmp = asst = evex = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.FloorDiv):
            fdivs += 1
        elif isinstance(node, ast.Mod):
            mods += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                floats += 1
            elif node.func.id in ("round", "complex"):
                rcmp += 1
            elif node.func.id in ("eval", "exec"):
                evex += 1
        elif isinstance(node, (ast.Assert, ast.Try)):
            asst += 1
    return (divs, fdivs, mods, floats, rcmp, asst, evex)


def main():
    ast_tuple = ast_audit(__file__)
    require(ast_tuple == (0, 0, 0, 0, 0, 0, 0), "AST 7-Zero audit failed")

    det_checks = 0
    rk_m1 = 0
    rk_m2 = 0
    rec_checks = 0
    mds_count = 0
    near_mds_count = 0
    sub_m_count = 0
    zero_drop_count = 0

    for p in [5, 7, 11]:
        elems = list(range(1, p))
        for m in [3, 4]:
            if m > len(elems):
                continue
            for r1 in range(1, m):
                for r2 in range(r1 + 1, m + 1):
                    exps = [j for j in range(m + 2) if j not in (r1, r2)]
                    for s in [0, 1]:
                        for J in itertools.combinations(elems, m):
                            mat = [[mod_pow(a, s + j, p) for a in J] for j in exps]
                            d_actual = det_mod(mat, p)
                            rk = rank_mod(mat, p)
                            e = elem_sym(J, p)
                            delta = mod_red(
                                get_e(e, m - r1, m) * get_e(e, m + 1 - r2, m)
                                - get_e(e, m - r1 + 1, m) * get_e(e, m - r2, m),
                                p,
                            )
                            vand = 1
                            for idx1 in range(m):
                                for idx2 in range(idx1 + 1, m):
                                    vand = mod_red(vand * (J[idx2] - J[idx1]), p)
                            prod_s = 1
                            for a in J:
                                prod_s = mod_red(prod_s * mod_pow(a, s, p), p)
                            d_pred = mod_red(prod_s * delta * vand, p)
                            require(d_actual == d_pred, "Determinant identity mismatch")
                            det_checks += 1

                            h_mat = [
                                [get_e(e, m - r1, m), mod_red(-get_e(e, m + 1 - r1, m), p)],
                                [get_e(e, m - r2, m), mod_red(-get_e(e, m + 1 - r2, m), p)],
                            ]
                            rk_h = rank_mod(h_mat, p)
                            require(rk == m - 2 + rk_h, "Rank-nullity H_mat mismatch")
                            if rk == m - 1:
                                rk_m1 += 1
                            elif rk == m - 2:
                                rk_m2 += 1

                            if delta != 0:
                                require(rk == m, "Nonzero delta must give full rank")
                                xJ = [mod_red(idx + 1, p) for idx in range(m)]
                                y = [
                                    mod_red(sum(mat[row][col] * xJ[col] for col in range(m)), p)
                                    for row in range(m)
                                ]
                                p_j = poly_from_roots(J, p)
                                for idx_i, ai in enumerate(J):
                                    j_minus = [J[k] for k in range(m) if k != idx_i]
                                    ep = elem_sym(j_minus, p)
                                    l_i = poly_from_roots(j_minus, p)
                                    alpha = mod_red(
                                        get_e(ep, m - 1 - r1, m - 1) * get_e(e, m + 1 - r2, m)
                                        - get_e(ep, m - 1 - r2, m - 1) * get_e(e, m + 1 - r1, m),
                                        p,
                                    )
                                    beta = mod_red(
                                        get_e(ep, m - 1 - r1, m - 1) * get_e(e, m - r2, m)
                                        - get_e(ep, m - 1 - r2, m - 1) * get_e(e, m - r1, m),
                                        p,
                                    )
                                    g_poly = [0] * (m + 2)
                                    for d_idx, v in enumerate(l_i):
                                        g_poly[d_idx] = mod_red(g_poly[d_idx] + delta * v, p)
                                    for d_idx, v in enumerate(p_j):
                                        g_poly[d_idx] = mod_red(g_poly[d_idx] + alpha * v, p)
                                        g_poly[d_idx + 1] = mod_red(g_poly[d_idx + 1] + beta * v, p)
                                    require(
                                        g_poly[r1] == 0 and g_poly[r2] == 0,
                                        "Gap cancellation failed",
                                    )
                                    num = mod_red(
                                        sum(g_poly[j] * y[row_idx] for row_idx, j in enumerate(exps)),
                                        p,
                                    )
                                    denom = mod_red(mod_pow(ai, s, p) * delta, p)
                                    for ak in j_minus:
                                        denom = mod_red(denom * (ai - ak), p)
                                    x_rec = mod_red(num * mod_inv(denom, p), p)
                                    require(x_rec == xJ[idx_i], "Recovery mismatch")
                                    rec_checks += 1

    # Minimum-weight spectrum checks on F_5^x, F_7^x, and F_11^x (prefix 6)
    spec_cases = [
        (5, [1, 2, 3, 4], 3),
        (7, [1, 2, 3, 4, 5, 6], 3),
        (7, [1, 2, 3, 4, 5, 6], 4),
    ]
    for p, nodes, m in spec_cases:
        for r1 in range(1, m):
            for r2 in range(r1 + 1, m + 1):
                exps = [j for j in range(m + 2) if j not in (r1, r2)]
                mat = [[mod_pow(a, 1 + j, p) for a in nodes] for j in exps]
                dmin = find_min_weight(mat, p)
                w_lb = max(r1, r2 - r1 - 1, m + 1 - r2) + 1
                require(dmin >= w_lb, "Minimum weight below 3-block lower bound")
                if dmin == m + 1:
                    mds_count += 1
                elif dmin == m:
                    near_mds_count += 1
                else:
                    sub_m_count += 1
                # Negative control: include 0 with s=1 -> d_min = 1
                mat0 = [[mod_pow(a, 1 + j, p) for a in [0] + nodes[:m]] for j in exps]
                require(find_min_weight(mat0, p) == 1, "Zero-drop negative control failed")
                zero_drop_count += 1

    # Explicit rank-2 drop witness check: F_5^x, m=4, (r1,r2)=(2,3)
    exps_f5 = [0, 1, 4, 5]
    mat_f5 = [[mod_pow(a, j, 5) for a in [1, 2, 3, 4]] for j in exps_f5]
    require(rank_mod(mat_f5, 5) == 2, "F_5^x rank-2 collapse witness failed")

    # Explicit sub-m witness: F_7^x, m=3, (r1,r2)=(1,3), subgroup {1,6}
    exps_f7 = [0, 2, 4]
    mat_f7_sub = [[mod_pow(a, 1 + j, 7) for a in [1, 2, 3, 4, 5, 6]] for j in exps_f7]
    require(find_min_weight(mat_f7_sub, 7) == 2, "F_7^x sub-m witness failed")

    summary = (
        f"TWO_SKIP_MOMENT_PASS ast={ast_tuple} det={det_checks} "
        f"rk_m1={rk_m1} rk_m2={rk_m2} rec={rec_checks} "
        f"mds={mds_count} near_mds={near_mds_count} sub_m={sub_m_count} "
        f"zero_drop={zero_drop_count}"
    )

    witness_path = Path(__file__).resolve().parent.parent.joinpath("witnesses", "two_skip_witnesses.json")
    if witness_path.exists():
        wdata = json.loads(witness_path.read_text(encoding="utf-8"))
        require(wdata["det_checks"] == det_checks, "Witness det_checks mismatch")
        require(wdata["rk_m1"] == rk_m1, "Witness rk_m1 mismatch")
        require(wdata["rk_m2"] == rk_m2, "Witness rk_m2 mismatch")
        require(wdata["rec_checks"] == rec_checks, "Witness rec_checks mismatch")
        require(wdata["mds_count"] == mds_count, "Witness mds_count mismatch")
        require(wdata["near_mds_count"] == near_mds_count, "Witness near_mds_count mismatch")
        require(wdata["sub_m_count"] == sub_m_count, "Witness sub_m_count mismatch")
        require(wdata["zero_drop_count"] == zero_drop_count, "Witness zero_drop_count mismatch")

    print(summary)


if __name__ == "__main__":
    main()
