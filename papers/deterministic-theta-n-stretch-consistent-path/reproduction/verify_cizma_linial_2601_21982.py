import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv1a_update(h, s):
    for ch in s:
        h ^= ord(ch)
        h = (h * FNV_PRIME) & MASK64
    return h


def build_pq_words(q, neg_mode):
    n = q * q + 1
    words = {}
    ok = True
    for l in range(1, q):
        for g in (1, -1, q, -q):
            y = (l * g) % n
            if y == 0 or y in words:
                ok = False
            words[y] = (g,) * l
    for y in range(1, n):
        if y not in words:
            words[y] = (y,)
    if neg_mode == 1 and q == 5:
        words[4] = (5, 1)
    return n, words, ok


def check_prop24_pq(q, neg_mode):
    n, words, ok = build_pq_words(q, neg_mode)
    if len(words) != n - 1:
        ok = False
    for y, w in words.items():
        # Reversal
        rev = tuple(((-g) % n) if len(w) == 1 and g not in (1, -1, q, -q) else (-g) for g in reversed(w))
        ny = (-y) % n
        if words[ny] != rev:
            ok = False
        # Simplicity & endpoint
        seen = {0}
        cur = 0
        for g in w:
            cur = (cur + g) % n
            if cur in seen:
                ok = False
            seen.add(cur)
        if cur != y:
            ok = False
        # Subword closure
        L = len(w)
        for i in range(L):
            s = 0
            for j in range(i, L):
                s = (s + w[j]) % n
                if words[s] != w[i:j + 1]:
                    ok = False
    return n, ok


def cayley_bfs_dist(q):
    n = q * q + 1
    dist = [-1] * n
    dist[0] = 0
    queue = [0]
    head = 0
    gens = (1, -1, q, -q)
    while head < len(queue):
        u = queue[head]
        head += 1
        du = dist[u]
        for g in gens:
            v = (u + g) % n
            if dist[v] == -1:
                dist[v] = du + 1
                queue.append(v)
    return n, dist


def check_all_pairs_consistency(V, paths):
    # paths[u][v] is tuple of vertices from u to v
    for u in range(V):
        if paths[u][u] != (u,):
            return False
        for v in range(V):
            p = paths[u][v]
            if p[0] != u or p[-1] != v:
                return False
            if tuple(reversed(p)) != paths[v][u]:
                return False
            if len(set(p)) != len(p):
                return False
            L = len(p)
            for i in range(L):
                for j in range(i, L):
                    if paths[p[i]][p[j]] != p[i:j + 1]:
                        return False
    return True


def build_pq_paths(q):
    n, words, _ = build_pq_words(q, 0)
    paths = [[None] * n for _ in range(n)]
    for u in range(n):
        paths[u][u] = (u,)
        for v in range(n):
            if u == v:
                continue
            y = (v - u) % n
            w = words[y]
            seq = [u]
            cur = u
            for g in w:
                cur = (cur + g) % n
                seq.append(cur)
            paths[u][v] = tuple(seq)
    return n, paths


def lift_subdivide_edge(V, paths, u, v):
    # Requires paths[u][v] == (u, v)
    w = V
    V2 = V + 1
    p2 = [[None] * V2 for _ in range(V2)]

    def sub_path(p):
        out = [p[0]]
        for idx in range(len(p) - 1):
            a, b = p[idx], p[idx + 1]
            if (a == u and b == v) or (a == v and b == u):
                out.append(w)
            out.append(b)
        return tuple(out)

    for a in range(V):
        for b in range(V):
            p2[a][b] = sub_path(paths[a][b])
    p2[w][w] = (w,)
    for x in range(V):
        if v in paths[u][x]:
            px = (w,) + p2[v][x]
        else:
            px = (w,) + p2[u][x]
        p2[w][x] = px
        p2[x][w] = tuple(reversed(px))
    return V2, p2


def lift_attach_leaf(V, paths, root):
    z = V
    V2 = V + 1
    p2 = [[None] * V2 for _ in range(V2)]
    for a in range(V):
        for b in range(V):
            p2[a][b] = paths[a][b]
    p2[z][z] = (z,)
    for x in range(V):
        px = (z,) + paths[root][x]
        p2[z][x] = px
        p2[x][z] = tuple(reversed(px))
    return V2, p2


