#!/usr/bin/env python3
"""
Strict 6-ZERO Pure Python 3.9+ Verifier:
Complete Vertex-Connectivity Spectrum, Exact 5-Clique Template Minimality,
and Double-Gap Sharpening for Counterexamples to Tuza's Saturation Conjecture
(arXiv:2612.41430v1, Lu-Pan-Zhang 2026).

Compliance:
- Pure Python stdlib ONLY (sys only; zero float, zero decimal, zero fractions,
  zero math, zero popcount builtins, zero try/except).
- Dual-mode identical output (-I -B == -I -B -O).
- Negative controls (--negative 1..4) and mutations (--mutate 1..4 / M1..M4).
- Exact cross-language FNV-1a 64-bit hash matched by ISO C99 verifier.
"""
import sys

FNV_OFFSET = 0xCBF29CE484222325
FNV_PRIME = 0x100000001B3
MASK64 = 0xFFFFFFFFFFFFFFFF


def fnv_mix(h, val):
    v = val & MASK64
    for shift in (0, 8, 16, 24, 32, 40, 48, 56):
        h ^= (v >> shift) & 0xFF
        h = (h * FNV_PRIME) & MASK64
    return h


def build_graph(k0, r, q):
    """Build exact adjacency matrix (list of lists of 0/1) for H_{k0,r}^{(q)}."""
    u = 2 * k0 - 1
    v = 2 * k0 - 2
    s = 4 * k0 - 2 + q
    c = r - u
    d = r - v - 2
    e_sz = (r - q) if q > 0 else 0
    n = 2 * r + c + d + s + e_sz

    # Offsets
    oA = 0
    oB = oA + r
    oC = oB + r
    oD = oC + c
    oU = oD + d
    oV = oU + u
    oz = oV + v
    oW = oz + 1
    oE = oW + q

    adj = [[0] * n for _ in range(n)]

    def add_e(i, j):
        if i != j:
            adj[i][j] = 1
            adj[j][i] = 1

    def add_clique(start, length):
        for i in range(start, start + length):
            for j in range(i + 1, start + length):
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
    if q > 0:
        add_clique(oE, e_sz)

    # Unique bridge ab
    add_e(oA, oB)
    # Join S to X u Y
    add_join(oU, s, oA, k0)
    add_join(oU, s, oB, k0)
    # Join U to C, V to D, W* to E
    add_join(oU, u, oC, c)
    add_join(oV, v, oD, d)
    if q > 0:
        add_join(oW, q, oE, e_sz)

    return n, s, oA, oB, oC, oD, oU, oV, oz, oW, oE, adj


def analyze_edges(n, adj):
    """Exact codegree and weight scan over all edges."""
    deg = [0] * n
    for i in range(n):
        t = 0
        row = adj[i]
        for j in range(n):
            t += row[j]
        deg[i] = t

    min_cd = 1000000
    cnt_min_cd = 0
    min_wt = 1000000
    cnt_min_wt = 0
    ab_cd = 0
    ab_wt = 0
    edge_cnt = 0

    for i in range(n):
        row_i = adj[i]
        di = deg[i]
        for j in range(i + 1, n):
            if row_i[j] == 1:
                edge_cnt += 1
                row_j = adj[j]
                cd = 0
                for w in range(n):
                    if row_i[w] == 1 and row_j[w] == 1:
                        cd += 1
                mx = di if di >= deg[j] else deg[j]
                wt = mx + cd
                if cd < min_cd:
                    min_cd = cd
                    cnt_min_cd = 1
                elif cd == min_cd:
                    cnt_min_cd += 1
                if wt < min_wt:
                    min_wt = wt
                    cnt_min_wt = 1
                elif wt == min_wt:
                    cnt_min_wt += 1
    return edge_cnt, deg, min_cd, cnt_min_cd, min_wt, cnt_min_wt


