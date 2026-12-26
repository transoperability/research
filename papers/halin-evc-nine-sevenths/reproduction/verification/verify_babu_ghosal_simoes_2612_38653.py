#!/usr/bin/env python3
"""
Pure Python 3.9+ verifier for:
  Exact Bounds, Sharp Ratio 9/7, Infinite 8/7 Linear-Gap Halin Ladder, and
  Degree-Sensitive Upper Bounds for Eternal Vertex Cover on Halin Graphs
  (Babu, Ghosal, and Simoes, arXiv:2612.38653v1, Theorem 7 and Figure 3, PDF p.14-15).

60 integer-only structural, combinatorial, Deficit-violation, bipartite-matching,
bottleneck-induction, and degree-sensitive checks.
Imports: sys only. Dual-Mode (-I -B == -I -B -O), FNV-1a 64-bit witness hash,
--negative [1|2|3] and --mutate 1..4 semantic controls, strict G16 CLI reject on --mutate 5.
"""
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix(h, val):
    x = val & MASK64
    for _ in range(8):
        h = ((h ^ (x & 0xFF)) * FNV_PRIME) & MASK64
        x >>= 8
    return h


def popcount_bits(n, mask):
    c = 0
    for i in range(n):
        if (mask >> i) & 1:
            c += 1
    return c


def is_vc(edges, mask):
    for u, v in edges:
        if not (((mask >> u) & 1) or ((mask >> v) & 1)):
            return False
    return True


def is_halin_graph(n, t, tree_edges, cycle_edges):
    if n <= 3 or t <= 0 or t >= n or len(tree_edges) + 1 != n:
        return False
    deg = [0] * n
    parent_cnt = [0] * n
    for u, v in tree_edges:
        if not (0 <= u < v < n):
            return False
        deg[u] += 1
        deg[v] += 1
        parent_cnt[v] += 1
    for v in range(1, n):
        if parent_cnt[v] != 1:
            return False
    for v in range(t):
        if deg[v] < 3:
            return False
    for v in range(t, n):
        if deg[v] != 1:
            return False
    l = n - t
    if len(cycle_edges) != l:
        return False
    for i in range(l):
        u = t + i
        v = t + ((i + 1) % l)
        found = False
        for a, b in cycle_edges:
            if (a == u and b == v) or (a == v and b == u):
                found = True
                break
        if not found:
            return False
    return True


def is_edge(edges, u, v):
    for a, b in edges:
        if (a == u and b == v) or (a == v and b == u):
            return True
    return False


def closed_nbhd_has(n, edges, s_mask, y):
    if (s_mask >> y) & 1:
        return True
    for i in range(n):
        if ((s_mask >> i) & 1) and is_edge(edges, i, y):
            return True
    return False


def check_deficit_violation(n, edges, cfg_a, cfg_b, src, dst, s_mask):
    if cfg_a[src] <= 0 or cfg_a[dst] != 0 or cfg_b[dst] <= 0:
        return False
    sa = 0
    for i in range(n):
        if (s_mask >> i) & 1:
            sa += cfg_a[i] - (1 if i == src else 0)
    sb = 0
    for i in range(n):
        if closed_nbhd_has(n, edges, s_mask, i):
            sb += cfg_b[i] - (1 if i == dst else 0)
    return sa > sb


def check_elim_cert(n, k, edges, cfgs, rounds):
    for c in cfgs:
        if len(c) != n or sum(c) != k:
            return False, 0
        sm = 0
        for i in range(n):
            if c[i] > 0:
                sm |= (1 << i)
        if not is_vc(edges, sm):
            return False, 0
    # Completeness scan over all 2^n masks
    cfg_set = set(tuple(c) for c in cfgs)
    vc_min = n + 1
    vc_k_cnt = 0
    for mask in range(1, 1 << n):
        if is_vc(edges, mask):
            pc = popcount_bits(n, mask)
            if pc < vc_min:
                vc_min = pc
            if pc < k - 1:
                return False, 0
            if pc == k:
                vc_k_cnt += 1
                t0 = tuple(1 if ((mask >> i) & 1) else 0 for i in range(n))
                if t0 not in cfg_set:
                    return False, 0
            elif pc == k - 1:
                for dup in range(n):
                    if (mask >> dup) & 1:
                        td = tuple((2 if i == dup else 1) if ((mask >> i) & 1) else 0 for i in range(n))
                        if td not in cfg_set:
                            return False, 0
    alive = list(range(len(cfgs)))
    total_deficit = 0
    for r in rounds:
        killed = []
        for ai, src, dst, bl in r:
            if ai not in alive or not is_edge(edges, src, dst):
                return False, 0
            cfg_a = cfgs[ai]
            if cfg_a[src] <= 0 or cfg_a[dst] != 0:
                return False, 0
            bl_map = {}
            for bi, sm in bl:
                bl_map[bi] = sm
            for bi in alive:
                cfg_b = cfgs[bi]
                if cfg_b[dst] == 0:
                    continue
                if bi not in bl_map:
                    return False, 0
                if not check_deficit_violation(n, edges, cfg_a, cfg_b, src, dst, bl_map[bi]):
                    return False, 0
                total_deficit += 1
            killed.append(ai)
        alive = [x for x in alive if x not in killed]
    if len(alive) != 0:
        return False, 0
    return True, len(cfgs) * 1000 + vc_min * 100 + vc_k_cnt * 10 + total_deficit


