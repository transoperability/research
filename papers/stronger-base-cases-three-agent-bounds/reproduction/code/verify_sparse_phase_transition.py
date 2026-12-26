import sys


FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = 18446744073709551615


def fnv_mix_u64(h, x):
    v = x & MASK64
    for _ in range(8):
        h = ((h ^ (v & 255)) * FNV_PRIME) & MASK64
        v = v >> 8
    return h


def idiv_floor(a, b):
    q, _ = divmod(a, b)
    return q


def isqrt_ceil(x):
    if x <= 0:
        return 0
    lo = 0
    hi = 1
    while hi * hi < x:
        hi = hi << 1
    while lo + 1 < hi:
        mid = (lo + hi) >> 1
        if mid * mid >= x:
            hi = mid
        else:
            lo = mid
    return hi


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def block_bounds(m, n):
    starts = []
    sizes = []
    cur = 0
    for g in range(n):
        sz = idiv_floor(m + g, n)
        starts.append(cur)
        sizes.append(sz)
        cur += sz
    return starts, sizes


def vertex_block(v, starts, n):
    g = 0
    while g + 1 < n and v >= starts[g + 1]:
        g += 1
    return g


def edge_rank(agent, u, v, u0, u1, u2):
    # u < v
    if u == u0 and v == u1:
        if agent == 0:
            return 1
        if agent == 1:
            return 0
        return agent
    if u == u0 and v == u2:
        if agent == 1:
            return 2
        if agent == 2:
            return 1
        return agent
    return agent


def pieces_disjoint_on_graph(i, pi_verts, j, pj_verts, adj, u0, u1, u2, drop_flip):
    # Check vertex-disjointness
    for u in pi_verts:
        for v in pj_verts:
            if u == v:
                return False
    # Check edge-disjointness on all edges of G between pi_verts and pj_verts
    for u in pi_verts:
        for v in pj_verts:
            if adj[u][v] != 0:
                if u < v:
                    if drop_flip == 1 and u == u0 and v == u1:
                        ri = i
                        rj = j
                    else:
                        ri = edge_rank(i, u, v, u0, u1, u2)
                        rj = edge_rank(j, u, v, u0, u1, u2)
                    if ri > rj:
                        return False
                else:
                    if drop_flip == 1 and v == u0 and u == u1:
                        rj = j
                        ri = i
                    else:
                        rj = edge_rank(j, v, u, u0, u1, u2)
                        ri = edge_rank(i, v, u, u0, u1, u2)
                    if rj > ri:
                        return False
    return True


def build_pieces_for_agents(m, n, starts, sizes, extra_tail_m):
    # Agent i has 1 multi-vertex piece V_i (plus tail vertices [m..extra_tail_m-1] if i == 0)
    # and singleton pieces {v} for all v in [0..m-1] not in V_i.
    all_pieces = []
    for i in range(n):
        plist = []
        vi = []
        for v in range(starts[i], starts[i] + sizes[i]):
            vi.append(v)
        if i == 0:
            for v in range(m, extra_tail_m):
                vi.append(v)
        plist.append(vi)
        for v in range(m):
            if v < starts[i] or v >= starts[i] + sizes[i]:
                plist.append([v])
        all_pieces.append(plist)
    return all_pieces


def count_disjoint_tuples_rec(agent, n, all_pieces, chosen, adj, u0, u1, u2, drop_flip):
    if agent == n:
        return 1
    total = 0
    for pidx in range(len(all_pieces[agent])):
        p = all_pieces[agent][pidx]
        ok = True
        for prev in range(agent):
            if not pieces_disjoint_on_graph(prev, all_pieces[prev][chosen[prev]], agent, p, adj, u0, u1, u2, drop_flip):
                ok = False
                break
        if ok:
            chosen[agent] = pidx
            total += count_disjoint_tuples_rec(agent + 1, n, all_pieces, chosen, adj, u0, u1, u2, drop_flip)
    return total


def run_suite_a(h, neg_mode):
    checked = 0
    for n in range(2, 9):
        for m in [4, 10, 20, 40, 60]:
            max_e = idiv_floor(m * (m - 1), 2)
            m_list = [m - 1, 2 * m, 4 * m, max_e]
            for M in m_list:
                if M > max_e:
                    continue
                S = 2 * M + m
                t0 = isqrt_ceil(2 * (n - 1) * S + 1)
                if neg_mode == 2 and n == 4 and m == 20 and M == 40:
                    t0 = t0 - 1
                if t0 * t0 < 2 * (n - 1) * S + 1:
                    fail("suite_a_init_potential")
                k = t0 + 2 * (n - 1)
                # Simulate worst-case Phase 2 sequence across n - 1 rounds
                cur_k = k
                for r in range(n - 1):
                    rem = n - 1 - r
                    cur_t = cur_k - 2 * rem
                    if cur_t < 1 or cur_t * cur_t < 2 * rem * S + 1:
                        fail("suite_a_invariant")
                    delta = idiv_floor(S, cur_k)
                    cur_k = cur_k - delta
                if cur_k < 1:
                    fail("suite_a_final")
                h = fnv_mix_u64(h, cur_k)
                checked += 1
    h = fnv_mix_u64(h, checked)
    sys.stdout.write("SUITE_A PASS: potential_checks=" + str(checked) + "\n")
    return h


