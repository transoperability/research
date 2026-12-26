"""Exact rational verifier for multi-apex Wheel W^(k,r) and Fan F^(k,r) hub clusters under avg-EQ."""

import ast
from fractions import Fraction
import itertools
from pathlib import Path
import sys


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
    k = len(subset)
    deg = {i: sum(1 for j in adj[i] if j in s_set) for i in subset}
    raw = {i: v_node(n_total, deg[i], k) for i in subset}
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


def build_multi_hub(k_apex, r_rim, is_wheel, branch_lengths):
    m = k_apex + r_rim
    n_total = m + sum(branch_lengths)
    adj = {i: [] for i in range(n_total)}
    for i in range(k_apex):
        for j in range(i + 1, k_apex):
            adj[i].append(j)
            adj[j].append(i)
    for a in range(k_apex):
        for c in range(k_apex, m):
            adj[a].append(c)
            adj[c].append(a)
    for idx_r in range(r_rim):
        u = k_apex + idx_r
        if idx_r < r_rim - 1:
            v = k_apex + idx_r + 1
            adj[u].append(v)
            adj[v].append(u)
        elif is_wheel and r_rim >= 3:
            v = k_apex
            adj[u].append(v)
            adj[v].append(u)
    idx = m
    for h in range(m):
        for _ in range(branch_lengths[h]):
            adj[h].append(idx)
            adj[idx].append(h)
            idx += 1
    return adj, n_total, m