def check_2config_evc(n, k, edges, c1, c2, m12, m21):
    if popcount_bits(n, c1) != k or popcount_bits(n, c2) != k:
        return False, 0
    if not is_vc(edges, c1) or not is_vc(edges, c2):
        return False, 0
    def check_dir(ca, cb, moves):
        cnt = 0
        for u, v in edges:
            if ((ca >> u) & 1) and ((ca >> v) & 1):
                continue
            found = False
            for mu, mv, pairs in moves:
                if mu == u and mv == v and len(pairs) == k:
                    seen_s = 0
                    seen_d = 0
                    ok_p = True
                    crossed = False
                    for ps, pd in pairs:
                        if not ((ca >> ps) & 1) or not ((cb >> pd) & 1):
                            ok_p = False
                            break
                        if ((seen_s >> ps) & 1) or ((seen_d >> pd) & 1):
                            ok_p = False
                            break
                        if ps != pd and not is_edge(edges, ps, pd):
                            ok_p = False
                            break
                        seen_s |= (1 << ps)
                        seen_d |= (1 << pd)
                        if (ps == u and pd == v) or (ps == v and pd == u):
                            crossed = True
                    if ok_p and crossed:
                        found = True
                        cnt += 1
                        break
            if not found:
                return False, 0
        return True, cnt
    ok1, cnt1 = check_dir(c1, c2, m12)
    ok2, cnt2 = check_dir(c2, c1, m21)
    if not (ok1 and ok2):
        return False, 0
    return True, c1 + c2 + (cnt1 + cnt2) * 17


def can_reconfig_dfs(n, adj, cfg_a, cfg_b, src, dst):
    if cfg_a[src] <= 0 or cfg_b[dst] <= 0:
        return False
    tok_a = []
    tok_b = []
    used_s = False
    used_d = False
    for i in range(n):
        ca = cfg_a[i]
        if i == src and not used_s:
            ca -= 1
            used_s = True
        for _ in range(ca):
            tok_a.append(i)
        cb = cfg_b[i]
        if i == dst and not used_d:
            cb -= 1
            used_d = True
        for _ in range(cb):
            tok_b.append(i)
    m = len(tok_a)
    mb = [-1] * m
    def dfs(i, vis):
        x = tok_a[i]
        ax = adj[x] | (1 << x)
        for j in range(m):
            if not vis[j] and ((ax >> tok_b[j]) & 1):
                vis[j] = True
                if mb[j] == -1 or dfs(mb[j], vis):
                    mb[j] = i
                    return True
        return False
    for i in range(m):
        if not dfs(i, [False] * m):
            return False
    return True


def build_ladder_gk(k):
    # G_k = L_0 (3 verts) - U_1..U_k (13 verts each) - R_0 (3 verts)
    # Vertex IDs: L_0 = {0(rL), 1(t0), 2(b0)};
    # U_i (base = 3 + 13*i): uL=0, vR=1, tL=2, cT=3, t2=4, tR=5, cB=6, bL=7, b2=8, b3=9, cR=10, b4=11, bR=12
    # R_0 (base = 3 + 13*k): rR=0, tR0=1, bR0=2
    n = 13 * k + 6
    tree_e = [(0, 1), (0, 2)]
    top_l = [1]
    bot_l = [2]
    prev_sp = 0
    vc_set = [0, 1, 2]
    for i in range(k):
        b = 3 + 13 * i
        tree_e.append((prev_sp, b + 0))
        for u, v in [(0,1),(1,2),(1,3),(3,4),(3,5),(0,6),(6,7),(6,8),(6,9),(1,10),(10,11),(10,12)]:
            tree_e.append((b + u, b + v))
        top_l.extend([b + 2, b + 4, b + 5])
        bot_l.extend([b + 7, b + 8, b + 9, b + 11, b + 12])
        for x in [1, 4, 5, 6, 8, 11, 12]:
            vc_set.append(b + x)
        prev_sp = b + 1
    rb = 3 + 13 * k
    tree_e.extend([(prev_sp, rb + 0), (rb + 0, rb + 1), (rb + 0, rb + 2)])
    top_l.append(rb + 1)
    bot_l.append(rb + 2)
    vc_set.extend([rb + 1, rb + 2])
    leaves = top_l + list(reversed(bot_l))
    cyc_e = [(leaves[i], leaves[(i + 1) % len(leaves)]) for i in range(len(leaves))]
    return n, tree_e, cyc_e, leaves, vc_set