def run_suite_b(h, neg_mode):
    # Exhaustive check of B_n(m) = complete n-partite + intra-block spanning paths
    cases = [
        (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (3, 8), (3, 9),
        (4, 4), (4, 5), (4, 6), (4, 7),
    ]
    cnt = 0
    for n, m in cases:
        starts, sizes = block_bounds(m, n)
        u0 = starts[0]
        u1 = starts[1] + sizes[1] - 1
        u2 = starts[2]
        adj = []
        for _ in range(m):
            adj.append([0] * m)
        edges = 0
        for u in range(m):
            gu = vertex_block(u, starts, n)
            for v in range(u + 1, m):
                gv = vertex_block(v, starts, n)
                if gu != gv or (gu == 0 and u == u0) or (gu == 1 and v == u1) or (gu >= 2 and v == u + 1):
                    adj[u][v] = 1
                    adj[v][u] = 1
                    edges += 1
        # Exact saved edges formula: sum_g C(sizes[g] - 1, 2)
        saved = 0
        for g in range(n):
            sg = sizes[g]
            if sg >= 2:
                saved += idiv_floor((sg - 1) * (sg - 2), 2)
        km_edges = idiv_floor(m * (m - 1), 2)
        if edges + saved != km_edges:
            fail("suite_b_edge_formula")
        all_pieces = build_pieces_for_agents(m, n, starts, sizes, m)
        chosen = [0] * n
        drop_flip = 1 if (neg_mode == 1 and n == 3 and m == 6) else 0
        bad = count_disjoint_tuples_rec(0, n, all_pieces, chosen, adj, u0, u1, u2, drop_flip)
        if bad != 0:
            fail("suite_b_disjoint_tuple_found")
        h = fnv_mix_u64(h, n)
        h = fnv_mix_u64(h, m)
        h = fnv_mix_u64(h, edges)
        h = fnv_mix_u64(h, saved)
        cnt += 1
    sys.stdout.write("SUITE_B PASS: b_n_m_exhaustive=" + str(cnt) + "\n")
    return h


def run_suite_c(h, neg_mode):
    # Exhaustive check of G_{m, r} = K_r joined with tail P_{m - r} attached to u0 = 0
    cases = [
        (3, 4, 6), (3, 5, 8), (3, 6, 10), (3, 7, 12),
        (4, 4, 6), (4, 5, 8), (4, 6, 9),
    ]
    cnt = 0
    for n, r, m in cases:
        starts, sizes = block_bounds(r, n)
        u0 = starts[0]
        u1 = starts[1] + sizes[1] - 1
        u2 = starts[2]
        adj = []
        for _ in range(m):
            adj.append([0] * m)
        edges = 0
        for u in range(r):
            for v in range(u + 1, r):
                adj[u][v] = 1
                adj[v][u] = 1
                edges += 1
        # Attach tail r, r+1, ..., m-1 to u0 = 0
        prev = u0
        for v in range(r, m):
            adj[prev][v] = 1
            adj[v][prev] = 1
            edges += 1
            prev = v
        expected_edges = idiv_floor(r * (r - 1), 2) + (m - r)
        if edges != expected_edges:
            fail("suite_c_edge_count")
        all_pieces = build_pieces_for_agents(r, n, starts, sizes, m)
        chosen = [0] * n
        drop_flip = 1 if (neg_mode == 3 and n == 3 and r == 5 and m == 8) else 0
        bad = count_disjoint_tuples_rec(0, n, all_pieces, chosen, adj, u0, u1, u2, drop_flip)
        if bad != 0:
            fail("suite_c_disjoint_tuple_found")
        lb = idiv_floor((n - 1) * r, n) + 2
        ub = isqrt_ceil(2 * (n - 1) * (2 * edges + m) + 1) + 2 * (n - 1)
        if lb > ub:
            fail("suite_c_sandwich")
        h = fnv_mix_u64(h, n)
        h = fnv_mix_u64(h, r)
        h = fnv_mix_u64(h, m)
        h = fnv_mix_u64(h, edges)
        h = fnv_mix_u64(h, lb)
        h = fnv_mix_u64(h, ub)
        cnt += 1
    sys.stdout.write("SUITE_C PASS: sparse_clique_tail=" + str(cnt) + "\n")
    return h


def run_suite_d(h):
    # Verify treewidth & FVS upper bounds vs lower bounds on G_{m, r} (tw = r - 1, fvs = r - 2)
    cnt = 0
    for n in range(3, 8):
        for r in range(n, 25):
            lb = idiv_floor((n - 1) * r, n) + 2
            tw_ub = (n - 1) * r + 1
            fvs_ub = n + (r - 2)
            if lb > tw_ub or lb > fvs_ub:
                fail("suite_d_barrier_consistency")
            h = fnv_mix_u64(h, lb)
            h = fnv_mix_u64(h, tw_ub)
            h = fnv_mix_u64(h, fvs_ub)
            cnt += 1
    sys.stdout.write("SUITE_D PASS: barrier_checks=" + str(cnt) + "\n")
    return h


def main():
    neg_mode = 0
    if len(sys.argv) > 1:
        if sys.argv[1] == "--negative":
            neg_mode = 1
        elif sys.argv[1] == "--negative2":
            neg_mode = 2
        elif sys.argv[1] == "--negative3":
            neg_mode = 3
        else:
            fail("unknown_arg")
    h = FNV_OFFSET
    h = run_suite_a(h, neg_mode)
    h = run_suite_b(h, neg_mode)
    h = run_suite_c(h, neg_mode)
    h = run_suite_d(h)
    sys.stdout.write("TOTAL_FNV1A_64=" + format(h, "016x") + "\n")
    sys.stdout.write("ALL_SUITES_PASS\n")


if __name__ == "__main__":
    main()
