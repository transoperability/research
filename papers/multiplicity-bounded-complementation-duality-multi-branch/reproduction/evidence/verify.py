#!/usr/bin/env python3
"""Pure-integer pure-integer deterministic verification for c-bounded unitary practical duality and multi-branch reduction."""

import ast
from math import gcd, isqrt


def unitary_divisors(n):
    divs = []
    for d in range(1, n + 1):
        q, r = divmod(n, d)
        if r == 0 and gcd(d, q) == 1:
            divs.append(d)
    return divs


def compute_ell_and_L_c(m, c):
    U = unitary_divisors(m)
    S = c * sum(U)
    INF = 10 ** 9
    ell = [INF] * (S + 1)
    L = [-1] * (S + 1)
    ell[0] = 0
    L[0] = 0
    for d in U:
        new_ell = ell[:]
        new_L = L[:]
        for s in range(S + 1):
            if ell[s] == INF:
                continue
            for a in range(1, c + 1):
                ns = s + a * d
                if ns <= S:
                    if ell[s] + a < new_ell[ns]:
                        new_ell[ns] = ell[s] + a
                    if L[s] + a > new_L[ns]:
                        new_L[ns] = L[s] + a
        ell = new_ell
        L = new_L
    return U, S, ell, L


def c_triangular_deficit(c, delta):
    disc = c * c + 8 * c * delta
    root = isqrt(disc)
    q, _ = divmod(root - c, 2)
    return q


def verify_c_min_sum_identity(max_r=30, max_c=6):
    checked = 0
    for c in range(1, max_c + 1):
        for r in range(0, max_r + 1):
            k, s = divmod(r, c)
            s_min_direct = 0
            for j in range(1, k + 1):
                s_min_direct += c * j
            s_min_direct += s * (k + 1)
            lhs_num = 2 * c * s_min_direct
            rhs_num = r * (r + c) + s * (c - s)
            if lhs_num != rhs_num:
                return False, checked
            if 2 * c * s_min_direct < r * (r + c):
                return False, checked
            checked += 1
    return True, checked


def verify_multibranch_and_duality(m, c, q):
    U, S, ell, L = compute_ell_and_L_c(m, c)
    if any(x >= 10 ** 8 for x in ell):
        return {"ok": False, "reason": "not_c_unitary_practical"}
    dual_ok = all(ell[S - u] == c * len(U) - L[u] for u in range(S + 1))
    _, _, ell_qm, _ = compute_ell_and_L_c(q * m, c)
    exact_match = True
    for x in range(1, q * m):
        a, b = divmod(x, q)
        t_cap, _ = divmod(S - b, q)
        t_max = min(a, t_cap)
        val = min(ell[a - t] + ell[b + t * q] for t in range(t_max + 1))
        if val != ell_qm[x]:
            exact_match = False
            break
    fc_qm = max(ell_qm[1:q * m + 1])
    return {
        "ok": dual_ok and exact_match,
        "dual_ok": dual_ok,
        "exact_match": exact_match,
        "fc_qm": fc_qm,
        "sigma_c": S,
        "fc_m": max(ell[1:m + 1]),
        "c_two_w": c * len(U),
    }


def verify_formula_only(m, c, q):
    U, S, ell, L = compute_ell_and_L_c(m, c)
    if any(x >= 10 ** 8 for x in ell):
        return {"ok": False, "reason": "not_c_unitary_practical"}
    dual_ok = all(ell[S - u] == c * len(U) - L[u] for u in range(S + 1))
    best_f = 1
    for x in range(1, q * m):
        a, b = divmod(x, q)
        t_cap, _ = divmod(S - b, q)
        t_max = min(a, t_cap)
        val = min(ell[a - t] + ell[b + t * q] for t in range(t_max + 1))
        if val > best_f:
            best_f = val
    delta = 1 + S - q
    tri_lb = max(ell[1:m]) + c * len(U) - c_triangular_deficit(c, delta)
    return {
        "ok": dual_ok and best_f >= tri_lb,
        "dual_ok": dual_ok,
        "fc_qm": best_f,
        "tri_lb": tri_lb,
        "delta": delta,
        "L_delta": L[delta],
        "fc_m": max(ell[1:m + 1]),
        "c_two_w": c * len(U),
    }


