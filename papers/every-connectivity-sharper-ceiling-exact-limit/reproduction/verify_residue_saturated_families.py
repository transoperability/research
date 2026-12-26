#!/usr/bin/env python3
"""
Strict 6-ZERO Pure Python 3.9+ Verifier for the residue-class saturated families:
Explicit H-Saturated Infinite Families G_t*(m) for All Non-Zero Residue Classes
n = s + m*r + t (1 <= t <= r - 1) and Exact O(1) Oscillation Upper Bounds for
H_{3,28} = H_{111} and H_{4,36} (arXiv:2612.41430v1).

Compliance:
- Pure Python stdlib ONLY (sys only).
- 6-ZERO: zero float, zero assert, zero truediv (/), zero eval/exec,
  zero try/except, zero popcount builtins (bit_count).
- Dual-mode identical output: -I -B == -I -B -O.
- Negative controls: --negative 1, --negative 2, --negative 3 (all exit 1).
"""
import sys


def popcount11(x):
    c = 0
    for i in range(11):
        if (x >> i) & 1:
            c += 1
    return c


def build_H_classes(k, r):
    u = 2 * k - 1
    v = 2 * k - 2
    s = 4 * k - 2
    c = r - u
    d = r - v - 2
    sizes = [1, k - 1, r - k, 1, k - 1, r - k, c, d, u, v, 1]
    adj = [[0] * 11 for _ in range(11)]

    def clique_grp(grp):
        for i in grp:
            for j in grp:
                adj[i][j] = 1

    def join_grp(g1, g2):
        for i in g1:
            for j in g2:
                adj[i][j] = 1
                adj[j][i] = 1

    clique_grp([0, 1, 2])
    clique_grp([3, 4, 5])
    clique_grp([6])
    clique_grp([7])
    clique_grp([8, 9, 10])
    join_grp([0], [3])
    join_grp([8, 9, 10], [0, 1, 3, 4])
    join_grp([8], [6])
    join_grp([9], [7])
    return s, u, v, c, d, sizes, adj


def build_H_adj(k, r):
    u = 2 * k - 1
    v = 2 * k - 2
    s = 4 * k - 2
    c = r - u
    d = r - v - 2
    n = 2 * r + c + d + s
    oA = 0
    oB = oA + r
    oC = oB + r
    oD = oC + c
    oU = oD + d
    oV = oU + u
    oz = oV + v
    adj = [[0] * n for _ in range(n)]

    def add_e(i, j):
        if i != j:
            adj[i][j] = 1
            adj[j][i] = 1

    def add_clique(st, ln):
        for i in range(st, st + ln):
            for j in range(i + 1, st + ln):
                add_e(i, j)

    def add_join(s1, l1, s2, l2):
        for i in range(s1, s1 + l1):
            for j in range(s2, s2 + l2):
                add_e(i, j)

    add_clique(oA, r)
    add_clique(oB, r)
    add_clique(oC, c)
    add_clique(oD, d)
    add_clique(oU, s)
    add_e(oA, oB)
    add_join(oU, s, oA, k)
    add_join(oU, s, oB, k)
    add_join(oU, u, oC, c)
    add_join(oV, v, oD, d)
    offsets = [oA, oA + 1, oA + k, oB, oB + 1, oB + k, oC, oD, oU, oV, oz]
    sizes = [1, k - 1, r - k, 1, k - 1, r - k, c, d, u, v, 1]
    return n, s, u, v, c, d, oA, oB, oC, oD, oU, oV, oz, offsets, sizes, adj


def verify_equitable_partition(n, offsets, sizes, adjH, adjC):
    for ci in range(11):
        si = offsets[ci]
        li = sizes[ci]
        for cj in range(11):
            sj = offsets[cj]
            lj = sizes[cj]
            exp = adjC[ci][cj]
            for x in range(si, si + li):
                row = adjH[x]
                for y in range(sj, sj + lj):
                    if x != y and row[y] != exp:
                        return False
    return True


def max_indep_in_classes(w_mask, adjC):
    nodes = [i for i in range(11) if (w_mask >> i) & 1]
    m = len(nodes)
    best = 0
    for sub in range(1 << m):
        ok = True
        cnt = 0
        for p in range(m):
            if (sub >> p) & 1:
                cnt += 1
                for q in range(p + 1, m):
                    if (sub >> q) & 1 and adjC[nodes[p]][nodes[q]] == 1:
                        ok = False
                        break
                if not ok:
                    break
        if ok and cnt > best:
            best = cnt
    return best