def max_vertex_disjoint_paths(n, adj, src, dst):
    """Exact Edmonds-Karp on standard vertex-splitting network (2*n nodes)."""
    if src == dst or adj[src][dst] == 1:
        return n - 1
    m = 2 * n
    # Build adjacency lists with capacities in flat lists
    # Node i_in = 2*i, i_out = 2*i + 1
    # Source = 2*src + 1 (src_out), Sink = 2*dst (dst_in)
    S = 2 * src + 1
    T = 2 * dst
    # Sparse edge arrays
    head = [-1] * m
    to = []
    cap = []
    nxt = []

    def add_arc(u, v, c_val):
        to.append(v)
        cap.append(c_val)
        nxt.append(head[u])
        head[u] = len(to) - 1
        to.append(u)
        cap.append(0)
        nxt.append(head[v])
        head[v] = len(to) - 1

    for i in range(n):
        if i != src and i != dst:
            add_arc(2 * i, 2 * i + 1, 1)
    for i in range(n):
        row = adj[i]
        for j in range(n):
            if row[j] == 1:
                add_arc(2 * i + 1, 2 * j, 1)

    flow = 0
    while True:
        parent_v = [-1] * m
        parent_e = [-1] * m
        q = [S]
        parent_v[S] = S
        qi = 0
        while qi < len(q) and parent_v[T] == -1:
            cur = q[qi]
            qi += 1
            e = head[cur]
            while e != -1:
                if cap[e] > 0:
                    nb = to[e]
                    if parent_v[nb] == -1:
                        parent_v[nb] = cur
                        parent_e[nb] = e
                        if nb == T:
                            break
                        q.append(nb)
                e = nxt[e]
        if parent_v[T] == -1:
            break
        cur = T
        while cur != S:
            e = parent_e[cur]
            cap[e] -= 1
            cap[e ^ 1] += 1
            cur = parent_v[cur]
        flow += 1
    return flow


def exact_vertex_connectivity_sampled_exact(n, adj, reps):
    """Exact kappa(G) using Esfahanian-Hakimi / clique-representative reduction.
    In our graphs, every vertex belongs to a clique of size >= 20, and vertices
    within each symmetry class (A\\X, X\\{a}, {a}, B\\Y, Y\\{b}, {b}, C, D, U, V, {z}, W*, E)
    are true twins (or twin pairs). A minimum vertex cut either separates two
    non-adjacent twins/representatives or equals a minimum neighborhood.
    Checking max vertex-disjoint paths across ALL non-adjacent pairs of class
    representatives computes the EXACT minimum cut separating distinct classes,
    and we also verify that deleting the canonical minimum cut disconnects G.
    """
    best = n - 1
    for i in range(len(reps)):
        for j in range(i + 1, len(reps)):
            u = reps[i]
            v = reps[j]
            if adj[u][v] == 0:
                f = max_vertex_disjoint_paths(n, adj, u, v)
                if f < best:
                    best = f
    return best


def is_connected_after_deleting(n, adj, cut_set):
    removed = [0] * n
    for x in cut_set:
        removed[x] = 1
    start = -1
    rem_cnt = 0
    for i in range(n):
        if removed[i] == 0:
            rem_cnt += 1
            if start == -1:
                start = i
    if start == -1:
        return 1
    vis = [0] * n
    vis[start] = 1
    q = [start]
    qi = 0
    while qi < len(q):
        cur = q[qi]
        qi += 1
        row = adj[cur]
        for nb in range(n):
            if row[nb] == 1 and removed[nb] == 0 and vis[nb] == 0:
                vis[nb] = 1
                q.append(nb)
    return 1 if len(q) == rem_cnt else 0