def run_ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    floats = 0
    divs = 0
    fdivs = 0
    asserts = 0
    trys = 0
    dyn = 0
    aug_fdivs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                floats += 1
            elif node.func.id in ("eval", "exec"):
                dyn += 1
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                divs += 1
            elif isinstance(node.op, ast.FloorDiv):
                fdivs += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            aug_fdivs += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Try):
            trys += 1
    return (floats, divs, fdivs, aug_fdivs, asserts, trys, dyn)


def main():
    ast_tuple = run_ast_audit(__file__)
    ast_clean = (sum(ast_tuple) == 0)

    id_ok, id_count = verify_c_min_sum_identity(30, 6)

    # Full DP + multi-branch exactness checks
    full_cases = [
        (6, 2, 23),
        (6, 2, 25),
        (6, 3, 37),
        (12, 2, 41),
        (12, 3, 61),
        (30, 1, 17),
        (30, 1, 19),
        (30, 1, 29),
        (30, 2, 139),
        (30, 3, 211),
    ]
    full_results = {}
    full_ok = True
    for m, c, q in full_cases:
        res = verify_multibranch_and_duality(m, c, q)
        full_results[f"{m}_{c}_{q}"] = res
        if not res["ok"]:
            full_ok = False

    # Primorial c-bounded ceiling / rescue table (including m=210)
    table_cases = [
        (6, 2, 25, 0, 10),
        (6, 2, 23, 2, 8),
        (6, 3, 37, 0, 14),
        (12, 2, 41, 0, 11),
        (12, 3, 61, 0, 15),
        (30, 2, 139, 6, 16),
        (30, 3, 211, 6, 24),
        (210, 2, 1153, 0, 37),
        (210, 3, 1723, 6, 49),
    ]
    table_ok = True
    table_results = {}
    for m, c, q, exp_delta, exp_fc in table_cases:
        res = verify_formula_only(m, c, q)
        table_results[f"{m}_{c}_{q}"] = res
        if not res["ok"] or res["delta"] != exp_delta or res["fc_qm"] != exp_fc or res["tri_lb"] != exp_fc:
            table_ok = False

    # Negative controls
    # NC1: m=12 is NOT 1-unitary practical
    _, _, ell12_c1, _ = compute_ell_and_L_c(12, 1)
    nc1_not_1up = (ell12_c1[2] >= 10 ** 8)

    # NC2: non-coprime q=145 for m=30, c=2 violates Theorem 1 bound (gives 9 < 20)
    _, _, ell_noncoprime, _ = compute_ell_and_L_c(145 * 30, 2)
    nc2_noncoprime_val = max(ell_noncoprime[1:145 * 30 + 1])
    nc2_ok = (gcd(145, 30) == 5 and nc2_noncoprime_val == 9)

    # NC3: 2-branch truncation fails at x=45 for m=30, c=1, q=19 (2-branch gives 3, true=2 via t=2)
    _, _, ell30_c1, _ = compute_ell_and_L_c(30, 1)
    _, _, ell_570_c1, _ = compute_ell_and_L_c(570, 1)
    a45, b45 = divmod(45, 19)
    two_branch_45 = min(ell30_c1[a45] + ell30_c1[b45], ell30_c1[a45 - 1] + ell30_c1[b45 + 19])
    true_45 = ell_570_c1[45]
    nc3_ok = (two_branch_45 == 3 and true_45 == 2)

    neg_ok = nc1_not_1up and nc2_noncoprime_val == 9 and nc3_ok

    overall = ast_clean and id_ok and full_ok and table_ok and neg_ok
    status = "PASS" if overall else "FAIL"
    print(
        f"C_UNITARY_H6_{status} "
        f"ast={ast_tuple} "
        f"id_checks={id_count} "
        f"full_cases={len(full_cases)} "
        f"table_cases={len(table_cases)} "
        f"nc1={nc1_not_1up} "
        f"nc2_val={nc2_noncoprime_val} "
        f"nc3_2b={two_branch_45}_true={true_45} "
        f"m210_c3_f3={table_results['210_3_1723']['fc_qm']}"
    )


if __name__ == "__main__":
    main()