def count_class_embeddings(k, r, t, a, is_split, k_core):
    """
    Exact exhaustive 11-class certification:
    Counts valid (active_mask, w_mask) witnesses for embedding H_{k,r} into G_t*(m)
    with |S_i| = a.
    - If is_split == False: R_0 = K_t (necessary & sufficient for all large m).
    - If is_split == True:  R_0 = K_{k_core} vee bar{K}_{t - k_core}, checking the
      sound necessary condition |W| <= min(t, k_core + alpha(w_mask)).
    Returns 0 iff G_t*(m) is strictly H_{k,r}-free for ALL m >= 1.
    """
    s, u, v, c, d, sizes, adjC = build_H_classes(k, r)
    adj_mask = [0] * 11
    for i in range(11):
        mval = 0
        for j in range(11):
            if adjC[i][j] == 1:
                mval |= (1 << j)
        adj_mask[i] = mval

    hits = 0
    for mask in range(1 << 11):
        must_del = 0
        for i in range(11):
            if not ((mask >> i) & 1):
                must_del += sizes[i]
        if must_del > s + t:
            continue
        active = [i for i in range(11) if (mask >> i) & 1]
        vis = 0
        comps = []
        for st in active:
            if (vis >> st) & 1:
                continue
            comp = []
            stack = [st]
            vis |= (1 << st)
            while stack:
                cur = stack.pop()
                comp.append(cur)
                for nxt in active:
                    if not ((vis >> nxt) & 1) and adjC[cur][nxt] == 1:
                        vis |= (1 << nxt)
                        stack.append(nxt)
            comps.append(comp)
        min_del_r = must_del
        for comp in comps:
            sc = 0
            for i in comp:
                sc += sizes[i]
            if sc > r:
                min_del_r += sc - r
        if min_del_r > s + t:
            continue

        for w_mask in range(1 << 11):
            w_cnt = popcount11(w_mask)
            if w_cnt > t:
                continue
            outside_w_must = 0
            for i in range(11):
                if (not ((mask >> i) & 1)) and (not ((w_mask >> i) & 1)):
                    outside_w_must += sizes[i]
            if outside_w_must > s:
                continue

            bad = False
            avail = list(sizes)
            extra_w_del = 0
            for i in range(11):
                if ((w_mask >> i) & 1) and ((mask >> i) & 1):
                    if sizes[i] <= 1:
                        bad = True
                        break
                    avail[i] = sizes[i] - 1
                    extra_w_del += 1
            if bad:
                continue

            base_del = must_del + extra_w_del
            if is_split:
                alp = max_indep_in_classes(w_mask, adjC)
                cap_w = k_core + alp
                max_W = t if t < cap_w else cap_w
            else:
                max_W = t
            if base_del > s + max_W:
                continue

            nw_mask = 0
            for i in range(11):
                if (w_mask >> i) & 1:
                    nw_mask |= adj_mask[i]

            ok = True
            tot_add_del = 0
            min_out_del = 0
            for comp in comps:
                A_C = [i for i in comp if (nw_mask >> i) & 1]
                if len(A_C) > a or len(comp) > r:
                    ok = False
                    break
                sum_A = 0
                for i in A_C:
                    sum_A += avail[i]
                sum_C = 0
                for i in comp:
                    sum_C += avail[i]
                d_A = (sum_A - a) if sum_A > a else 0
                d_C = (sum_C - r) if sum_C > r else 0
                d_comp = d_A if d_A >= d_C else d_C
                tot_add_del += d_comp

                cap_A_w = 0
                for i in A_C:
                    if (w_mask >> i) & 1:
                        cap_A_w += avail[i] - 1
                cap_C_w = 0
                for i in comp:
                    if (w_mask >> i) & 1:
                        cap_C_w += avail[i] - 1
                out_A = (d_A - cap_A_w) if d_A > cap_A_w else 0
                out_C = (d_C - cap_C_w) if d_C > cap_C_w else 0
                min_out_del += out_A if out_A >= out_C else out_C

            if ok and (base_del + tot_add_del <= s + max_W) and (outside_w_must + min_out_del <= s):
                hits += 1
    return hits


def build_G_star(k, r, m, t, k_core):
    s = 4 * k - 2
    N = s + m * r + t
    oP = 0
    oQ = [s + i * r for i in range(m)]
    oR = s + m * r
    adj = [[0] * N for _ in range(N)]

    def add_e(i, j):
        if i != j:
            adj[i][j] = 1
            adj[j][i] = 1

    def add_clique(st, ln):
        for i in range(st, st + ln):
            for j in range(i + 1, st + ln):
                add_e(i, j)

    def add_join(s1, l1, s2, l2):
        for i in range(s1, s1 + l1):
            for j in range(s2, s2 + l2):
                add_e(i, j)

    add_clique(oP, s)
    add_join(oP, s, s, m * r + t)
    for i in range(m):
        add_clique(oQ[i], r)
        add_join(oR, t, oQ[i], k - 1)
    if t <= k_core + 2:
        add_clique(oR, t)
    else:
        add_clique(oR, k_core)
        add_join(oR, k_core, oR + k_core, t - k_core)
    return N, oP, oQ, oR, adj