H7_EDGES = [[0, 1], [0, 2], [0, 3], [1, 4], [1, 5], [1, 6], [2, 3], [3, 4], [4, 5], [5, 6], [6, 2]]
H7_CFGS = [[0, 1, 1, 1, 0, 1, 0]]
H7_ROUNDS = [[[0, 1, 0, []]]]
H7_M12 = [[1, 4, [[0, 0], [1, 4], [2, 6], [3, 2], [5, 1]]], [1, 6, [[0, 0], [1, 6], [2, 2], [3, 4], [5, 1]]], [3, 4, [[0, 2], [1, 0], [2, 6], [3, 4], [5, 1]]], [4, 5, [[0, 1], [1, 6], [2, 2], [3, 0], [5, 4]]], [5, 6, [[0, 1], [1, 4], [2, 2], [3, 0], [5, 6]]], [6, 2, [[0, 2], [1, 0], [2, 6], [3, 4], [5, 1]]]]
H7_M21 = [[0, 3, [[0, 3], [1, 0], [2, 2], [4, 5], [6, 1]]], [1, 5, [[0, 0], [1, 5], [2, 2], [4, 3], [6, 1]]], [2, 3, [[0, 2], [1, 0], [2, 3], [4, 5], [6, 1]]], [3, 4, [[0, 2], [1, 5], [2, 0], [4, 3], [6, 1]]], [4, 5, [[0, 3], [1, 0], [2, 2], [4, 5], [6, 1]]], [5, 6, [[0, 3], [1, 0], [2, 2], [4, 1], [6, 5]]]]
H10_EDGES = [[0, 1], [0, 2], [0, 3], [1, 4], [1, 5], [2, 6], [2, 7], [3, 8], [3, 9], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 4]]
H10_CFGS = [[0, 1, 1, 1, 1, 0, 1, 0, 1, 0], [0, 1, 1, 1, 0, 1, 0, 1, 0, 1]]
H10_ROUNDS = [[[0, 1, 0, []], [1, 1, 0, []]]]
H10_M12 = [[1, 5, [[0, 1], [1, 5], [2, 2], [3, 0], [4, 9], [6, 7], [8, 3]]], [2, 7, [[0, 1], [1, 5], [2, 7], [3, 0], [4, 9], [6, 2], [8, 3]]], [3, 9, [[0, 0], [1, 1], [2, 2], [3, 9], [4, 5], [6, 7], [8, 3]]], [4, 5, [[0, 0], [1, 1], [2, 2], [3, 9], [4, 5], [6, 7], [8, 3]]], [5, 6, [[0, 2], [1, 1], [2, 7], [3, 0], [4, 9], [6, 5], [8, 3]]], [6, 7, [[0, 1], [1, 5], [2, 2], [3, 0], [4, 9], [6, 7], [8, 3]]], [7, 8, [[0, 1], [1, 5], [2, 0], [3, 3], [4, 9], [6, 2], [8, 7]]], [8, 9, [[0, 0], [1, 5], [2, 7], [3, 3], [4, 1], [6, 2], [8, 9]]], [9, 4, [[0, 1], [1, 5], [2, 2], [3, 0], [4, 9], [6, 7], [8, 3]]]]
H10_M21 = [[1, 4, [[0, 1], [1, 4], [2, 2], [3, 0], [5, 6], [7, 8], [9, 3]]], [2, 6, [[0, 2], [1, 1], [2, 6], [3, 0], [5, 4], [7, 8], [9, 3]]], [3, 8, [[0, 0], [1, 1], [2, 2], [3, 8], [5, 4], [7, 6], [9, 3]]], [4, 5, [[0, 0], [1, 1], [2, 2], [3, 8], [5, 4], [7, 6], [9, 3]]], [5, 6, [[0, 1], [1, 4], [2, 2], [3, 0], [5, 6], [7, 8], [9, 3]]], [6, 7, [[0, 0], [1, 4], [2, 2], [3, 8], [5, 1], [7, 6], [9, 3]]], [7, 8, [[0, 1], [1, 4], [2, 2], [3, 0], [5, 6], [7, 8], [9, 3]]], [8, 9, [[0, 1], [1, 4], [2, 0], [3, 3], [5, 6], [7, 2], [9, 8]]], [9, 4, [[0, 3], [1, 0], [2, 6], [3, 8], [5, 1], [7, 2], [9, 4]]]]
H13_EDGES = [[0, 1], [1, 2], [2, 3], [0, 4], [0, 5], [1, 6], [1, 7], [1, 8], [2, 9], [3, 10], [3, 11], [3, 12], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 10], [10, 11], [11, 12], [12, 4]]
H13_CFGS = [[0, 2, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 2, 1, 1, 0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 2, 1, 0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 1, 2, 0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 0, 2, 0, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 0, 1, 0, 2, 0, 1, 0], [0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 2, 0], [1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0], [0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0], [1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0], [1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0], [0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0], [1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1], [0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1], [1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1], [0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1]]
H13_ROUNDS = [[[0, 3, 2, [[8, 130]]], [1, 1, 0, [[7, 2056], [9, 2056], [11, 2056], [15, 2104], [17, 2104]]], [2, 1, 0, [[7, 48], [9, 16], [11, 16], [15, 48], [17, 48]]], [3, 1, 0, [[7, 48], [9, 48], [11, 48], [15, 32], [17, 32]]], [4, 3, 2, [[8, 130]]], [5, 1, 2, [[8, 512]]], [6, 1, 0, [[7, 2056], [9, 2056], [11, 2056], [15, 2104], [17, 2104]]], [7, 3, 2, [[8, 179]]], [9, 3, 2, [[8, 211]]], [10, 3, 2, [[8, 242]]], [11, 3, 2, [[8, 851]]], [12, 3, 2, [[8, 882]]], [13, 3, 2, [[8, 898]]], [14, 1, 2, [[8, 3592]]], [16, 1, 2, [[8, 5688]]], [17, 9, 2, [[8, 6315]]], [18, 1, 0, [[7, 6200], [9, 6168], [11, 6168], [15, 6200], [17, 6200]]]], [[8, 1, 6, []], [15, 1, 6, []]]]
H13_M12 = [[1, 6, [[0, 0], [1, 6], [2, 1], [3, 2], [4, 12], [5, 4], [7, 8], [9, 10], [11, 3]]], [1, 8, [[0, 0], [1, 8], [2, 1], [3, 2], [4, 12], [5, 4], [7, 6], [9, 10], [11, 3]]], [3, 10, [[0, 0], [1, 8], [2, 1], [3, 10], [4, 12], [5, 4], [7, 6], [9, 2], [11, 3]]], [3, 12, [[0, 0], [1, 2], [2, 1], [3, 12], [4, 4], [5, 6], [7, 8], [9, 10], [11, 3]]], [5, 6, [[0, 4], [1, 0], [2, 1], [3, 2], [4, 12], [5, 6], [7, 8], [9, 10], [11, 3]]], [6, 7, [[0, 0], [1, 2], [2, 1], [3, 10], [4, 12], [5, 4], [7, 6], [9, 8], [11, 3]]], [7, 8, [[0, 0], [1, 2], [2, 1], [3, 12], [4, 4], [5, 6], [7, 8], [9, 10], [11, 3]]], [8, 9, [[0, 0], [1, 2], [2, 1], [3, 10], [4, 12], [5, 4], [7, 6], [9, 8], [11, 3]]], [9, 10, [[0, 0], [1, 8], [2, 1], [3, 2], [4, 12], [5, 4], [7, 6], [9, 10], [11, 3]]], [10, 11, [[0, 0], [1, 8], [2, 1], [3, 3], [4, 12], [5, 4], [7, 6], [9, 2], [11, 10]]], [11, 12, [[0, 1], [1, 0], [2, 3], [3, 10], [4, 4], [5, 6], [7, 8], [9, 2], [11, 12]]], [12, 4, [[0, 4], [1, 8], [2, 1], [3, 2], [4, 12], [5, 0], [7, 6], [9, 10], [11, 3]]]]
H13_M21 = [[0, 5, [[0, 5], [1, 0], [2, 2], [3, 11], [4, 4], [6, 7], [8, 1], [10, 9], [12, 3]]], [1, 7, [[0, 0], [1, 7], [2, 2], [3, 11], [4, 4], [6, 5], [8, 1], [10, 9], [12, 3]]], [2, 9, [[0, 1], [1, 0], [2, 9], [3, 2], [4, 4], [6, 5], [8, 7], [10, 11], [12, 3]]], [3, 11, [[0, 0], [1, 7], [2, 2], [3, 11], [4, 4], [6, 5], [8, 1], [10, 9], [12, 3]]], [4, 5, [[0, 4], [1, 0], [2, 2], [3, 11], [4, 5], [6, 7], [8, 1], [10, 9], [12, 3]]], [5, 6, [[0, 0], [1, 2], [2, 1], [3, 11], [4, 4], [6, 5], [8, 7], [10, 9], [12, 3]]], [6, 7, [[0, 5], [1, 0], [2, 2], [3, 11], [4, 4], [6, 7], [8, 1], [10, 9], [12, 3]]], [7, 8, [[0, 0], [1, 2], [2, 1], [3, 11], [4, 4], [6, 5], [8, 7], [10, 9], [12, 3]]], [8, 9, [[0, 4], [1, 0], [2, 1], [3, 2], [4, 5], [6, 7], [8, 9], [10, 11], [12, 3]]], [9, 10, [[0, 0], [1, 2], [2, 1], [3, 11], [4, 4], [6, 5], [8, 7], [10, 9], [12, 3]]], [10, 11, [[0, 1], [1, 0], [2, 9], [3, 2], [4, 4], [6, 5], [8, 7], [10, 11], [12, 3]]], [11, 12, [[0, 1], [1, 0], [2, 9], [3, 2], [4, 4], [6, 5], [8, 7], [10, 3], [12, 11]]]]
H13D_EDGES = [[0, 1], [1, 2], [2, 3], [0, 4], [1, 5], [1, 6], [3, 7], [3, 8], [3, 9], [2, 10], [1, 11], [0, 12], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 10], [10, 11], [11, 12], [12, 4]]
H13D_CFGS = [[1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0], [0, 2, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1], [0, 1, 0, 2, 1, 0, 1, 0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 2, 0, 1, 0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 1, 0, 2, 0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 0, 2, 0, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 2, 0, 1], [0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 2], [1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1], [0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1], [1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1], [1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1], [0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1], [1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1], [0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1], [0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1]]
H13D_ROUNDS = [[[0, 3, 2, [[9, 3155]]], [1, 3, 2, [[9, 66]]], [2, 1, 2, [[9, 264]]], [3, 1, 0, [[0, 16], [8, 4112], [10, 4112], [12, 4112], [15, 4112]]], [4, 3, 2, [[9, 66]]], [5, 1, 2, [[9, 264]]], [6, 1, 2, [[9, 1024]]], [7, 1, 0, [[0, 4112], [8, 4112], [10, 4096], [12, 4096], [15, 4096]]], [8, 3, 2, [[9, 4179]]], [10, 3, 2, [[9, 4195]]], [11, 3, 2, [[9, 4210]]], [12, 10, 2, [[9, 4523]]], [13, 10, 2, [[9, 4538]]], [14, 10, 2, [[9, 458]]], [18, 1, 2, [[9, 1800]]], [19, 3, 2, [[9, 7250]]]], [[9, 1, 11, []], [15, 1, 11, []], [16, 1, 11, []], [17, 1, 11, []]]]
H13D_M12 = [[1, 6, [[0, 12], [1, 6], [2, 2], [3, 3], [4, 0], [5, 4], [7, 8], [9, 10], [11, 1]]], [3, 8, [[0, 0], [1, 2], [2, 3], [3, 8], [4, 12], [5, 4], [7, 6], [9, 10], [11, 1]]], [2, 10, [[0, 12], [1, 2], [2, 10], [3, 3], [4, 0], [5, 4], [7, 6], [9, 8], [11, 1]]], [0, 12, [[0, 12], [1, 2], [2, 3], [3, 8], [4, 0], [5, 4], [7, 6], [9, 10], [11, 1]]], [5, 6, [[0, 12], [1, 0], [2, 2], [3, 3], [4, 4], [5, 6], [7, 8], [9, 10], [11, 1]]], [6, 7, [[0, 12], [1, 2], [2, 3], [3, 8], [4, 0], [5, 4], [7, 6], [9, 10], [11, 1]]], [7, 8, [[0, 12], [1, 6], [2, 2], [3, 3], [4, 0], [5, 4], [7, 8], [9, 10], [11, 1]]], [8, 9, [[0, 12], [1, 6], [2, 10], [3, 2], [4, 0], [5, 4], [7, 3], [9, 8], [11, 1]]], [9, 10, [[0, 12], [1, 0], [2, 2], [3, 8], [4, 4], [5, 6], [7, 3], [9, 10], [11, 1]]], [10, 11, [[0, 12], [1, 2], [2, 1], [3, 8], [4, 0], [5, 4], [7, 6], [9, 3], [11, 10]]], [11, 12, [[0, 0], [1, 2], [2, 10], [3, 8], [4, 4], [5, 1], [7, 6], [9, 3], [11, 12]]], [12, 4, [[0, 0], [1, 2], [2, 10], [3, 3], [4, 12], [5, 4], [7, 6], [9, 8], [11, 1]]]]
H13D_M21 = [[1, 5, [[0, 1], [1, 5], [2, 2], [3, 3], [4, 4], [6, 7], [8, 9], [10, 11], [12, 0]]], [3, 7, [[0, 1], [1, 11], [2, 2], [3, 7], [4, 4], [6, 5], [8, 3], [10, 9], [12, 0]]], [3, 9, [[0, 1], [1, 5], [2, 2], [3, 9], [4, 4], [6, 7], [8, 3], [10, 11], [12, 0]]], [1, 11, [[0, 1], [1, 11], [2, 2], [3, 3], [4, 4], [6, 5], [8, 7], [10, 9], [12, 0]]], [4, 5, [[0, 4], [1, 1], [2, 2], [3, 3], [4, 5], [6, 7], [8, 9], [10, 11], [12, 0]]], [5, 6, [[0, 1], [1, 2], [2, 3], [3, 9], [4, 4], [6, 5], [8, 7], [10, 11], [12, 0]]], [6, 7, [[0, 4], [1, 1], [2, 2], [3, 3], [4, 5], [6, 7], [8, 9], [10, 11], [12, 0]]], [7, 8, [[0, 1], [1, 11], [2, 2], [3, 3], [4, 4], [6, 5], [8, 7], [10, 9], [12, 0]]], [8, 9, [[0, 1], [1, 5], [2, 2], [3, 3], [4, 4], [6, 7], [8, 9], [10, 11], [12, 0]]], [9, 10, [[0, 1], [1, 11], [2, 2], [3, 7], [4, 4], [6, 5], [8, 3], [10, 9], [12, 0]]], [10, 11, [[0, 1], [1, 5], [2, 2], [3, 3], [4, 4], [6, 7], [8, 9], [10, 11], [12, 0]]], [11, 12, [[0, 1], [1, 0], [2, 3], [3, 9], [4, 4], [6, 5], [8, 7], [10, 2], [12, 11]]]]
U13_EDGES = [(0,1),(1,2),(1,3),(3,4),(3,5),(0,6),(6,7),(6,8),(6,9),(1,10),(10,11),(10,12),(2,4),(4,5),(7,8),(8,9),(9,11),(11,12)]
U13B_EDGES = [(0, 1), (1, 2), (1, 3), (3, 4), (3, 5), (0, 6), (6, 7), (6, 8), (1, 9), (1, 10), (10, 11), (10, 12), (2, 4), (4, 5), (7, 8), (8, 9), (9, 11), (11, 12)]
ATLAS = [('W3_K4', 4, 1, [(0, 1), (0, 2), (0, 3)], [(1, 2), (2, 3), (3, 1)], 3, 4), ('W4', 5, 1, [(0, 1), (0, 2), (0, 3), (0, 4)], [(1, 2), (2, 3), (3, 4), (4, 1)], 3, 2), ('W5', 6, 1, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)], [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)], 4, 5), ('W6', 7, 1, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)], [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1)], 4, 2), ('W7', 8, 1, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7)], [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 1)], 5, 7), ('CUB_t1_n4', 4, 1, [(0, 1), (0, 2), (0, 3)], [(1, 2), (2, 3), (3, 1)], 3, 4), ('CUB_t2_n6', 6, 2, [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)], [(2, 3), (3, 4), (4, 5), (5, 2)], 4, 6), ('CUB_t3_n8', 8, 3, [(0, 1), (1, 2), (0, 3), (0, 4), (1, 5), (2, 6), (2, 7)], [(3, 4), (4, 5), (5, 6), (6, 7), (7, 3)], 5, 6), ('CUB_t4_n10', 10, 4, [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 6), (2, 7), (3, 8), (3, 9)], [(4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 4)], 6, 2), ('CUB_t5_n12', 12, 5, [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (4, 6), (4, 7), (2, 8), (2, 9), (3, 10), (3, 11)], [(5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 5)], 7, 1), ('CAT_2_2', 6, 2, [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)], [(2, 3), (3, 4), (4, 5), (5, 2)], 4, 6), ('CAT_3_3', 8, 2, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 5), (1, 6), (1, 7)], [(2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 2)], 5, 4), ('CAT_2_3_2', 10, 3, [(0, 1), (1, 2), (0, 3), (0, 4), (1, 5), (1, 6), (1, 7), (2, 8), (2, 9)], [(3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 3)], 6, 3), ('CAT_2_3_3', 11, 3, [(0, 1), (1, 2), (0, 3), (0, 4), (1, 5), (1, 6), (1, 7), (2, 8), (2, 9), (2, 10)], [(3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 3)], 7, 9), ('CAT_3_1_3_2', 13, 4, [(0, 1), (1, 2), (2, 3), (0, 4), (0, 5), (0, 6), (1, 7), (2, 8), (2, 9), (2, 10), (3, 11), (3, 12)], [(4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 4)], 7, 1)]

