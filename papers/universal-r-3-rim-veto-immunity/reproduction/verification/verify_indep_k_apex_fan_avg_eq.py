"""Exact rational verifier for independent k-apex Fan hub clusters F^{ind}_{k,m} = \\bar{K_k} + P_r under avg-EQ."""

import ast
from fractions import Fraction
import itertools
from pathlib import Path


def ast_audit(path_str):
    src = Path(path_str).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = 0
    asserts = 0
    divs = 0
    evals = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                evals += 1
    return floats, asserts, divs, evals


def v_node(n_total, deg, size_s):
    return (n_total + 1) * deg - (size_s - 1)


def payoffs(adj, n_total, subset):
    s_set = set(subset)
    sz = len(subset)
    deg = {i: sum(1 for j in adj[i] if j in s_set) for i in subset}
    raw = {i: v_node(n_total, deg[i], sz) for i in subset}
    out = {}
    for i in subset:
        tot = raw[i] + sum(raw[j] for j in adj[i] if j in s_set)
        out[i] = tot * Fraction(1, deg[i] + 1)
    return out


def is_connected(adj, subset):
    if not subset:
        return False
    s_set = set(subset)
    vis = {subset[0]}
    stack = [subset[0]]
    while stack:
        cur = stack.pop()
        for nxt in adj[cur]:
            if nxt in s_set and nxt not in vis:
                vis.add(nxt)
                stack.append(nxt)
    return len(vis) == len(s_set)


def check_sc(adj, n_total, part):
    u_pi = {}
    for block in part:
        u_pi.update(payoffs(adj, n_total, block))
    verts = list(range(n_total))
    blockers = []
    for sz in range(2, n_total + 1):
        for comb in itertools.combinations(verts, sz):
            if not is_connected(adj, comb):
                continue
            u_s = payoffs(adj, n_total, comb)
            if all(u_s[i] >= u_pi[i] for i in comb) and any(u_s[i] > u_pi[i] for i in comb):
                blockers.append(comb)
    return blockers


def build_indep_k_fan(k, r, p_list):
    m = k + r
    n_total = m + sum(p_list)
    adj = {i: [] for i in range(n_total)}
    for i in range(k, m - 1):
        adj[i].append(i + 1)
        adj[i + 1].append(i)
    for a in range(k):
        for b in range(k, m):
            adj[a].append(b)
            adj[b].append(a)
    idx = m
    for h in range(m):
        for _ in range(p_list[h]):
            adj[h].append(idx)
            adj[idx].append(h)
            idx += 1
    return adj, n_total