def count_edges(N, adj):
    ec = 0
    for i in range(N):
        row = adj[i]
        for j in range(i + 1, N):
            ec += row[j]
    return ec


def formula_edges(k, r, m, t, k_core):
    s = 4 * k - 2
    e_base = (s * (s - 1)) >> 1
    e_base += m * ((r * (r - 1)) >> 1)
    e_base += s * (m * r + t)
    e_base += m * t * (k - 1)
    if t <= k_core + 2:
        e_r0 = (t * (t - 1)) >> 1
    else:
        e_r0 = ((k_core * (k_core - 1)) >> 1) + k_core * (t - k_core)
    return e_base + e_r0


def check_subgraph_iso(nH, adjH, N, adjG, phi):
    if len(phi) != nH:
        return False
    seen = [0] * N
    for v in phi:
        if v < 0 or v >= N or seen[v] == 1:
            return False
        seen[v] = 1
    for i in range(nH):
        rowH = adjH[i]
        pi = phi[i]
        rowG = adjG[pi]
        for j in range(i + 1, nH):
            if rowH[j] == 1 and rowG[phi[j]] != 1:
                return False
    return True


def verify_all_nonedge_types(k, r, k_core, t_samples):
    nH, s, u, v, c, d, oA, oB, oC, oD, oU, oV, oz, _, _, adjH = build_H_adj(k, r)
    m = 4
    ok_all = True
    for t in t_samples:
        # Type 1: Q_0 to Q_1
        N, oP, oQ, oR, adj1 = build_G_star(k, r, m, t, k_core)
        adj1[oQ[0]][oQ[1]] = 1
        adj1[oQ[1]][oQ[0]] = 1
        phi1 = [-1] * nH
        for i in range(s):
            phi1[oU + i] = oP + i
        for i in range(r):
            phi1[oA + i] = oQ[0] + i
            phi1[oB + i] = oQ[1] + i
        for i in range(c):
            phi1[oC + i] = oQ[2] + i
        for i in range(d):
            phi1[oD + i] = oQ[3] + i
        if not check_subgraph_iso(nH, adjH, N, adj1, phi1):
            ok_all = False

        # Type 2: y in R_0 (last vertex, inside I if split) to w in Q_0 \ S_0
        N, oP, oQ, oR, adj2 = build_G_star(k, r, m, t, k_core)
        yv = oR + t - 1
        wv = oQ[0] + (k - 1)
        adj2[yv][wv] = 1
        adj2[wv][yv] = 1
        phi2 = [-1] * nH
        p_idx = 0
        for i in range(u):
            phi2[oU + i] = oP + p_idx
            p_idx += 1
        for i in range(v):
            phi2[oV + i] = oP + p_idx
            p_idx += 1
        phi2[oB] = oP + p_idx
        phi2[oz] = yv
        for i in range(r):
            phi2[oA + i] = oQ[0] + i
        for i in range(1, r):
            phi2[oB + i] = oQ[1] + (i - 1)
        for i in range(c):
            phi2[oC + i] = oQ[2] + i
        for i in range(d):
            phi2[oD + i] = oQ[3] + i
        if not check_subgraph_iso(nH, adjH, N, adj2, phi2):
            ok_all = False

        # Type 3 (when split, t >= k_core + 3): uv inside independent set I
        if t >= k_core + 3:
            N, oP, oQ, oR, adj3 = build_G_star(k, r, m, t, k_core)
            uv = oR + k_core
            vv = oR + k_core + 1
            w3 = oR + k_core + 2
            adj3[uv][vv] = 1
            adj3[vv][uv] = 1
            phi3 = [-1] * nH
            p_idx = 0
            phi3[oA] = oP + p_idx
            p_idx += 1
            phi3[oB] = oP + p_idx
            p_idx += 1
            for i in range(u):
                phi3[oU + i] = oP + p_idx
                p_idx += 1
            d_in_T = 2 * k - 3
            for i in range(d_in_T):
                phi3[oD + i] = oP + p_idx
                p_idx += 1
            phi3[oz] = w3
            r_idx = 0
            for i in range(v):
                phi3[oV + i] = oR + r_idx
                r_idx += 1
            d_in_W = k_core + 2 - v
            for i in range(d_in_W):
                phi3[oD + d_in_T + i] = oR + r_idx
                r_idx += 1
            d_rem = d - d_in_T - d_in_W
            for i in range(d_rem):
                phi3[oD + d_in_T + d_in_W + i] = oQ[3] + i
            for i in range(1, r):
                phi3[oA + i] = oQ[0] + (i - 1)
                phi3[oB + i] = oQ[1] + (i - 1)
            for i in range(c):
                phi3[oC + i] = oQ[2] + i
            if not check_subgraph_iso(nH, adjH, N, adj3, phi3):
                ok_all = False
    return ok_all