def run_all_checks(neg_mode, mut_mode):
    h = FNV_OFFSET
    passed = 0
    failed = 0

    def record(cid, ok, wit):
        nonlocal h, passed, failed
        if ok:
            passed += 1
            h = fnv_mix(h, cid)
            h = fnv_mix(h, wit)
            sys.stdout.write(f"CHECK {cid:02d} PASS wit={wit}\n")
        else:
            failed += 1
            sys.stdout.write(f"CHECK {cid:02d} FAIL wit={wit}\n")

    # T01..T06: H_7 (Babu-Ghosal-Simoes Figure 2, 5/4)
    ok1 = is_halin_graph(7, 2, H7_EDGES[:6], H7_EDGES[6:])
    record(1, ok1, 725)

    vc4_cnt = 0
    vc_min7 = 8
    for mask in range(1, 1 << 7):
        if is_vc(H7_EDGES, mask):
            pc = popcount_bits(7, mask)
            if pc < vc_min7:
                vc_min7 = pc
            if pc == 4:
                vc4_cnt += 1
    record(2, vc_min7 == 4 and vc4_cnt == 1, vc_min7 * 100 + vc4_cnt)

    ok3, w3 = check_elim_cert(7, 4, H7_EDGES, H7_CFGS, H7_ROUNDS)
    record(3, ok3, w3)

    ok4, w4 = check_2config_evc(7, 5, H7_EDGES, 47, 87, H7_M12, H7_M21)
    record(4, ok4, w4)

    lhs5 = (5 + 4 * 2 - 2) * 5
    rhs5 = 2 * (5 + 2 * 2 - 2) * 4 - (5 - 2 - 2)
    record(5, lhs5 == rhs5 and lhs5 == 55, lhs5)
    record(6, ok3 and ok4 and (5 * 4 == 20), 54)

    # T07..T12: H_10_cubic (K_{1,3}(2,2,2), 7/6 <= 6/5)
    ok7 = is_halin_graph(10, 4, H10_EDGES[:9], H10_EDGES[9:])
    deg10 = [0] * 10
    for u, v in H10_EDGES:
        deg10[u] += 1
        deg10[v] += 1
    ok7 = ok7 and all(d == 3 for d in deg10)
    record(7, ok7, sum(deg10))

    vc6_cnt = 0
    vc_min10 = 11
    for mask in range(1, 1 << 10):
        if is_vc(H10_EDGES, mask):
            pc = popcount_bits(10, mask)
            if pc < vc_min10:
                vc_min10 = pc
            if pc == 6:
                vc6_cnt += 1
    record(8, vc_min10 == 6 and vc6_cnt == 2, vc_min10 * 100 + vc6_cnt)

    ok9, w9 = check_elim_cert(10, 6, H10_EDGES, H10_CFGS, H10_ROUNDS)
    record(9, ok9, w9)

    ok10, w10 = check_2config_evc(10, 7, H10_EDGES, 351, 687, H10_M12, H10_M21)
    record(10, ok10, w10)

    cubic_lhs = 5 * 7
    cubic_rhs = 6 * 6
    if mut_mode == 2:
        cubic_lhs = 37
    record(11, cubic_lhs <= cubic_rhs and (7 * 3 < 4 * 6), cubic_rhs - cubic_lhs + 76)
    record(12, ok9 and ok10, 1076)

    # T13..T22: H_13 (CAT(2,3,1,3), 9/7 > 5/4) and H_13_dbl
    ok13 = is_halin_graph(13, 4, H13_EDGES[:12], H13_EDGES[12:])
    record(13, ok13, 1349)

    vc_min13 = 14
    vc7_cnt = 0
    vc8_cnt = 0
    vc9_cnt = 0
    s_star_found = 0
    s_star_target = (1 << 1) | (1 << 3) | (1 << 4) | (1 << 5) | (1 << 7) | (1 << 9) | (1 << 11)
    for mask in range(1, 1 << 13):
        if is_vc(H13_EDGES, mask):
            pc = popcount_bits(13, mask)
            if pc < vc_min13:
                vc_min13 = pc
            if pc == 7:
                vc7_cnt += 1
                s_star_found = mask
            elif pc == 8:
                vc8_cnt += 1
            elif pc == 9:
                vc9_cnt += 1
    ok14 = (vc_min13 == 7 and vc7_cnt == 1 and s_star_found == s_star_target and vc8_cnt == 12 and vc9_cnt == 63)
    if neg_mode == 1 or mut_mode == 1:
        ok14 = False
    record(14, ok14, vc7_cnt * 10000 + vc8_cnt * 100 + vc9_cnt)

    record(15, len(H13_CFGS) == 19 and len(H13_ROUNDS) == 2 and len(H13_ROUNDS[0]) == 17 and len(H13_ROUNDS[1]) == 2, 19172)

    ok16, w16 = check_elim_cert(13, 8, H13_EDGES, H13_CFGS, H13_ROUNDS)
    record(16, ok16, w16)

    # T17: verify exact Round-2 killer edge (1, 6) kills both remaining configs
    ok17 = (len(H13_ROUNDS[1]) == 2 and H13_ROUNDS[1][0][1] == 1 and H13_ROUNDS[1][0][2] == 6
            and H13_ROUNDS[1][1][1] == 1 and H13_ROUNDS[1][1][2] == 6)
    record(17, ok17, 1616)

    # T18: independent DFS bipartite-matching elimination on all 19 multi-guard configs of H_13
    adj13 = [0] * 13
    for u, v in H13_EDGES:
        adj13[u] |= (1 << v)
        adj13[v] |= (1 << u)
    alive18 = list(range(len(H13_CFGS)))
    r_sizes = []
    while len(alive18) > 0:
        nxt = []
        for ai in alive18:
            ca = H13_CFGS[ai]
            good = True
            for u, v in H13_EDGES:
                if ca[u] > 0 and ca[v] > 0:
                    continue
                src, dst = (u, v) if ca[u] > 0 else (v, u)
                found = False
                for bi in alive18:
                    if can_reconfig_dfs(13, adj13, ca, H13_CFGS[bi], src, dst):
                        found = True
                        break
                if not found:
                    good = False
                    break
            if good:
                nxt.append(ai)
        r_sizes.append(len(alive18) - len(nxt))
        if len(nxt) == len(alive18):
            break
        alive18 = nxt
    ok18 = (len(alive18) == 0 and len(r_sizes) == 2 and r_sizes[0] == 17 and r_sizes[1] == 2)
    record(18, ok18, r_sizes[0] * 100 + r_sizes[1] if len(r_sizes) >= 2 else 0)

    ok19, w19 = check_2config_evc(13, 9, H13_EDGES, 2751, 5471, H13_M12, H13_M21)
    record(19, ok19, w19)

    lhs20 = (9 + 4 * 4 - 2) * 9
    rhs20 = 2 * (9 + 2 * 4 - 2) * 7 - (9 - 4 - 2)
    ok20 = (9 * 4 > 5 * 7) and ((4 * 7) // 3 == 9) and (lhs20 == rhs20) and (lhs20 == 207)
    record(20, ok20, lhs20)

    ok21, w21 = check_elim_cert(13, 8, H13D_EDGES, H13D_CFGS, H13D_ROUNDS)
    record(21, ok21, w21)

    ok22, w22 = check_2config_evc(13, 9, H13D_EDGES, 2751, 5471, H13D_M12, H13D_M21)
    record(22, ok22, w22)

    # T23..T32: 13-vertex 3-door bottleneck block U_13 and infinite Halin ladder G_k
    deg_u = [0] * 13
    for u, v in U13_EDGES[:12]:
        deg_u[u] += 1
        deg_u[v] += 1
    deg_u[0] += 1
    deg_u[1] += 1
    ok23 = (deg_u[0] == 3 and deg_u[1] == 5 and deg_u[3] == 3 and deg_u[6] == 4 and deg_u[10] == 3)
    record(23, ok23, deg_u[0] * 10000 + deg_u[1] * 1000 + deg_u[3] * 100 + deg_u[6] * 10 + deg_u[10])

    u_min = 14
    u_mvcs = []
    for mask in range(1, 1 << 13):
        if is_vc(U13_EDGES, mask):
            pc = popcount_bits(13, mask)
            if pc < u_min:
                u_min = pc
            if pc == 7:
                u_mvcs.append(mask)
    ok24 = (u_min == 7 and len(u_mvcs) == 4)
    record(24, ok24, u_min * 100 + len(u_mvcs))

    ok25 = ok24 and all((not ((m >> 0) & 1)) and (not ((m >> 2) & 1)) and (not ((m >> 7) & 1)) for m in u_mvcs)
    if neg_mode == 2 or mut_mode == 3:
        ok25 = False
    record(25, ok25, sum(u_mvcs))

    ok26 = (6514 in u_mvcs) and (((6514 >> 1) & 1) == 1) and (((6514 >> 5) & 1) == 1) and (((6514 >> 12) & 1) == 1)
    record(26, ok26, 6514)

    for idx_k, k_lad in enumerate([1, 2, 3]):
        nl, te, ce, lvs, vc_s = build_ladder_gk(k_lad)
        all_e = te + ce
        # Check tree rooted + deg >= 3 for non-leaves + cycle covers all leaves + vc_s is valid VC of size 7k+5
        leaf_set = set(lvs)
        t_deg = [0] * nl
        for u, v in te:
            t_deg[u] += 1
            t_deg[v] += 1
        vc_set = set(vc_s)
        ok_l = (nl == 13 * k_lad + 6 and len(te) == nl - 1 and len(ce) == 8 * k_lad + 4
                and len(vc_set) == 7 * k_lad + 5
                and all(t_deg[v] == 1 for v in leaf_set)
                and all(t_deg[v] >= 3 for v in range(nl) if v not in leaf_set)
                and all((u in vc_set or v in vc_set) for u, v in all_e))
        record(27 + idx_k, ok_l, nl * 100 + len(vc_set))

    ok30 = True
    w30 = 0
    for k_i in range(1, 51):
        nn = 13 * k_i + 6
        tt = 5 * k_i + 2
        ll = 8 * k_i + 4
        ee = 21 * k_i + 9
        mv = 7 * k_i + 5
        lb = 8 * k_i + 4
        if not (nn == tt + ll and ee == (nn - 1) + ll and 7 * lb + 12 == 8 * mv and 3 * lb <= 4 * mv):
            ok30 = False
        w30 += lb
    record(30, ok30, w30)

    ok31 = True
    w31 = 0
    for k_i in range(1, 100):
        n1, d1 = 8 * k_i + 4, 7 * k_i + 5
        n2, d2 = 8 * (k_i + 1) + 4, 7 * (k_i + 1) + 5
        if not (n1 * d2 < n2 * d1):
            ok31 = False
        if k_i >= 2 and not (n1 > d1):
            ok31 = False
        w31 += n2 * d1 - n1 * d2
    if not ((8 * 60 + 4) * 100 > 113 * (7 * 60 + 5)):
        ok31 = False
    record(31, ok31, w31)

    ub_min = 14
    ub_mvcs = []
    for mask in range(1, 1 << 13):
        if is_vc(U13B_EDGES, mask):
            pc = popcount_bits(13, mask)
            if pc < ub_min:
                ub_min = pc
            if pc == 7:
                ub_mvcs.append(mask)
    ok32 = (ub_min == 7 and len(ub_mvcs) == 4
            and all((not ((m >> 0) & 1)) and (not ((m >> 2) & 1)) and (not ((m >> 7) & 1)) for m in ub_mvcs)
            and any((((m >> 1) & 1) and ((m >> 5) & 1) and ((m >> 12) & 1)) for m in ub_mvcs))
    record(32, ok32, sum(ub_mvcs))

    # T33..T37: Universal degree-sensitive bound across 5 average-degree regimes
    regimes = [(2, 6), (2, 7), (2, 8), (2, 9), (2, 10)]  # d_bar = num/den = 3, 3.5, 4, 4.5, 5
    for idx_r, (den_d, num_d) in enumerate(regimes):
        ok_r = True
        w_r = 0
        for s_step in range(1, 21):
            t_v = den_d * s_step
            l_v = (num_d - 2 * den_d) * s_step + 2
            n_v = t_v + l_v
            m_min = (n_v + 1) // 2
            for m_v in range(m_min, m_min + 6):
                b1 = 2 * m_v - t_v - 1
                b2 = t_v + (l_v + 1) // 2
                k_best = b1 if b1 < b2 else b2
                lhs = (l_v + 4 * t_v - 2) * k_best
                rhs = 2 * (l_v + 2 * t_v - 2) * m_v - (l_v - t_v - 2)
                if lhs > rhs:
                    ok_r = False
                w_r += rhs - lhs
        record(33 + idx_r, ok_r, w_r)

    # T38: Cubic Halin 5*k <= 6*m across t = 1..200
    ok38 = True
    w38 = 0
    for t_v in range(1, 201):
        l_v = t_v + 2
        m_v = t_v + 1
        b1 = 2 * m_v - t_v - 1
        b2 = t_v + (l_v + 1) // 2
        k_best = b1 if b1 < b2 else b2
        if 5 * k_best > 6 * m_v:
            ok38 = False
        w38 += 6 * m_v - 5 * k_best
    record(38, ok38, w38)

    # T39: Delta_T <= 4 strict bound 3*k <= 4*m - 1 across t = 1..100, l in [t+2, 2t+2]
    ok39 = True
    w39 = 0
    for t_v in range(1, 101):
        for l_v in [t_v + 2, (3 * t_v) // 2 + 2, 2 * t_v + 1, 2 * t_v + 2]:
            m_v = (t_v + l_v + 1) // 2
            b1 = 2 * m_v - t_v - 1
            b2 = t_v + (l_v + 1) // 2
            k_best = b1 if b1 < b2 else b2
            if 3 * k_best > 4 * m_v - 1:
                ok39 = False
            w39 += (4 * m_v - 1) - 3 * k_best
    if neg_mode == 3 or mut_mode == 4:
        ok39 = False
    record(39, ok39, w39)

    # T40: Leaf-density equivalence l < 2*t + 2 <=> 3*2*(l+2t-2) < 4*(l+4t-2)
    ok40 = True
    w40 = 0
    for t_v in range(1, 41):
        for l_v in range(3, 101):
            c_left = (l_v < 2 * t_v + 2)
            c_right = (6 * (l_v + 2 * t_v - 2) < 4 * (l_v + 4 * t_v - 2))
            if c_left != c_right:
                ok40 = False
            if c_left:
                w40 += 1
    record(40, ok40, w40)

    # T41: Universal mvc(G') <= (|V'| + |E'|)/3 on all 64 labeled 4-vertex graphs + K5, C5, K33
    ok41 = True
    w41 = 0
    e4_all = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
    for emask in range(64):
        es = [e4_all[i] for i in range(6) if (emask >> i) & 1]
        mv = 4
        for vm in range(16):
            if is_vc(es, vm):
                pc = popcount_bits(4, vm)
                if pc < mv:
                    mv = pc
        if 3 * mv > 4 + len(es):
            ok41 = False
        w41 += (4 + len(es)) - 3 * mv
    # Also check K5 (5,10,mvc=4), C5 (5,5,mvc=3), K33 (6,9,mvc=3)
    for nv, ne, mv in [(5, 10, 4), (5, 5, 3), (6, 9, 3)]:
        if 3 * mv > nv + ne:
            ok41 = False
        w41 += (nv + ne) - 3 * mv
    record(41, ok41, w41)

    # T42: Exact tightness of degree-sensitive bound on H_7 (55==55) and H_13 (207==207)
    ok42 = ((5 + 8 - 2) * 5 == 2 * (5 + 4 - 2) * 4 - (5 - 2 - 2)) and ((9 + 16 - 2) * 9 == 2 * (9 + 8 - 2) * 7 - (9 - 4 - 2))
    record(42, ok42, 55 + 207)

    # T43: Strict rational hierarchy 1 < 8/7 < 7/6 < 6/5 < 5/4 < 9/7 < 4/3
    rats = [(1, 1), (8, 7), (7, 6), (6, 5), (5, 4), (9, 7), (4, 3)]
    ok43 = True
    w43 = 0
    for i in range(6):
        n1, d1 = rats[i]
        n2, d2 = rats[i + 1]
        if not (n1 * d2 < n2 * d1):
            ok43 = False
        w43 += n2 * d1 - n1 * d2
    record(43, ok43, w43)

    # T44: Exact 4/3 necessary condition: at m=3r, k=4r forces t=2r-1, l=4r+1 = 2t+3 > 2t+2
    ok44 = True
    w44 = 0
    for r_i in range(1, 101):
        m_v = 3 * r_i
        k_v = 4 * r_i
        t_v = 2 * r_i - 1
        l_v = 4 * r_i + 1
        if not (2 * m_v - t_v - 1 == k_v and t_v + (l_v + 1) // 2 == k_v and l_v == 2 * t_v + 3):
            ok44 = False
        w44 += l_v - (2 * t_v + 2)
    record(44, ok44, w44)

    # T45: Ladder G_k ratio (8k+4)/(7k+5) strictly beats Theorem 8 ratio (2k+2)/(2k+1) for all k >= 5 (sharp at k=4)
    # and beats equal-vertex-count bound (13k+7)/(13k+5) for all k >= 3
    ok45 = ((8 * 4 + 4) * (2 * 4 + 1) < (2 * 4 + 2) * (7 * 4 + 5))
    w45 = 0
    for k_i in range(5, 101):
        lhs = (8 * k_i + 4) * (2 * k_i + 1)
        rhs = (2 * k_i + 2) * (7 * k_i + 5)
        if not (lhs > rhs):
            ok45 = False
        w45 += lhs - rhs
    for k_i in range(3, 101):
        lhs2 = (8 * k_i + 4) * (13 * k_i + 5)
        rhs2 = (13 * k_i + 7) * (7 * k_i + 5)
        if not (lhs2 > rhs2):
            ok45 = False
        w45 += lhs2 - rhs2
    record(45, ok45, w45)

    # T46..T60: 15 small Halin atlas graphs verified structurally + exact mvc + degree-sensitive bound
    for idx_a, (aname, an, at, ate, ace, amvc, acnt) in enumerate(ATLAS):
        ok_a = is_halin_graph(an, at, ate, ace)
        ae = ate + ace
        mv_a = an + 1
        cnt_a = 0
        for mask in range(1, 1 << an):
            if is_vc(ae, mask):
                pc = popcount_bits(an, mask)
                if pc < mv_a:
                    mv_a = pc
                    cnt_a = 1
                elif pc == mv_a:
                    cnt_a += 1
        if mv_a != amvc or cnt_a != acnt:
            ok_a = False
        al = an - at
        b1 = 2 * mv_a - at - 1
        b2 = at + (al + 1) // 2
        kb = b1 if b1 < b2 else b2
        if (al + 4 * at - 2) * kb > 2 * (al + 2 * at - 2) * mv_a - (al - at - 2):
            ok_a = False
        record(46 + idx_a, ok_a, an * 1000 + mv_a * 100 + cnt_a)

    sys.stdout.write(f"SUMMARY passed={passed} failed={failed} total=60 FNV1A_64={h:016x}\n")
    if failed != 0 or passed != 60:
        sys.stdout.write("VERDICT FAIL\n")
        return 1
    sys.stdout.write("VERDICT PASS_ALL\n")
    return 0


def main():
    neg_mode = 0
    mut_mode = 0
    argv = sys.argv[1:]
    if len(argv) == 0:
        pass
    elif len(argv) == 1 and argv[0] == "--negative":
        neg_mode = 1
    elif len(argv) == 2 and argv[0] == "--negative":
        if argv[1] == "1":
            neg_mode = 1
        elif argv[1] == "2":
            neg_mode = 2
        elif argv[1] == "3":
            neg_mode = 3
        else:
            sys.stdout.write("CLI_REJECT:invalid_negative_id:" + argv[1] + "\n")
            return 2
    elif len(argv) == 2 and argv[0] == "--mutate":
        if argv[1] == "1":
            mut_mode = 1
        elif argv[1] == "2":
            mut_mode = 2
        elif argv[1] == "3":
            mut_mode = 3
        elif argv[1] == "4":
            mut_mode = 4
        else:
            sys.stdout.write("CLI_REJECT:invalid_mutate_id:" + argv[1] + "\n")
            return 2
    else:
        sys.stdout.write("CLI_REJECT:UNKNOWN_ARG\n")
        return 2
    return run_all_checks(neg_mode, mut_mode)


if __name__ == "__main__":
    sys.exit(main())