def verify_all():
    fl, asrt, dv, ev = ast_audit(__file__)
    if (fl, asrt, dv, ev) != (0, 0, 0, 0):
        raise ValueError(f"AST audit failed: {(fl, asrt, dv, ev)}")

    grid_checks = 0

    # 1. Naked-core identities for F^{ind}_{k,m} = \bar{K_k} + P_r (k >= 2, r >= 2)
    for ell in range(1, 4):
        for k in range(2, 11):
            for r in range(2, 26):
                m = k + r
                n_total = (ell + 1) * m

                ua_m = (
                    v_node(n_total, r + 1, 2 * m)
                    + 2 * v_node(n_total, k + 2, 2 * m)
                    + (r - 2) * v_node(n_total, k + 3, 2 * m)
                    + v_node(n_total, 1, 2 * m)
                ) * Fraction(1, r + 2)
                ua_c = (
                    v_node(n_total, r, m)
                    + 2 * v_node(n_total, k + 1, m)
                    + (r - 2) * v_node(n_total, k + 2, m)
                ) * Fraction(1, r + 1)
                lhs_a = (r + 1) * (r + 2) * (ua_m - ua_c)
                rhs_a = (n_total + 1) * (r * r - k * r + 4) - (r + 1) * (r + 2) * m
                if lhs_a != rhs_a:
                    raise ValueError(f"Apex gap mismatch at ell={ell}, k={k}, r={r}")
                grid_checks += 1

                nb_m = k + 2 if r == 2 else k + 3
                nb_c = k + 1 if r == 2 else k + 2
                ue_m = (
                    v_node(n_total, k + 2, 2 * m)
                    + k * v_node(n_total, r + 1, 2 * m)
                    + v_node(n_total, nb_m, 2 * m)
                    + v_node(n_total, 1, 2 * m)
                ) * Fraction(1, k + 3)
                ue_c = (
                    v_node(n_total, k + 1, m)
                    + k * v_node(n_total, r, m)
                    + v_node(n_total, nb_c, m)
                ) * Fraction(1, k + 2)
                lhs_e = (k + 2) * (k + 3) * (ue_m - ue_c)
                d_e = (k * k + k + 4) if r == 2 else (k * k + 3 * k + 3 - k * r)
                rhs_e = (n_total + 1) * d_e - (k + 2) * (k + 3) * m
                if lhs_e != rhs_e:
                    raise ValueError(f"Endpoint rim gap mismatch at ell={ell}, k={k}, r={r}")
                grid_checks += 1

                if r >= 3:
                    if r == 3:
                        ui_m = (
                            v_node(n_total, k + 3, 2 * m)
                            + k * v_node(n_total, r + 1, 2 * m)
                            + 2 * v_node(n_total, k + 2, 2 * m)
                            + v_node(n_total, 1, 2 * m)
                        ) * Fraction(1, k + 4)
                        ui_c = (
                            v_node(n_total, k + 2, m)
                            + k * v_node(n_total, r, m)
                            + 2 * v_node(n_total, k + 1, m)
                        ) * Fraction(1, k + 3)
                        d_i = k * k - k * r + 4 * k + 8
                    else:
                        ui_m = (
                            v_node(n_total, k + 3, 2 * m)
                            + k * v_node(n_total, r + 1, 2 * m)
                            + v_node(n_total, k + 2, 2 * m)
                            + v_node(n_total, k + 3, 2 * m)
                            + v_node(n_total, 1, 2 * m)
                        ) * Fraction(1, k + 4)
                        ui_c = (
                            v_node(n_total, k + 2, m)
                            + k * v_node(n_total, r, m)
                            + v_node(n_total, k + 1, m)
                            + v_node(n_total, k + 2, m)
                        ) * Fraction(1, k + 3)
                        d_i = k * k - k * r + 4 * k + 7
                    lhs_i = (k + 3) * (k + 4) * (ui_m - ui_c)
                    rhs_i = (n_total + 1) * d_i - (k + 3) * (k + 4) * m
                    if lhs_i != rhs_i:
                        raise ValueError(f"Near-end rim gap mismatch at ell={ell}, k={k}, r={r}")
                    grid_checks += 1

                if r >= 5:
                    ud_m = (
                        v_node(n_total, k + 3, 2 * m)
                        + k * v_node(n_total, r + 1, 2 * m)
                        + 2 * v_node(n_total, k + 3, 2 * m)
                        + v_node(n_total, 1, 2 * m)
                    ) * Fraction(1, k + 4)
                    ud_c = (
                        v_node(n_total, k + 2, m)
                        + k * v_node(n_total, r, m)
                        + 2 * v_node(n_total, k + 2, m)
                    ) * Fraction(1, k + 3)
                    lhs_d = (k + 3) * (k + 4) * (ud_m - ud_c)
                    rhs_d = (n_total + 1) * (k * k - k * r + 4 * k + 6) - (k + 3) * (k + 4) * m
                    if lhs_d != rhs_d:
                        raise ValueError(f"Deep rim gap mismatch at ell={ell}, k={k}, r={r}")
                    grid_checks += 1

    # 2. Exact upper apex boundary (r=2k+1 vs r=2k+2 vs r=2k+3) & r=2,3,4 rim-veto transitions
    for k in range(2, 16):
        r1 = 2 * k + 1
        m1 = k + r1
        val1 = (2 * m1 + 1) * (r1 * r1 - k * r1 + 4) - (r1 + 1) * (r1 + 2) * m1
        if val1 != -10 * k * k + 11 * k + 9 or val1 >= 0:
            raise ValueError(f"r=2k+1 apex check failed at k={k}")

        r2 = 2 * k + 2
        m2 = k + r2
        val2 = (2 * m2 + 1) * (r2 * r2 - k * r2 + 4) - (r2 + 1) * (r2 + 2) * m2
        if val2 != -2 * (2 * k * k - 7 * k - 8):
            raise ValueError(f"r=2k+2 apex polynomial mismatch at k={k}")
        if (k <= 4 and val2 <= 0) or (k >= 5 and val2 >= 0):
            raise ValueError(f"r=2k+2 sign mismatch at k={k}")

        r3 = 2 * k + 3
        m3 = k + r3
        val3 = (2 * m3 + 1) * (r3 * r3 - k * r3 + 4) - (r3 + 1) * (r3 + 2) * m3
        if val3 != 2 * k * k + 27 * k + 31 or val3 <= 0:
            raise ValueError(f"r=2k+3 apex check failed at k={k}")

        # r=2 endpoint veto and r=3 near-endpoint veto
        m_r2 = k + 2
        ge_r2 = (2 * m_r2 + 1) * (k * k + k + 4) - (k + 2) * (k + 3) * m_r2
        if ge_r2 <= 0:
            raise ValueError(f"r=2 endpoint veto failed at k={k}")

        m_r3 = k + 3
        gi_r3 = (2 * m_r3 + 1) * (k * k + k + 8) - (k + 3) * (k + 4) * m_r3
        if gi_r3 != k * k * k - k * k - 10 * k + 20 or gi_r3 <= 0:
            raise ValueError(f"r=3 near-end veto failed at k={k}")

        # r=4 near-end transition at k=6
        m_r4 = k + 4
        gi_r4 = (2 * m_r4 + 1) * (k * k + 7) - (k + 3) * (k + 4) * m_r4
        if (k <= 5 and gi_r4 >= 0) or (k >= 6 and gi_r4 <= 0):
            raise ValueError(f"r=4 near-end transition failed at k={k}")
        grid_checks += 6

    # 3. Heavy-rim local-star 3-tier slope & gap identities
    for k in range(2, 9):
        for r in range(2, 17):
            m = k + r
            for pv in range(1, 16):
                n_total = pv + 2 * m - 1

                # 3a. Endpoint rim (r >= 2)
                kh_e = pv + k + 2
                nb_m = k + 2 if r == 2 else k + 3
                ue_m = (
                    v_node(n_total, pv + k + 1, n_total)
                    + k * v_node(n_total, r + 1, n_total)
                    + v_node(n_total, nb_m, n_total)
                    + pv * v_node(n_total, 1, n_total)
                ) * Fraction(1, kh_e)
                ue_h = (
                    v_node(n_total, pv + k + 1, kh_e)
                    + k * v_node(n_total, 2, kh_e)
                    + v_node(n_total, k + 1, kh_e)
                    + pv * v_node(n_total, 1, kh_e)
                ) * Fraction(1, kh_e)
                gap_e = kh_e * (ue_m - ue_h)
                if r == 2:
                    exp_e = (k + 1) * (k + 2)
                else:
                    exp_e = (pv + 2 * k + 2 * r) * (k * r - k + 2) - (pv + k + 2) * (k + 2 * r - 3)
                if gap_e != exp_e or gap_e <= 0:
                    raise ValueError(f"Heavy endpoint rim failed at k={k}, r={r}, pv={pv}")
                grid_checks += 1

                # 3b. Near-endpoint interior rim (r >= 3)
                if r >= 3:
                    kh_i = pv + k + 3
                    nb2_m = k + 2 if r == 3 else k + 3
                    ui_m = (
                        v_node(n_total, pv + k + 2, n_total)
                        + k * v_node(n_total, r + 1, n_total)
                        + v_node(n_total, k + 2, n_total)
                        + v_node(n_total, nb2_m, n_total)
                        + pv * v_node(n_total, 1, n_total)
                    ) * Fraction(1, kh_i)
                    ui_h = (
                        v_node(n_total, pv + k + 2, kh_i)
                        + k * v_node(n_total, 3, kh_i)
                        + 2 * v_node(n_total, k + 1, kh_i)
                        + pv * v_node(n_total, 1, kh_i)
                    ) * Fraction(1, kh_i)
                    gap_i = kh_i * (ui_m - ui_h)
                    if r == 3:
                        exp_i = (k + 2) * (k + 3)
                    else:
                        exp_i = (pv + 2 * k + 2 * r) * (k * r - 2 * k + 3) - (pv + k + 3) * (k + 2 * r - 4)
                    if gap_i != exp_i or gap_i <= 0:
                        raise ValueError(f"Heavy near-end rim failed at k={k}, r={r}, pv={pv}")
                    grid_checks += 1

                # 3c. Deep interior rim (r >= 5)
                if r >= 5:
                    kh_d = pv + k + 3
                    ud_m = (
                        v_node(n_total, pv + k + 2, n_total)
                        + k * v_node(n_total, r + 1, n_total)
                        + 2 * v_node(n_total, k + 3, n_total)
                        + pv * v_node(n_total, 1, n_total)
                    ) * Fraction(1, kh_d)
                    ud_h = (
                        v_node(n_total, pv + k + 2, kh_d)
                        + k * v_node(n_total, 3, kh_d)
                        + 2 * v_node(n_total, k + 1, kh_d)
                        + pv * v_node(n_total, 1, kh_d)
                    ) * Fraction(1, kh_d)
                    gap_d = kh_d * (ud_m - ud_h)
                    exp_d = (pv + 2 * k + 2 * r) * (k * r - 2 * k + 4) - (pv + k + 3) * (k + 2 * r - 4)
                    if gap_d != exp_d or gap_d <= 0:
                        raise ValueError(f"Heavy deep rim failed at k={k}, r={r}, pv={pv}")
                    grid_checks += 1

    # 4. Heavy-apex local-star unconditional immunity (k >= 2, r >= 2)
    for k in range(2, 9):
        for r in range(2, 16):
            m = k + r
            for pa in range(1, 16):
                n_total = pa + 2 * m - 1
                kh_a = pa + r + 1
                ua_m = (
                    v_node(n_total, pa + r, n_total)
                    + 2 * v_node(n_total, k + 2, n_total)
                    + (r - 2) * v_node(n_total, k + 3, n_total)
                    + pa * v_node(n_total, 1, n_total)
                ) * Fraction(1, kh_a)
                ua_h = (
                    v_node(n_total, pa + r, kh_a)
                    + 2 * v_node(n_total, 2, kh_a)
                    + (r - 2) * v_node(n_total, 3, kh_a)
                    + pa * v_node(n_total, 1, kh_a)
                ) * Fraction(1, kh_a)
                gap_a = kh_a * (ua_m - ua_h)
                exp_a = (pa + 2 * k + 2 * r) * (k * r) - (pa + r + 1) * (2 * k + r - 2)
                if gap_a != exp_a or gap_a <= 0:
                    raise ValueError(f"Heavy apex failed at k={k}, r={r}, pa={pa}")
                grid_checks += 1

    # 5. Exhaustive connected-coalition SC(G) instances (10 instances)
    instance_checks = 0
    for k, r, expect_collapse in [(2, 2, False), (2, 3, False), (2, 4, True), (3, 2, False), (3, 3, False)]:
        m = k + r
        adj, n_total = build_indep_k_fan(k, r, [1] * m)
        b_grand = check_sc(adj, n_total, [list(range(n_total))])
        naked_part = [list(range(m))] + [[i] for i in range(m, n_total)]
        b_naked = check_sc(adj, n_total, naked_part)
        if expect_collapse:
            if b_grand != [tuple(range(m))] or b_naked != []:
                raise ValueError(f"Expected collapse failed at k={k}, r={r}")
        else:
            if b_grand != [] or b_naked != []:
                raise ValueError(f"Expected stability failed at k={k}, r={r}")
        instance_checks += 2

    print(f"GRID_CHECKS={grid_checks}")
    print(f"INSTANCE_CHECKS={instance_checks}")
    print("STATUS=PASS_ALL")


if __name__ == "__main__":
    verify_all()