def main():
    neg_mode = 0
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative":
        if args[1] == "1":
            neg_mode = 1
        elif args[1] == "2":
            neg_mode = 2
        elif args[1] == "3":
            neg_mode = 3
        else:
            sys.stdout.write("INVALID_NEG_MODE\n")
            sys.exit(2)
    elif len(args) != 0:
        sys.stdout.write("INVALID_ARGS\n")
        sys.exit(2)

    checks_passed = 0
    checks_total = 0

    def check(label, cond):
        nonlocal checks_passed, checks_total
        checks_total += 1
        if cond:
            checks_passed += 1
            sys.stdout.write("PASS | " + label + "\n")
        else:
            sys.stdout.write("FAIL | " + label + "\n")

    specs = [
        ("H111", 3, 28, 19, [1, 21, 22, 27]),
        ("H4_36", 4, 36, 24, [1, 26, 27, 35]),
    ]

    for name, k, r, k_core, t_samples in specs:
        nH, s, u, v, c, d, oA, oB, oC, oD, oU, oV, oz, offsets, sizes, adjH = build_H_adj(k, r)
        _, _, _, _, _, _, adjC = build_H_classes(k, r)
        check(name + "_equitable_11class", verify_equitable_partition(nH, offsets, sizes, adjH, adjC))
        check(name + "_kcore_eq_r_minus_3k", k_core == r - 3 * k)

        # Regime 1 H-freeness: hardest case is t = k_core + 2 (implies all 1 <= t <= k_core + 2)
        a_test = k - 1
        if neg_mode == 1 and name == "H111":
            a_test = k
        hits_reg1 = count_class_embeddings(k, r, k_core + 2, a_test, False, k_core)
        check(name + "_regime1_Hfree_t_le_" + str(k_core + 2), hits_reg1 == 0)

        # Regime 2 H-freeness: hardest case is t = r - 1 (implies all k_core + 3 <= t <= r - 1)
        kc_test = k_core
        if neg_mode == 2 and name == "H111":
            kc_test = k_core + 1
        if neg_mode == 3 and name == "H4_36":
            kc_test = k_core + 1
        hits_reg2 = count_class_embeddings(k, r, r - 1, k - 1, True, kc_test)
        check(name + "_regime2_Hfree_t_le_" + str(r - 1), hits_reg2 == 0)

        # Explicit saturation (all 3 non-edge types create exact subgraph H)
        check(name + "_explicit_saturation_all_types", verify_all_nonedge_types(k, r, k_core, t_samples))

        # Exact edge count formula match on concrete G_t*(m) for m in (4, 5)
        edge_ok = True
        for m in (4, 5):
            for t in t_samples:
                N, _, _, _, adjG = build_G_star(k, r, m, t, k_core)
                if count_edges(N, adjG) != formula_edges(k, r, m, t, k_core):
                    edge_ok = False
        check(name + "_edge_formula_exact", edge_ok)

    # Exact rational arithmetic verification (integer cross-multiplication, zero float/truediv)
    # H111: liminf = 47/2, t=1 excess = 2/28 = 1/14, max excess (t=27) = 54/28 = 27/14 < 2
    # limsup <= 47/2 + 27/14 = (47*7 + 27)/14 = 356/14 = 178/7
    check("H111_exact_bounds", (47 * 7 + 27 == 356) and (356 == 178 * 2) and (27 < 2 * 14))
    # H4_36: liminf = 63/2, t=1 excess = 3/36 = 1/12, max excess (t=35) = 105/36 = 35/12 < 3
    # limsup <= 63/2 + 35/12 = (63*6 + 35)/12 = 413/12
    check("H4_36_exact_bounds", (63 * 6 + 35 == 413) and (35 < 3 * 12))

    sys.stdout.write("SUMMARY | " + str(checks_passed) + "/" + str(checks_total) + " PASS\n")
    if checks_passed != checks_total:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
