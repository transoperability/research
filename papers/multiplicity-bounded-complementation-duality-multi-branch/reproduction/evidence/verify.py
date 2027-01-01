#!/usr/bin/env python3
"""Pure-integer deterministic verification for c-bounded unitary practical duality and multi-branch reduction."""

import ast
import sys
from math import gcd, isqrt


def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = isqrt(n)
    d = 3
    while d <= limit:
        if n % d == 0:
            return False
        d += 2
    return True


def is_prime_power(n):
    if n < 2:
        return False
    if is_prime(n):
        return True
    d = 2
    limit = isqrt(n)
    while d <= limit:
        if n % d == 0:
            if not is_prime(d):
                return False
            tmp = n
            while tmp % d == 0:
                tmp, _ = divmod(tmp, d)
            return tmp == 1
        d += 1 if d == 2 else 2
    return False


def largest_coprime_prime_power(m, upper):
    candidate = upper
    while candidate >= 2:
        if gcd(candidate, m) == 1 and is_prime_power(candidate):
            return candidate
        candidate -= 1
    return 0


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


def verify_formula_only(m, c, q, check_maximal=True):
    U, S, ell, L = compute_ell_and_L_c(m, c)
    if any(x >= 10 ** 8 for x in ell):
        return {"ok": False, "reason": "not_c_unitary_practical"}
    pp_ok = is_prime_power(q) and gcd(q, m) == 1
    max_ok = (largest_coprime_prime_power(m, S + 1) == q) if check_maximal else True
    dual_ok = all(ell[S - u] == c * len(U) - L[u] for u in range(S + 1))
    best_f = 1
    if 2 * q > S:
        INF_LOCAL = 10 ** 9
        pairs_b0 = set()
        pairs_apos = set()
        for b in range(q):
            v0 = ell[b]
            v1 = ell[b + q] if b + q <= S else INF_LOCAL
            if b >= 1:
                pairs_b0.add(v0)
            pairs_apos.add((v0, v1))
        if pairs_b0:
            m0 = max(pairs_b0)
            if m0 > best_f:
                best_f = m0
        for a in range(1, m):
            ea = ell[a]
            ea1 = ell[a - 1]
            for v0, v1 in pairs_apos:
                val = ea + v0
                if v1 < INF_LOCAL:
                    alt = ea1 + v1
                    if alt < val:
                        val = alt
                if val > best_f:
                    best_f = val
    else:
        for x in range(1, q * m):
            a, b = divmod(x, q)
            t_cap, _ = divmod(S - b, q)
            t_max = min(a, t_cap)
            val = min(ell[a - t] + ell[b + t * q] for t in range(t_max + 1))
            if val > best_f:
                best_f = val
    delta = 1 + S - q
    fc_m_lt = max(ell[1:m])
    tri_lb = fc_m_lt + c * len(U) - c_triangular_deficit(c, delta)
    sharp_lb = fc_m_lt + c * len(U) - L[delta]
    return {
        "ok": pp_ok and max_ok and dual_ok and best_f >= sharp_lb >= tri_lb,
        "pp_ok": pp_ok,
        "max_ok": max_ok,
        "dual_ok": dual_ok,
        "fc_qm": best_f,
        "tri_lb": tri_lb,
        "sharp_lb": sharp_lb,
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


def main(argv):
    if len(argv) != 1:
        print(f"ERROR: unexpected arguments: {argv[1:]}", file=sys.stderr)
        sys.exit(2)

    ast_tuple = run_ast_audit(__file__)
    ast_clean = (sum(ast_tuple) == 0)

    id_ok, id_count = verify_c_min_sum_identity(30, 6)

    # Full DP + multi-branch exactness checks (all prime powers q >= 2)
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

    # Endpoint q = (c * sigma*(m) + 1) / 2 checks for Theorem 1(3)
    endpoint_cases = [
        (2, 3, 5, 3, 3),
        (4, 5, 13, 4, 8),
        (2, 19, 29, 14, 15),
    ]
    ep_ok = True
    ep_summary = []
    for m, c, q, exp_lb, exp_fc in endpoint_cases:
        res = verify_multibranch_and_duality(m, c, q)
        U, S, ell, L = compute_ell_and_L_c(m, c)
        tri = c_triangular_deficit(c, q)
        lb = res["fc_m"] + res["c_two_w"] - tri
        if (
            not res["ok"]
            or (2 * q != S + 1)
            or lb != exp_lb
            or res["fc_qm"] != exp_fc
        ):
            ep_ok = False
        ep_summary.append((m, c, q, lb, res["fc_qm"]))

    # Primorial c-bounded ceiling / rescue table (formula-based for large qm)
    # tuple: (m, c, q, exp_delta, exp_fc, check_maximal)
    table_cases = [
        (6, 2, 25, 0, 10, True),
        (6, 2, 23, 2, 8, False),
        (6, 3, 37, 0, 14, True),
        (12, 2, 41, 0, 11, True),
        (12, 3, 61, 0, 15, True),
        (30, 2, 139, 6, 16, True),
        (30, 3, 211, 6, 24, True),
        (210, 2, 1153, 0, 37, True),
        (210, 3, 1723, 6, 49, True),
        (210, 4, 2297, 8, 63, True),
        (2310, 2, 13807, 18, 62, True),
        (2310, 3, 20731, 6, 97, True),
        (2310, 4, 27647, 2, 131, True),
        (30030, 2, 193513, 24, 126, True),
        (30030, 3, 290249, 56, 183, True),
        (30030, 4, 387071, 2, 260, True),
    ]
    table_ok = True
    table_results = {}
    for m, c, q, exp_delta, exp_fc, chk_max in table_cases:
        res = verify_formula_only(m, c, q, check_maximal=chk_max)
        table_results[f"{m}_{c}_{q}"] = res
        exp_tri = 182 if (m, c) == (30030, 3) else exp_fc
        if (
            not res["ok"]
            or res["delta"] != exp_delta
            or res["fc_qm"] != exp_fc
            or res["sharp_lb"] != exp_fc
            or res["tri_lb"] != exp_tri
        ):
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

    # NC4: q=1 fails Theorem 2 because U(qm)=U(m) is not a disjoint union
    _, S42, ell42_c1, _ = compute_ell_and_L_c(42, 1)
    rhs_42 = min(ell42_c1[12 - t] + ell42_c1[t] for t in range(min(12, S42) + 1))
    _, S14, ell14_c2, _ = compute_ell_and_L_c(14, 2)
    rhs_14 = min(ell14_c2[6 - t] + ell14_c2[t] for t in range(min(6, S14) + 1))
    nc4_ok = (ell42_c1[12] == 3 and rhs_42 == 2 and ell14_c2[6] == 4 and rhs_14 == 3)

    # Settled open-question witness: (m, c, q) = (12, 2, 37), Delta_c = 4
    U12, S12, ell12_c2, L12_c2 = compute_ell_and_L_c(12, 2)
    delta_oq = 1 + S12 - 37
    tri_oq = c_triangular_deficit(2, delta_oq)
    eq4_lb_oq = max(ell12_c2[1:13]) + 2 * len(U12) - tri_oq
    _, _, ell444_c2, _ = compute_ell_and_L_c(444, 2)
    f444_c2 = max(ell444_c2[1:445])
    oq_ok = (delta_oq == 4 and L12_c2[delta_oq] == 2 and tri_oq == 3 and eq4_lb_oq == 8 and f444_c2 == 9)

    neg_ok = nc1_not_1up and nc2_ok and nc3_ok and nc4_ok and oq_ok

    overall = ast_clean and id_ok and full_ok and ep_ok and table_ok and neg_ok
    status = "PASS" if overall else "FAIL"
    print(
        f"C_UNITARY_MULTIBRANCH_{status} "
        f"ast={ast_tuple} "
        f"id_checks={id_count} "
        f"full_cases={len(full_cases)} "
        f"endpoint_cases={ep_summary} "
        f"table_cases={len(table_cases)} "
        f"nc1={nc1_not_1up} "
        f"nc2_val={nc2_noncoprime_val} "
        f"nc3_2b={two_branch_45}_true={true_45} "
        f"nc4_q1={(ell42_c1[12], rhs_42, ell14_c2[6], rhs_14)} "
        f"oq_m12_q37={(L12_c2[delta_oq], tri_oq, eq4_lb_oq, f444_c2)} "
        f"m210_c3_f3={table_results['210_3_1723']['fc_qm']} "
        f"m210_c4_f4={table_results['210_4_2297']['fc_qm']} "
        f"m2310_c234={(table_results['2310_2_13807']['fc_qm'], table_results['2310_3_20731']['fc_qm'], table_results['2310_4_27647']['fc_qm'])} "
        f"m30030_c234={(table_results['30030_2_193513']['fc_qm'], table_results['30030_3_290249']['fc_qm'], table_results['30030_4_387071']['fc_qm'])} "
        f"m30030_c3_L56={table_results['30030_3_290249']['L_delta']}"
    )
    sys.exit(0 if overall else 1)


if __name__ == "__main__":
    main(sys.argv)