def isqrt(n):
    x = 0
    while (x + 1) * (x + 1) <= n:
        x += 1
    return x


def run_suite(neg_mode):
    passed = 0
    failed = 0
    digest = FNV_OFFSET

    def record(cid, ok, val_str):
        nonlocal passed, failed, digest
        status = "PASS" if ok else "FAIL"
        line = cid + "|" + status + "|" + val_str
        print(line)
        digest = fnv1a_update(digest, line + "\n")
        if ok:
            passed += 1
        else:
            failed += 1

    # SUITE 1 (12 checks): Prop 2.4 well-definedness, disjointness & consistency of P_q
    qs = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 20]
    for q in qs:
        n, ok = check_prop24_pq(q, neg_mode)
        axis_cnt = 4 * (q - 1)
        direct_cnt = (n - 1) - axis_cnt
        record("S1_PROP24_Q" + str(q), ok and direct_cnt == (q - 2) * (q - 2),
               "q=" + str(q) + ",n=" + str(n) + ",axes=" + str(axis_cnt) + ",direct=" + str(direct_cnt))

    # SUITE 2 (12 checks): Exact Cayley BFS metric rho_Cay & exact equality Delta(P_q) = (q - 1) / 2
    for q in qs:
        n, dist = cayley_bfs_dist(q)
        ok = True
        max_num = 0
        max_den = 1
        for l in range(1, q):
            want = l if l < (q + 1 - l) else (q + 1 - l)
            if dist[l] != want:
                ok = False
            if dist[(n - l) % n] != want:
                ok = False
            if dist[(l * q) % n] != want:
                ok = False
            if dist[(n - (l * q) % n) % n] != want:
                ok = False
            # Path length is l, direct distance is want; check 2*l <= (q-1)*want
            if 2 * l > (q - 1) * want:
                ok = False
            if l * max_den > max_num * want:
                max_num = l
                max_den = want
        # Check q-multiplication isometry on all n vertices
        for y in range(n):
            if dist[(q * y) % n] != dist[y]:
                ok = False
        if neg_mode == 2 and q == 6:
            max_num = q
        # Exact stretch equality max_num / max_den == (q - 1) / 2
        stretch_exact = (2 * max_num == (q - 1) * max_den)
        record("S2_CAYLEY_EXACT_Q" + str(q), ok and stretch_exact,
               "q=" + str(q) + ",n=" + str(n) + ",num=" + str(max_num) + ",den=" + str(max_den))

    # SUITE 3 (12 checks): Arbitrary n >= 10 direct-edge extension P_n & Theta(sqrt(n)) sandwich
    ns_ext = [10, 11, 12, 15, 17, 20, 25, 26, 30, 37, 50, 100]
    for n in ns_ext:
        q = isqrt(n - 1)
        n0 = q * q + 1
        extra = n - n0
        ok = (q >= 3) and (n0 <= n) and (extra <= 2 * q)
        # For n <= 20, build full n x n extended path system and check all-pairs consistency!
        checked_full = 0
        if n <= 20:
            _, p0 = build_pq_paths(q)
            paths = [[None] * n for _ in range(n)]
            for u in range(n0):
                for v in range(n0):
                    paths[u][v] = p0[u][v]
            for u in range(n0, n):
                paths[u][u] = (u,)
                for v in range(n):
                    if u != v:
                        paths[u][v] = (u, v)
                        paths[v][u] = (v, u)
            if not check_all_pairs_consistency(n, paths):
                ok = False
            checked_full = 1
        # Check (q - 1)/2 <= 2*sqrt(n) <=> (q - 1)^2 <= 16*n
        if (q - 1) * (q - 1) > 16 * n:
            ok = False
        record("S3_ALLN_N" + str(n), ok,
               "n=" + str(n) + ",q=" + str(q) + ",extra=" + str(extra) + ",full=" + str(checked_full))

    # SUITE 4 (12 checks): Theorem 3 Topological-Minor Closure (subdivision + leaf + submetric)
    # 4a. P_3 (n=10): subdivide edge (0, 1), then subdivide (0, 3), then attach leaf at 2 (3 checks)
    v3, p3 = build_pq_paths(3)
    _, d3 = cayley_bfs_dist(3)
    v3a, p3a = lift_subdivide_edge(v3, p3, 0, 1)
    ok_3a = check_all_pairs_consistency(v3a, p3a)
    record("S4_SUBDIV_P3_E01", ok_3a, "V=" + str(v3a))

    v3b, p3b = lift_subdivide_edge(v3a, p3a, 0, 3)
    ok_3b = check_all_pairs_consistency(v3b, p3b)
    record("S4_SUBDIV_P3_E03", ok_3b, "V=" + str(v3b))

    v3c, p3c = lift_attach_leaf(v3b, p3b, 2)
    ok_3c = check_all_pairs_consistency(v3c, p3c)
    record("S4_LEAF_P3_R2", ok_3c, "V=" + str(v3c))

    # 4b. Submetric stretch inequality on P_3 -> P_3c using integer metric extending rho_Cay
    # Give subdivision vertices distance 1 to each endpoint (triangle inequality: d(u,w)+d(w,v)=2 >= 1=d(u,v))
    # Build shortest-path graph metric on the subdivided 4-regular graph + leaf
    adj_3c = [[] for _ in range(v3c)]
    n3 = 10
    for u in range(n3):
        for g in (1, 9, 3, 7):
            v = (u + g) % n3
            if (u == 0 and v == 1) or (u == 1 and v == 0):
                continue
            if (u == 0 and v == 3) or (u == 3 and v == 0):
                continue
            adj_3c[u].append(v)
    # Add subdivision edges: 10 between 0-1, 11 between 0-3, leaf 12 at 2
    for a, b in ((0, 10), (10, 1), (0, 11), (11, 3), (2, 12)):
        adj_3c[a].append(b)
        adj_3c[b].append(a)
    # Compute all-pairs shortest path metric rho_G on v3c vertices
    rho_G = [[-1] * v3c for _ in range(v3c)]
    for s in range(v3c):
        rho_G[s][s] = 0
        q_bfs = [s]
        hd = 0
        while hd < len(q_bfs):
            cur = q_bfs[hd]
            hd += 1
            for nxt in adj_3c[cur]:
                if rho_G[s][nxt] == -1:
                    rho_G[s][nxt] = rho_G[s][cur] + 1
                    q_bfs.append(nxt)
    # Verify rho_H(P^H_{x,y}) <= rho_G(P^G_{x,y}) for ALL x, y in [0..9] where rho_H = rho_G|_H
    subm_ok = True
    pairs_checked = 0
    for x in range(n3):
        for y in range(n3):
            ph = p3[x][y]
            pg = p3c[x][y]
            len_h = 0
            for idx in range(len(ph) - 1):
                len_h += rho_G[ph[idx]][ph[idx + 1]]
            len_g = 0
            for idx in range(len(pg) - 1):
                len_g += rho_G[pg[idx]][pg[idx + 1]]
            if neg_mode == 3 and x == 0 and y == 2:
                len_h = len_g + 1
            if len_h > len_g:
                subm_ok = False
            pairs_checked += 1
    record("S4_SUBMETRIC_P3", subm_ok and pairs_checked == 100, "pairs=" + str(pairs_checked))

    # 4c. P_4 (n=17): subdivide (0, 1), then attach leaf at 4 (2 checks)
    v4, p4 = build_pq_paths(4)
    v4a, p4a = lift_subdivide_edge(v4, p4, 0, 1)
    record("S4_SUBDIV_P4_E01", check_all_pairs_consistency(v4a, p4a), "V=" + str(v4a))
    v4b, p4b = lift_attach_leaf(v4a, p4a, 4)
    record("S4_LEAF_P4_R4", check_all_pairs_consistency(v4b, p4b), "V=" + str(v4b))

    # 4d. K_4 metric path system: subdivide twice & attach leaf (3 checks)
    pk4 = [[(u,) if u == v else (u, v) for v in range(4)] for u in range(4)]
    vk1, pk1 = lift_subdivide_edge(4, pk4, 0, 1)
    record("S4_SUBDIV_K4_1", check_all_pairs_consistency(vk1, pk1), "V=" + str(vk1))
    vk2, pk2 = lift_subdivide_edge(vk1, pk1, 2, 3)
    record("S4_SUBDIV_K4_2", check_all_pairs_consistency(vk2, pk2), "V=" + str(vk2))
    vk3, pk3 = lift_attach_leaf(vk2, pk2, 4)
    record("S4_LEAF_K4_3", check_all_pairs_consistency(vk3, pk3), "V=" + str(vk3))

    # 4e. C_5 shortest-path system: subdivide twice & attach leaf (3 checks)
    pc5 = [[None] * 5 for _ in range(5)]
    for u in range(5):
        pc5[u][u] = (u,)
        pc5[u][(u + 1) % 5] = (u, (u + 1) % 5)
        pc5[u][(u + 4) % 5] = (u, (u + 4) % 5)
        pc5[u][(u + 2) % 5] = (u, (u + 1) % 5, (u + 2) % 5)
        pc5[u][(u + 3) % 5] = (u, (u + 4) % 5, (u + 3) % 5)
    vc1, pc1 = lift_subdivide_edge(5, pc5, 0, 1)
    record("S4_SUBDIV_C5_1", check_all_pairs_consistency(vc1, pc1), "V=" + str(vc1))
    vc2, pc2 = lift_subdivide_edge(vc1, pc1, 2, 3)
    record("S4_SUBDIV_C5_2", check_all_pairs_consistency(vc2, pc2), "V=" + str(vc2))
    vc3, pc3 = lift_attach_leaf(vc2, pc2, 5)
    record("S4_LEAF_C5_3", check_all_pairs_consistency(vc3, pc3), "V=" + str(vc3))

    # SUITE 5 (12 checks): Exhaustive 2-generator Abelian axis-length optimality & 4-reg obstruction
    # For each n, find max m such that there exist g1, g2 in Z_n with 4m distinct nonzero axis elements
    # {+-l*g1, +-l*g2 : 1 <= l <= m}. By pigeonhole (L+1)^2 > n => m <= isqrt(n) - 1!
    ns_opt = [10, 11, 12, 13, 14, 15, 16, 17, 20, 26]
    for n in ns_opt:
        sq = isqrt(n)
        best_m = 0
        # WLOG test all pairs 1 <= g1 < g2 <= n//2 (covers all unordered generator pairs up to sign)
        for g1 in range(1, n // 2 + 1):
            for g2 in range(g1 + 1, n // 2 + 1):
                # Compute max m for (g1, g2)
                seen = set()
                m_cur = 0
                for l in range(1, sq + 1):
                    vals = (
                        (l * g1) % n,
                        (n - (l * g1) % n) % n,
                        (l * g2) % n,
                        (n - (l * g2) % n) % n,
                    )
                    if 0 in vals or len(set(vals)) < 4:
                        break
                    clash = False
                    for x in vals:
                        if x in seen:
                            clash = True
                            break
                    if clash:
                        break
                    for x in vals:
                        seen.add(x)
                    m_cur = l
                if m_cur > best_m:
                    best_m = m_cur
        # Pigeonhole upper bound: best_m <= sq - 1 always; and if n = q^2 + 1, best_m == q - 1!
        is_q2p1 = (sq * sq + 1 == n)
        ok = (best_m <= sq - 1) and ((not is_q2p1) or (best_m == sq - 1))
        record("S5_OPT2GEN_N" + str(n), ok,
               "n=" + str(n) + ",sq=" + str(sq) + ",max_m=" + str(best_m))

    # 2 checks of the exact 4-regular L-completion axis-collision identity: 1 + (q-m)*q == -m*q (mod q^2+1)
    for q in (4, 6):
        n = q * q + 1
        ok = True
        for m in range(1, q):
            lhs = (1 + (q - m) * q) % n
            rhs = (-m * q) % n
            if lhs != rhs:
                ok = False
        record("S5_OBSTR_4REG_Q" + str(q), ok, "q=" + str(q) + ",n=" + str(n))

    summary = (
        "SUMMARY|PASSED=" + str(passed)
        + "|FAILED=" + str(failed)
        + "|TOTAL=" + str(passed + failed)
        + "|FNV1A_64=" + format(digest, "016x")
    )
    print(summary)
    return 0 if (failed == 0 and passed == 60) else 1


def main():
    neg_mode = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
    sys.exit(run_suite(neg_mode))


if __name__ == "__main__":
    main()