def build_all_ps(k_apex, r_rim, is_wheel, s_len):
    m = k_apex + r_rim
    n_total = (s_len + 1) * m
    adj = {i: [] for i in range(n_total)}
    for i in range(k_apex):
        for j in range(i + 1, k_apex):
            adj[i].append(j)
            adj[j].append(i)
    for a in range(k_apex):
        for c in range(k_apex, m):
            adj[a].append(c)
            adj[c].append(a)
    for idx_r in range(r_rim):
        u = k_apex + idx_r
        if idx_r < r_rim - 1:
            v = k_apex + idx_r + 1
            adj[u].append(v)
            adj[v].append(u)
        elif is_wheel and r_rim >= 3:
            v = k_apex
            adj[u].append(v)
            adj[v].append(u)
    idx = m
    for h in range(m):
        prev = h
        for _ in range(s_len):
            adj[prev].append(idx)
            adj[idx].append(prev)
            prev = idx
            idx += 1
    return adj, n_total, m


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    tamper_neg = "--negative" in argv

    floats, asserts, divs, evals = ast_audit(__file__)
    if (floats, asserts, divs, evals) != (0, 0, 0, 0):
        print("AST_FAIL", floats, asserts, divs, evals)
        return 1

    grid_checks = 0
    fan_rim_checks = 0
    neg_controls = 0

    # 1. Naked-core closed-form verification on W^(k,r) and F^(k,r)
    for k in range(1, 7):
        for r in range(2, 16):
            m = k + r
            for s_len in range(1, 4):
                # Fan F^(k,r)
                adj_f, n_tot, _ = build_all_ps(k, r, False, s_len)
                core = list(range(m))
                m_core = [i for i in range(n_tot) if i < m or any(j < m for j in adj_f[i])]
                u_f = payoffs(adj_f, n_tot, core)
                u_mf = payoffs(adj_f, n_tot, m_core)
                lhs_af = m * (m + 1) * (u_mf[0] - u_f[0])
                rhs_af = (r * r - r + 2 * k + 2) * n_tot - (
                    (k + r) ** 3 + k * k + 2 * k * r + r - 2 * k - 2
                )
                if lhs_af != rhs_af:
                    print("FAIL_FAN_NAKED_APEX", k, r, s_len, lhs_af, rhs_af)
                    return 1
                grid_checks += 1

                # Fan rim closed-form and unconditional negativity at N = 2m (s_len == 1)
                if s_len == 1:
                    for pos in range(r):
                        c = k + pos
                        if r == 2:
                            lhs_cf = (k + 2) * (k + 3) * (u_mf[c] - u_f[c])
                            rhs_cf = -(k ** 3) - 3 * k * k + 2 * k + 8
                        elif pos == 0 or pos == r - 1:
                            lhs_cf = (k + 2) * (k + 3) * (u_mf[c] - u_f[c])
                            rhs_cf = (2 * m + 1) * (-k * r + 4 * k + 3) - m * (k + 2) * (k + 3)
                        else:
                            eps = (1 if pos == 1 else 0) + (1 if pos == r - 2 else 0)
                            lhs_cf = (k + 3) * (k + 4) * (u_mf[c] - u_f[c])
                            rhs_cf = (2 * m + 1) * (-k * r + 5 * k + 6 + eps) - m * (k + 3) * (k + 4)
                        if lhs_cf != rhs_cf:
                            print("FAIL_FAN_NAKED_RIM", k, r, pos, lhs_cf, rhs_cf)
                            return 1
                        if k >= 2 and u_mf[c] >= u_f[c]:
                            print("FAIL_FAN_RIM_SIGN", k, r, pos, lhs_af, lhs_cf)
                            return 1
                        fan_rim_checks += 1

                if r >= 3:
                    # Wheel W^(k,r)
                    adj_w, n_tot_w, _ = build_all_ps(k, r, True, s_len)
                    u_w = payoffs(adj_w, n_tot_w, core)
                    u_mw = payoffs(adj_w, n_tot_w, m_core)
                    lhs_aw = m * (m + 1) * (u_mw[0] - u_w[0])
                    rhs_aw = (r * r - r + 2 * k) * n_tot_w - (
                        (k + r) ** 3 + k * k + 2 * k * r + r - 2 * k
                    )
                    if lhs_aw != rhs_aw:
                        print("FAIL_WHEEL_NAKED_APEX", k, r, s_len, lhs_aw, rhs_aw)
                        return 1
                    lhs_cw = (k + 3) * (k + 4) * (u_mw[k] - u_w[k])
                    rhs_cw = (5 * k + 6 - k * r) * n_tot_w - (
                        k ** 3 + k * k * r + 7 * k * k + 8 * k * r + 7 * k + 12 * r - 6
                    )
                    if lhs_cw != rhs_cw:
                        print("FAIL_WHEEL_NAKED_RIM", k, r, s_len, lhs_cw, rhs_cw)
                        return 1
                    if s_len == 1 and lhs_aw < 0 and lhs_cw >= 0:
                        print("FAIL_RIM_SIGN", k, r, lhs_aw, lhs_cw)
                        return 1
                    grid_checks += 2

    # 1b. Exact Fan naked-core revival upper bounds r_F*(k) for k = 1..8
    expected_rf = {1: None, 2: 5, 3: 7, 4: 10, 5: 12, 6: 15, 7: 17, 8: 20}
    rf_star_checks = 0
    for k, exp_max in expected_rf.items():
        negs = []
        for r in range(2, 40):
            pw = r ** 3 - (k + 2) * r * r - (3 * k * k + 1) * r - k ** 3 + 3 * k * k + 2 * k
            pf = pw + 4 * k + 4 * r + 2
            if pf < 0:
                negs.append(r)
        if exp_max is None:
            if negs:
                print("FAIL_RF_STAR", k, negs, exp_max)
                return 1
        else:
            if negs != list(range(2, exp_max + 1)):
                print("FAIL_RF_STAR", k, negs, exp_max)
                return 1
        rf_star_checks += 1

    # 2. Heavy-rim and heavy-apex local-star exact laws
    for k in range(1, 7):
        for r in range(2, 11):
            m = k + r
            for pv in (1, 2, 5, 10, 35, 80):
                # Fan endpoint v0 = k
                bl_f = [1] * m
                bl_f[k] = pv
                adj_f, n_tot, _ = build_multi_hub(k, r, False, bl_f)
                grand = list(range(n_tot))
                h_v0 = [k] + [j for j in adj_f[k]]
                u_gf = payoffs(adj_f, n_tot, grand)
                u_hf = payoffs(adj_f, n_tot, h_v0)
                lhs_f = (pv + k + 2) * (u_gf[k] - u_hf[k])
                if r == 2:
                    rhs_f = (k + 1) * (k + 2)
                else:
                    const_shift = 7 if tamper_neg else 6
                    rhs_f = ((k - 2) * (r - 2) + 1) * pv + (
                        2 * k * k * r - 3 * k * k + 2 * k * r * r - 4 * k * r + 5 * k + const_shift
                    )
                if lhs_f != rhs_f:
                    print("FAIL_FAN_LOCAL_STAR", k, r, pv, lhs_f, rhs_f)
                    return 1
                if k >= 2 and lhs_f <= 0:
                    print("FAIL_FAN_IMMUNITY", k, r, pv, lhs_f)
                    return 1
                grid_checks += 1

                if r >= 3:
                    # Wheel rim v0 = k
                    adj_w, n_tot_w, _ = build_multi_hub(k, r, True, bl_f)
                    grand_w = list(range(n_tot_w))
                    h_v0_w = [k] + [j for j in adj_w[k]]
                    u_gw = payoffs(adj_w, n_tot_w, grand_w)
                    u_hw = payoffs(adj_w, n_tot_w, h_v0_w)
                    lhs_w = (pv + k + 3) * (u_gw[k] - u_hw[k])
                    if r == 3:
                        rhs_w = (k + 2) * (k + 3)
                    else:
                        rhs_w = ((k - 2) * (r - 3) + 2) * pv + (
                            2 * k * k * r - 5 * k * k + 2 * k * r * r - 6 * k * r + 9 * k + 2 * r + 12
                        )
                    if lhs_w != rhs_w:
                        print("FAIL_WHEEL_LOCAL_STAR", k, r, pv, lhs_w, rhs_w)
                        return 1
                    if k >= 2 and lhs_w <= 0:
                        print("FAIL_WHEEL_IMMUNITY", k, r, pv, lhs_w)
                        return 1
                    grid_checks += 1

                    # Heavy-apex a0 = 0 in W^(k,r)
                    bl_a = [1] * m
                    bl_a[0] = pv
                    adj_wa, n_tot_wa, _ = build_multi_hub(k, r, True, bl_a)
                    grand_wa = list(range(n_tot_wa))
                    h_a0_w = [0] + [j for j in adj_wa[0]]
                    u_gwa = payoffs(adj_wa, n_tot_wa, grand_wa)
                    u_hwa = payoffs(adj_wa, n_tot_wa, h_a0_w)
                    lhs_wa = (m + pv) * (u_gwa[0] - u_hwa[0])
                    rhs_wa = m * (m - 1)
                    if lhs_wa != rhs_wa:
                        print("FAIL_HEAVY_APEX", k, r, pv, lhs_wa, rhs_wa)
                        return 1
                    grid_checks += 1

    # 2b. Interior Fan rim hubs (with eps endpoint rim neighbors)
    interior_fan_checks = 0
    for k in range(1, 7):
        for r in range(3, 10):
            m = k + r
            for pos in range(1, r - 1):
                eps = (1 if pos == 1 else 0) + (1 if pos == r - 2 else 0)
                for pv in (1, 2, 7, 30):
                    bl_fi = [1] * m
                    bl_fi[k + pos] = pv
                    adj_fi, n_tot_fi, _ = build_multi_hub(k, r, False, bl_fi)
                    grand_fi = list(range(n_tot_fi))
                    h_fi = [k + pos] + [j for j in adj_fi[k + pos]]
                    u_gfi = payoffs(adj_fi, n_tot_fi, grand_fi)
                    u_hfi = payoffs(adj_fi, n_tot_fi, h_fi)
                    lhs_fi = (pv + k + 3) * (u_gfi[k + pos] - u_hfi[k + pos])
                    rhs_fi = ((k - 2) * (r - 3) + 2 - eps) * pv + (
                        2 * k * k * r
                        - 5 * k * k
                        + 2 * k * r * r
                        - 6 * k * r
                        + 9 * k
                        + 2 * r
                        + 12
                        - eps * (2 * k + 2 * r)
                    )
                    if lhs_fi != rhs_fi:
                        print("FAIL_FAN_INTERIOR_LOCAL_STAR", k, r, pos, eps, pv, lhs_fi, rhs_fi)
                        return 1
                    if r == 3 and rhs_fi != (k + 2) * (k + 3):
                        print("FAIL_FAN_R3_CONST", k, r, pv, rhs_fi)
                        return 1
                    if k >= 2 and lhs_fi <= 0:
                        print("FAIL_FAN_INTERIOR_IMMUNITY", k, r, pos, eps, pv, lhs_fi)
                        return 1
                    interior_fan_checks += 1
                    grid_checks += 1

    # 2c. Exact weak-blocking threshold check for W^(1,6) at pv = 75, 76, 77
    threshold_checks = 0
    for pv, expected_v0, expected_blocks in ((75, 1, False), (76, 0, True), (77, -1, True)):
        bl_t = [1] * 7
        bl_t[1] = pv
        adj_t, n_tot_t, _ = build_multi_hub(1, 6, True, bl_t)
        if n_tot_t != pv + 13:
            print("FAIL_W16_ORDER", pv, n_tot_t)
            return 1
        u_gt = payoffs(adj_t, n_tot_t, list(range(n_tot_t)))
        h_t = [1] + [j for j in adj_t[1]]
        u_ht = payoffs(adj_t, n_tot_t, h_t)
        v0_scaled = (pv + 4) * (u_gt[1] - u_ht[1])
        others_strict = all(u_ht[i] > u_gt[i] for i in h_t if i != 1)
        blocks = (u_ht[1] >= u_gt[1]) and others_strict
        if v0_scaled != expected_v0 or (not others_strict) or (blocks != expected_blocks):
            print("FAIL_W16_THRESHOLD", pv, v0_scaled, others_strict, blocks)
            return 1
        threshold_checks += 1

    # 3. Exhaustive connected-coalition SC(G) checks
    instance_checks = 0
    # 3a. W^(2,3) all-P1 (N=10): grand blocked by naked core; {core, singletons} in SC(G)
    adj, n_tot, m = build_multi_hub(2, 3, True, [1] * 5)
    b_grand = check_sc(adj, n_tot, [list(range(n_tot))])
    b_naked = check_sc(adj, n_tot, [list(range(m))] + [[i] for i in range(m, n_tot)])
    if len(b_grand) != 1 or b_grand[0] != (0, 1, 2, 3, 4) or len(b_naked) != 0:
        print("FAIL_SC_W23", b_grand, b_naked)
        return 1
    instance_checks += 1
    neg_controls += 1

    # 3b. W^(2,4) all-P1 (N=12): grand blocked by naked core; {core, singletons} in SC(G)
    adj, n_tot, m = build_multi_hub(2, 4, True, [1] * 6)
    b_grand = check_sc(adj, n_tot, [list(range(n_tot))])
    b_naked = check_sc(adj, n_tot, [list(range(m))] + [[i] for i in range(m, n_tot)])
    if len(b_grand) != 1 or b_grand[0] != (0, 1, 2, 3, 4, 5) or len(b_naked) != 0:
        print("FAIL_SC_W24", b_grand, b_naked)
        return 1
    instance_checks += 1
    neg_controls += 1

    # 3c. F^(2,2) all-P1 (N=8): grand blocked by naked core; {core, singletons} in SC(G)
    adj, n_tot, m = build_multi_hub(2, 2, False, [1] * 4)
    b_grand = check_sc(adj, n_tot, [list(range(n_tot))])
    b_naked = check_sc(adj, n_tot, [list(range(m))] + [[i] for i in range(m, n_tot)])
    if len(b_grand) != 1 or b_grand[0] != (0, 1, 2, 3) or len(b_naked) != 0:
        print("FAIL_SC_F22", b_grand, b_naked)
        return 1
    instance_checks += 1

    # 3d. F^(2,3) all-P1 (N=10): grand blocked by naked core; {core, singletons} in SC(G)
    adj, n_tot, m = build_multi_hub(2, 3, False, [1] * 5)
    b_grand = check_sc(adj, n_tot, [list(range(n_tot))])
    b_naked = check_sc(adj, n_tot, [list(range(m))] + [[i] for i in range(m, n_tot)])
    if len(b_grand) != 1 or b_grand[0] != (0, 1, 2, 3, 4) or len(b_naked) != 0:
        print("FAIL_SC_F23", b_grand, b_naked)
        return 1
    instance_checks += 1

    # 3e. W^(2,3) all-P2 (N=15): M_W + outer singletons in SC(G)
    adj, n_tot, m = build_all_ps(2, 3, True, 2)
    m_core = [i for i in range(n_tot) if i < m or any(j < m for j in adj[i])]
    m_set = set(m_core)
    b_mw = check_sc(adj, n_tot, [m_core] + [[i] for i in range(n_tot) if i not in m_set])
    if len(b_mw) != 0:
        print("FAIL_SC_W23_P2", b_mw)
        return 1
    instance_checks += 1

    # 3f. W^(2,3) heavy rim pv=4 (N=13): grand in SC(G)
    adj, n_tot, m = build_multi_hub(2, 3, True, [1, 1, 4, 1, 1])
    b_grand = check_sc(adj, n_tot, [list(range(n_tot))])
    if len(b_grand) != 0:
        print("FAIL_SC_W23_HEAVY_RIM", b_grand)
        return 1
    instance_checks += 1

    # 3g. W^(2,3) heavy apex pa=4 (N=13): grand in SC(G)
    adj, n_tot, m = build_multi_hub(2, 3, True, [4, 1, 1, 1, 1])
    b_grand = check_sc(adj, n_tot, [list(range(n_tot))])
    if len(b_grand) != 0:
        print("FAIL_SC_W23_HEAVY_APEX", b_grand)
        return 1
    instance_checks += 1

    print(
        f"MULTI_APEX_VERIFIED AST=0/0/0/0 GRID_CHECKS={grid_checks} "
        f"FAN_RIM_CHECKS={fan_rim_checks} R_F_STAR_CHECKS={rf_star_checks} "
        f"INTERIOR_FAN_CHECKS={interior_fan_checks} THRESHOLD_CHECKS={threshold_checks} "
        f"INSTANCE_CHECKS={instance_checks} NEG_CONTROLS={neg_controls} STATUS=PASS_ALL"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