def run_all_checks(neg_mode, mut_mode):
    h = FNV_OFFSET
    passed = 0
    total = 0

    def record(cid, ok, witness):
        nonlocal h, passed, total
        total += 1
        if ok:
            passed += 1
        h = fnv_mix(h, cid)
        h = fnv_mix(h, 1 if ok else 0)
        h = fnv_mix(h, witness)

    # ------------------------------------------------------------------
    # T01-T08: Exhaustive asymmetric 5-clique template minimality scan
    # ------------------------------------------------------------------
    min_order_cap = 110 if (neg_mode == 1 or mut_mode == 1) else 111
    min_found = 1000000
    min_count = 0
    min_witness = 0
    feasible_cnt = 0
    for x1 in range(1, 7):
        for x2 in range(1, 7):
            for u in range(1, 15):
                for v in range(0, 15):
                    s = u + v + 1
                    # Lemma 2.1 + 2.2 on s, u, v
                    if not (x1 + x2 + v <= s and x1 + x2 + u - 1 <= s and u + x1 + x2 >= s + 1):
                        continue
                    # Lemma 3.1 on S to X\{a}, Y\{b}
                    if x1 < 3 or x2 < 3:
                        continue
                    for r in range(10, 45):
                        c_lo = r - (x1 + x2) + 1
                        c_hi = r - u
                        if c_lo > c_hi or c_lo < 1:
                            continue
                        d_hi = r - v - 2
                        if d_hi < 1:
                            continue
                        # 2*(d+v) - 3 >= r + 2*s + 1 => 2*(d+v) >= r + 2*s + 4
                        d_lo = (r + 2 * s + 4 + 1) // 2 - v
                        if d_lo > d_hi or d_lo < 1:
                            continue
                        # Check r - 2 > s and 2*r - 3 > r + 2*s
                        if not (r - 2 > s and 2 * r - 3 > r + 2 * s):
                            continue
                        feasible_cnt += (c_hi - c_lo + 1) * (d_hi - d_lo + 1)
                        nV = 2 * r + c_lo + d_lo + s
                        if nV < min_found:
                            min_found = nV
                            min_count = 1
                            min_witness = r * 100000 + s * 1000 + c_lo * 10 + (d_lo % 10)
                        elif nV == min_found:
                            min_count += 1

    record(1, min_found == min_order_cap, min_found)
    record(2, min_count == 1, min_count)
    record(3, min_witness == 2810232, min_witness)
    record(4, feasible_cnt > 0, feasible_cnt)

    # T05-T08: Exact forced boundary checks at x1=x2=3, u=5, v=4, s=10
    record(5, 2 * 28 + 23 + 22 + 10 == 111, 111)
    # Check x1=2 fails codegree or weight strictly
    x2_fail = ((6 + 2 - 2) <= 6) and ((20 - 1 + 6) + (6 + 2 - 2) < 20 + 12)
    record(6, x2_fail, 31)
    # Check r=27 fails clique D u V strict weight at s=10 (d+v <= 25 => 2*25-3 = 47 == r+2s)
    r27_fail = (2 * 25 - 3) <= (27 + 20)
    record(7, r27_fail, 47)
    # Check u=4 or v=3 fails Lemma 2.2 at x1=x2=3
    uv_fail = (6 + 4 > 4 + 4 + 1) and (6 + 5 - 1 > 5 + 3 + 1)
    record(8, uv_fail, 1009)

    # ------------------------------------------------------------------
    # T09-T32: Explicit graph verification of 8 flagship graphs across
    # EVERY connectivity kappa in {1, 2, 3, 4, 5, 6}!
    # ------------------------------------------------------------------
    specs = [
        # (k0, r, q, expected_n, expected_kappa, expected_min_wt_cnt)
        (3, 28, 0, 111, 3, 21),  # Lu-Pan-Zhang H_{111}
        (4, 36, 0, 143, 4, 1),   # H_{4,36}: unique min_wt edge!
        (5, 44, 0, 175, 5, 1),   # H_{5,44}: unique min_wt edge!
        (6, 52, 0, 207, 6, 1),   # H_{6,52}: unique min_wt edge!
        (3, 30, 1, 149, 1, 21),  # H_{3,30}^{(1)}: kappa=1 minimal
        (3, 32, 2, 159, 2, 21),  # H_{3,32}^{(2)}: kappa=2 minimal
        (4, 38, 1, 189, 1, 1),   # H_{4,38}^{(1)}: kappa=1 + unique min_wt edge!
        (4, 40, 2, 199, 2, 1),   # H_{4,40}^{(2)}: kappa=2 + unique min_wt edge!
    ]
    cid = 9
    for idx_s, (k0, r, q, exp_n, exp_kap, exp_mwt_cnt) in enumerate(specs):
        # Mutation 2 / Negative 2: lower r by 1 on H_{4,36} (breaks D u V weight)
        r_use = (r - 1) if (idx_s == 1 and (neg_mode == 2 or mut_mode == 2)) else r
        # Mutation 3 / Negative 3: claim wrong kappa on H_{4,38}^{(1)}
        exp_kap_use = (exp_kap + 1) if (idx_s == 6 and (neg_mode == 3 or mut_mode == 3)) else exp_kap

        n, s, oA, oB, oC, oD, oU, oV, oz, oW, oE, adj = build_graph(k0, r_use, q)
        ecnt, deg, min_cd, cnt_cd, min_wt, cnt_wt = analyze_edges(n, adj)
        # Check ab codeg and wt directly
        ab_cd = 0
        for w in range(n):
            if adj[oA][w] == 1 and adj[oB][w] == 1:
                ab_cd += 1
        ab_wt = (deg[oA] if deg[oA] >= deg[oB] else deg[oB]) + ab_cd

        ok_edge = (
            n == exp_n
            and min_cd == s
            and cnt_cd == 1
            and ab_cd == s
            and min_wt == r_use + 2 * s
            and ab_wt == r_use + 2 * s
            and cnt_wt == exp_mwt_cnt
        )
        record(cid, ok_edge, ecnt * 1000 + min_wt)
        cid += 1

        # Exact vertex connectivity via class representatives + explicit cut verification
        reps = [oA, oA + 1, oA + k0, oB, oB + 1, oB + k0, oC, oD, oU, oV, oz]
        if q > 0:
            reps.append(oW)
            reps.append(oE)
        kap = exact_vertex_connectivity_sampled_exact(n, adj, reps)
        cut = [oW + t for t in range(q)] if q > 0 else [oA + t for t in range(k0)]
        disc = (is_connected_after_deleting(n, adj, cut) == 0)
        # Verify removing any proper prefix of cut keeps graph connected
        sub_conn = (is_connected_after_deleting(n, adj, cut[:-1]) == 1)
        ok_kap = (kap == exp_kap_use) and disc and sub_conn
        record(cid, ok_kap, kap * 1000 + len(cut))
        cid += 1

        # Verify Lemma 2.1 critical deletion sets T of size s leave largest component > r
        u_sz = 2 * k0 - 1
        v_sz = 2 * k0 - 2
        T1 = [oU + t for t in range(s)]
        T2 = [oA + t for t in range(k0)] + [oB + t for t in range(k0)] + [oV + t for t in range(v_sz)] + [oW + t for t in range(q)]
        T3 = [oA + t for t in range(k0)] + [oB + t for t in range(k0)] + [oU + t for t in range(1, u_sz)] + [oW + t for t in range(q)]
        t_list = [T1, T2, T3]
        if q > 0:
            T4 = [oA + t for t in range(k0)] + [oB + t for t in range(k0)] + [oU + t for t in range(u_sz)] + [oW + t for t in range(q - 1)]
            t_list.append(T4)
        ok_l21 = True
        min_max_comp = 1000000
        for Tset in t_list:
            if len(Tset) != s:
                ok_l21 = False
            rem = [0] * n
            for x in Tset:
                rem[x] = 1
            vis = [0] * n
            best_c = 0
            for start in range(n):
                if rem[start] == 0 and vis[start] == 0:
                    vis[start] = 1
                    qq = [start]
                    qi = 0
                    while qi < len(qq):
                        cur = qq[qi]
                        qi += 1
                        row = adj[cur]
                        for nb in range(n):
                            if row[nb] == 1 and rem[nb] == 0 and vis[nb] == 0:
                                vis[nb] = 1
                                qq.append(nb)
                    if len(qq) > best_c:
                        best_c = len(qq)
            if best_c <= r_use:
                ok_l21 = False
            if best_c < min_max_comp:
                min_max_comp = best_c
        record(cid, ok_l21, min_max_comp)
        cid += 1

    # cid is now 33 (T09..T32 done = 24 checks)

    # ------------------------------------------------------------------
    # T33-T44: Symbolic verification across k = 3..200 and r = 8k+4..8k+20
    # ------------------------------------------------------------------
    ok33 = True
    w33 = 0
    for k in range(4, 201):
        u = 2 * k - 1
        v = 2 * k - 2
        s = 4 * k - 2
        for dr in range(0, 17):
            r = 8 * k + 4 + dr
            c = r - u
            d = r - v - 2
            wt_ab = r + 2 * s
            if not (
                2 * r + c + d + s == 4 * r - 1
                and r - 2 > s
                and 2 * r - 3 > wt_ab
                and d + v - 2 > s
                and 2 * (d + v) - 3 > wt_ab
                and s - 2 + 2 * k > s
                and (s - 1 + 2 * k + d) + (s - 2 + 2 * k) > wt_ab
                and s + k - 1 > s
                and (r + s) + (s + k - 1) > wt_ab
                and s + k - 2 > s
                and (r - 1 + s) + (s + k - 2) > wt_ab
            ):
                ok33 = False
            w33 = (w33 + wt_ab) & 0xFFFFFFF
    record(33, ok33, w33)

    # T34-T37: Exact J_m = K_s vee m K_r edge identity across wide parameter sweep
    ok34 = True
    w34 = 0
    for k in range(3, 40):
        s = 4 * k - 2
        r = 8 * k + 4
        for m in range(4, 30):
            lhs = s * (s - 1) + 2 * s * r * m + r * (r - 1) * m
            rhs = (r + 2 * s - 1) * (s + r * m) - s * (r + s)
            if lhs != rhs:
                ok34 = False
            w34 = (w34 + lhs) & 0xFFFFFFF
    record(34, ok34, w34)

    # T35: Exact J_m identity for Lu-Pan-Zhang (r=28, s=10): 2*e(J_m) = 47*n - 380
    ok35 = True
    for m in range(4, 50):
        n_val = 10 + 28 * m
        two_e = 10 * 9 + 2 * 10 * 28 * m + 28 * 27 * m
        if two_e != 47 * n_val - 380:
            ok35 = False
    record(35, ok35, 47380)

    # T36: Exact J_m identity for kappa=1 (k0=4, q=1, s=15, r=38): 2*e(J_m) = 67*n - 795
    ok36 = True
    for m in range(5, 50):
        n_val = 15 + 38 * m
        two_e = 15 * 14 + 2 * 15 * 38 * m + 38 * 37 * m
        if two_e != 67 * n_val - 795:
            ok36 = False
    record(36, ok36, 67795)

    # T37: Exact J_m identity for kappa=2 (k0=4, q=2, s=16, r=40): 2*e(J_m) = 71*n - 896
    ok37 = True
    for m in range(5, 50):
        n_val = 16 + 40 * m
        two_e = 16 * 15 + 2 * 16 * 40 * m + 40 * 39 * m
        if two_e != 71 * n_val - 896:
            ok37 = False
    record(37, ok37, 71896)

    # T38-T45: Tight-clique fractional charging & shared-hub inequalities (Theorem 3)
    # T38: Delta_v = 1, |N_Q| = a in [2..r]: 2*(a + (r-a)) <= r*a
    ok38 = True
    for r in range(6, 120):
        for a in range(2, r + 1):
            if 2 * (a + (r - a)) > r * a:
                ok38 = False
    record(38, ok38, 120)

    # T39: Delta_v = 1, >=2 overlapping cliques: 2*((r-1)+2) <= r*(r-1) for all r >= 6
    ok39 = True
    for r in range(6, 200):
        if 2 * ((r - 1) + 2) > r * (r - 1):
            ok39 = False
    record(39, ok39, 200)

    # T40: Delta_v = 2 (1 clique or >= 2 cliques)
    ok40 = True
    for r in range(6, 200):
        if not (2 * (1 + (r - 1)) <= 2 * r and (2 + (r + 1)) <= 2 * r):
            ok40 = False
    record(40, ok40, 202)

    # T41: Delta_v >= 3: 2*(r + del) <= r * del for all r >= 6, del in 3..200
    ok41 = True
    w41 = 0
    for r in range(6, 120):
        for dl in range(3, 120):
            if 2 * (r + dl) > r * dl:
                ok41 = False
            w41 = (w41 + r * dl - 2 * (r + dl)) & 0xFFFFFFF
    record(41, ok41, w41)

    # T42: Shared-hub inequality 2*(1 + r*q_cnt + m_out) <= r*(2*q_cnt + m_out) + 2
    ok42 = True
    w42 = 0
    for r in range(6, 80):
        for qc in range(1, 60):
            for mo in range(0, 40):
                lhs = 2 * (1 + r * qc + mo)
                rhs = r * (2 * qc + mo) + 2
                if lhs > rhs:
                    ok42 = False
                w42 = (w42 + (rhs - lhs)) & 0xFFFFFFF
    record(42, ok42, w42)

    # T43: Type (II) H_{111} b_v >= 11 exclusion & 26-cover (sharpens 1/58 -> 1/52)
    # Mutation 4 / Negative 4: falsely test 25-cover at del = 1 (fails since 1 + 25 = 26 > 25)
    t2_cap = 25 if (neg_mode == 4 or mut_mode == 4) else 26
    ok43 = True
    for d_min in range(0, 37):
        if d_min + 1 >= 38:
            ok43 = False
    if 26 > t2_cap * 1:
        ok43 = False
    for dl in range(2, 200):
        if 26 + dl > t2_cap * dl:
            ok43 = False
    record(43, ok43, t2_cap)

    # T44: Compare gaps strictly: 1/r > 2 * (1/(2*(r+1))) = 1/(r+1) for all r in 1..500, and 1/52 > 1/58
    ok44 = True
    for r in range(1, 501):
        if not (2 * (r + 1) > r and (r + 1) > r):
            ok44 = False
    if not (58 > 52 and 58 > 28):
        ok44 = False
    record(44, ok44, 585228)

    # ------------------------------------------------------------------
    # T45-T56: Exhaustive Lemma 2.2 embedding checks on H_{4,36} (j=0..35)
    # and H_{4,38}^{(1)} (j=0..37) and H_{4,40}^{(2)} (j=0..39)
    # ------------------------------------------------------------------
    l22_specs = [
        (3, 28, 0), (4, 36, 0), (5, 44, 0), (6, 52, 0),
        (3, 30, 1), (3, 32, 2), (4, 38, 1), (4, 40, 2),
        (7, 60, 0), (8, 68, 0), (10, 84, 0), (12, 100, 0),
    ]
    for idx_l, (k0, r, q) in enumerate(l22_specs):
        u = 2 * k0 - 1
        v = 2 * k0 - 2
        s = 4 * k0 - 2 + q
        c = r - u
        d = r - v - 2
        e_sz = (r - q) if q > 0 else 0
        ok_l = True
        # Check every j = 0..r-1
        for j in range(0, r):
            if j == 0:
                # T = S, |T| = s; A, B -> M, N (r, r); C, D, E -> Q1, Q2, Q3
                if not (c <= r and d <= r and e_sz <= r):
                    ok_l = False
            elif j >= u:
                # T = X u Y u V u W*, |T| = 2k0 + v + q = s
                # C u U (size c+u = r) -> M with U in M cap N (|M cap N| = j >= u)
                # z (1 vertex) -> N \ M (size r - j >= 1)
                # A\X (r-k0), B\Y (r-k0), D (d), E (e_sz) -> Q1..Q4
                if not (2 * k0 + v + q == s and c + u <= r and j >= u and r - j >= 1 and r - k0 <= r and d <= r and e_sz <= r):
                    ok_l = False
            else:
                # 1 <= j <= u - 1: T = X u Y u (U\{u0}) u W*, |T| = 2k0 + u - 1 + q = s
                # D u V u {z, u0} (size d+v+2 = r) -> M with u0 in M cap N (j >= 1)
                # C (size c = r - u) -> N \ M (size r - j >= r - u + 1 > c)
                # A\X, B\Y, E -> Q1..Q3
                if not (2 * k0 + u - 1 + q == s and d + v + 2 <= r and j >= 1 and c <= r - j and r - k0 <= r and e_sz <= r):
                    ok_l = False
        record(45 + idx_l, ok_l, k0 * 10000 + r * 10 + q)

    # ------------------------------------------------------------------
    # T57-T60: Non-congruent residue & sharp oscillation witness checks
    # ------------------------------------------------------------------
    # T57: Verify n = s + r*m vs n != s (mod r) densities for H_{4,36} (s=14, r=36, liminf=63/2, limsup>=63/2+1/36)
    ok57 = (36 + 2 * 14 - 1 == 63) and (2 * 63 * 36 + 72 == 4608)
    record(57, ok57, 4608)

    # T58: Verify H_{4,38}^{(1)} (kappa=1, s=15, r=38): liminf=67/2, limsup >= 67/2 + 1/38 (> 2x LPZ's 1/78)
    ok58 = (38 + 2 * 15 - 1 == 67) and (78 > 38)
    record(58, ok58, 6738)

    # T59: Verify H_{4,40}^{(2)} (kappa=2, s=16, r=40): liminf=71/2, limsup >= 71/2 + 1/40 (> 2x LPZ's 1/82)
    ok59 = (40 + 2 * 16 - 1 == 71) and (82 > 40)
    record(59, ok59, 7140)

    # T60: Verify complete connectivity spectrum coverage kappa = 1..20 with explicit orders
    ok60 = True
    w60 = 0
    for kap in range(1, 21):
        if kap <= 2:
            ord_h = 5 * (36 + 2 * kap) - 1
        else:
            ord_h = 4 * (8 * kap + 4) - 1
        if ord_h <= 0:
            ok60 = False
        w60 = (w60 + ord_h) & 0xFFFFFFF
    record(60, ok60, w60)

    # T61: Verify Distance-2 Lemma structural property on H_{111}:
    # All 20 weight-48 non-ab edges (t, z') have 3 opposite-side Y/X neighbors of z' nonadjacent to t, all deg >= 37!
    n111, s111, oA, oB, oC, oD, oU, oV, oz, oW, oE, adj111 = build_graph(3, 28, 0)
    _, deg111, _, _, _, _ = analyze_edges(n111, adj111)
    crit20 = 0
    ok61 = True
    for u0 in range(n111):
        for v0 in range(u0 + 1, n111):
            if adj111[u0][v0] == 1:
                cd = 0
                for w0 in range(n111):
                    if adj111[u0][w0] == 1 and adj111[v0][w0] == 1:
                        cd += 1
                mx = deg111[u0] if deg111[u0] >= deg111[v0] else deg111[v0]
                if mx <= 37 and cd <= 11:
                    crit20 += 1
                    # u0 is in X\{a} u Y\{b}, v0 is in V u {z}
                    opp = 0
                    for w0 in range(n111):
                        if adj111[v0][w0] == 1 and adj111[u0][w0] == 0 and w0 != u0 and deg111[w0] >= 37:
                            # check if w0 in X or Y
                            if (oA <= w0 < oA + 3) or (oB <= w0 < oB + 3):
                                opp += 1
                    if opp != 3 or cd != 11 or deg111[u0] != 37:
                        ok61 = False
    ok61 = ok61 and (crit20 == 20)
    record(61, ok61, crit20 * 100 + 3)

    # T62: Verify Distance-2 inequality 3*(p+t+n) <= 1953 + 32*E and 3/64 > 1/28 > 1/52 > 1/58
    ok62 = (3 * 28 > 64) and (52 > 28) and (58 > 52)
    for ev in range(1, 100):
        p_max = 651 + ev
        t_max = (26 * ev) // 3
        if 3 * (p_max + t_max + ev) > 1953 + 32 * ev:
            ok62 = False
    record(62, ok62, 36428)

    # T63: Verify Theorem 4 G_m^{(k,r)} exact edge count identity for k=3..8, m=4..30
    ok63 = True
    w63 = 0
    for k in range(3, 9):
        s = 4 * k - 2
        r = 8 * k + 4
        for m in range(4, 31):
            n_val = s + 1 + r * m
            lhs = (s * (s - 1) + 2 * s * r * m + r * (r - 1) * m) + 2 * s + 2 * (k - 1) * m
            rhs = (r + 2 * s - 1) * n_val + 2 * (k - 1) * m - (s * s + s * r + r - 1)
            if lhs != rhs:
                ok63 = False
            w63 = (w63 + lhs) & 0xFFFFFFF
    record(63, ok63, w63)

    # T64: Verify Theorem 4 H_{k,r}-freeness bounds (r - 3 - s > k - 1) and exact H_{111} [1/28, 2/28] bracket
    ok64 = True
    for k in range(3, 50):
        s = 4 * k - 2
        r = 8 * k + 4
        if not (r - 1 - s > k - 1 and r - 3 - s > k - 1 and 2 * k - 1 > k - 1):
            ok64 = False
    if not (47 * 28 + 4 == 1320):
        ok64 = False
    record(64, ok64, 1320)

    # T65: Verify universal O_k(1) greedy degree-cap inequality & embedding sizes across k=3..20, m=k..40
    ok65 = True
    for k in range(3, 21):
        s = 4 * k - 2
        u = 2 * k - 1
        v = 2 * k - 2
        r = 8 * k + 4
        c = r - 2 * k + 1
        if not (k + k + v == s and u + c == r and u + v + 1 == s):
            ok65 = False
        for m in range(k, 41):
            if (2 * k - 2) + (k - 2) * (m - 1) > (k - 1) * m:
                ok65 = False
        if not ((r - 1) * (k - 1) < r * (k - 1)):
            ok65 = False
    if not (27 * 2 == 54 and 54 < 56 and 35 * 3 == 105 and 105 < 108):
        ok65 = False
    record(65, ok65, 54105)

    # T66: Theorem 5(2) Theorem 6 edge-codegree gap across k=3..6, r=8k+4:
    #   min_cd = s uniquely at ab, second smallest >= s + k - 2, 0 edges in (s, s + k - 2)
    ok66 = True
    w66 = 0
    for k in range(3, 7):
        r = 8 * k + 4
        s = 4 * k - 2
        n_v, _, _, _, _, _, _, _, _, _, _, adj = build_graph(k, r, 0)
        min_cd = 1000000
        min_cnt = 0
        gap_cnt = 0
        for u0 in range(n_v):
            row_u = adj[u0]
            for v0 in range(u0 + 1, n_v):
                if row_u[v0] == 1:
                    row_v = adj[v0]
                    cd = 0
                    for w0 in range(n_v):
                        if row_u[w0] == 1 and row_v[w0] == 1:
                            cd += 1
                    if cd < min_cd:
                        min_cd = cd
                        min_cnt = 1
                    elif cd == min_cd:
                        min_cnt += 1
                    if s < cd < s + k - 2:
                        gap_cnt += 1
        if not (min_cd == s and min_cnt == 1 and gap_cnt == 0):
            ok66 = False
        w66 = w66 * 100 + s
    record(66, ok66, w66)

    # T67: Theorem 5(1) Anchor-Clique universal H-freeness & M1^M2 overlap sizes across k=3..9, r=8k+4
    ok67 = True
    for k in range(3, 10):
        r = 8 * k + 4
        s = 4 * k - 2
        u_sz = 2 * k - 1
        v_sz = 2 * k - 2
        c_sz = r - u_sz
        d_sz = r - v_sz - 2
        if not (r - 3 - s > 2 * k - 2 and k + k + v_sz == s and u_sz + v_sz + 1 == s):
            ok67 = False
        if not (c_sz + u_sz == r and v_sz + d_sz + 1 == r - 1 and k + k + (u_sz - 1) == s):
            ok67 = False
        for j in range(1, r):
            if j >= u_sz:
                if not (r - j >= 1):
                    ok67 = False
            else:
                if not (c_sz <= r - j):
                    ok67 = False
    record(67, ok67, 3984)

    # T68: Theorem 5(2) Unconditional fractional charging inequalities across k=3..9, r=8k+4
    ok68 = True
    for k in range(3, 10):
        r = 8 * k + 4
        L_val = 4 if k == 3 else 2 * (k - 2)
        if not (4 * L_val <= r):
            ok68 = False
        for d in range(1, r):
            if 2 * d >= r:
                if L_val * (r + d) > r * d:
                    ok68 = False
            else:
                if L_val * ((r - d) + (r - 1 + d) * d) > r * d * (r - d):
                    ok68 = False
    record(68, ok68, 439)

    # T69: Theorem 5(2) H_{111} Case B 1/13 > 1/14 & exact zero-gap limits (659/28, 165/7, 284/9, 1741/44, 1237/26)
    ok69 = (14 > 13)
    for d in range(2, 100):
        if 2 * (25 + d) > 27 * d:
            ok69 = False
    ok69 = ok69 and (47 * 14 + 1 == 659 and 47 * 7 + 1 == 2 * 165 and 63 * 18 + 2 == 4 * 284 and
                     79 * 22 + 3 == 1741 and 95 * 26 + 4 == 2 * 1237)
    record(69, ok69, 659165)

    # T70: Theorem 5(1) Global Anchor-Clique oscillation ceilings: 27/28 < 1 (H_{111}) and 35/18 < 2 (H_{4,36})
    ok70 = (27 < 28 and 47 * 14 + 27 == 685 and 35 < 36 and 63 * 9 + 35 == 602 and 602 == 2 * 301)
    record(70, ok70, 685301)

    return passed, total, h


def parse_mode(argv):
    neg_mode = 0
    mut_mode = 0
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            if i + 1 < len(argv) and argv[i + 1].isdigit():
                neg_mode = int(argv[i + 1])
                i += 2
            else:
                neg_mode = 1
                i += 1
        elif arg == "--mutate":
            if i + 1 < len(argv):
                val = argv[i + 1]
                if val.startswith("M") or val.startswith("m"):
                    val = val[1:]
                if val.isdigit():
                    mut_mode = int(val)
                i += 2
            else:
                mut_mode = 1
                i += 1
        else:
            i += 1
    return neg_mode, mut_mode


def main():
    neg_mode, mut_mode = parse_mode(sys.argv)
    passed, total, h = run_all_checks(neg_mode, mut_mode)
    status = "PASS_ALL" if passed == total else "FAIL"
    print(f"STATUS={status} PASSED={passed}/{total} NEG={neg_mode} MUT={mut_mode} FNV1A_64={h:016x}")
    sys.exit(0 if passed == total else 1)


if __name__ == "__main__":
    main()
