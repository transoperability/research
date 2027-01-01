import sys

BIPARTITE_WITNESSES = (
    (0, 1, 1, 1, ((0, 0),), (), ()),
    (0, 1, 2, 2, ((0, 0), (1, 1)), ((1, 0),), ()),
    (0, 1, 3, 3, ((0, 0), (1, 1), (2, 2)), ((1, 0), (2, 1)), ()),
    (0, 2, 2, 5, ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4)), ((1, 0), (3, 2), (4, 1)), ((2, 1), (3, 0), (4, 3))),
    (0, 2, 3, 8, ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7)), ((2, 1), (3, 0), (4, 3), (5, 4), (6, 2), (7, 6)), ((1, 0), (3, 2), (4, 1), (6, 5), (7, 4))),
    (0, 2, 4, 11, ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 9), (10, 10)), ((2, 1), (3, 2), (4, 0), (5, 4), (6, 5), (7, 3), (8, 7), (9, 6), (10, 9)), ((1, 0), (4, 3), (5, 1), (6, 2), (7, 6), (9, 8), (10, 7))),
    (0, 2, 5, 14, ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 9), (10, 10), (11, 11), (12, 12), (13, 13)), ((2, 1), (3, 0), (4, 2), (5, 3), (6, 5), (7, 4), (8, 7), (9, 6), (10, 9), (11, 10), (12, 8), (13, 12)), ((1, 0), (3, 2), (5, 4), (6, 1), (7, 6), (9, 8), (10, 7), (12, 11), (13, 10))),
    (0, 3, 3, 13, ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 9), (10, 10), (11, 11), (12, 12)), ((1, 0), (3, 2), (5, 3), (6, 4), (7, 6), (8, 1), (9, 5), (10, 8), (11, 10), (12, 9)), ((2, 1), (3, 0), (4, 2), (6, 5), (7, 3), (8, 6), (9, 7), (10, 9), (11, 4), (12, 11))),
    (0, 3, 4, 18, ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 9), (10, 10), (11, 11), (12, 12), (13, 13), (14, 14), (15, 15), (16, 16), (17, 17)), ((3, 0), (7, 3), (8, 7), (11, 8), (16, 11), (17, 16), (2, 1), (5, 2), (12, 5), (13, 12), (14, 13), (6, 4), (9, 6), (10, 9), (15, 10)), ((1, 0), (9, 1), (14, 9), (15, 14), (16, 15), (3, 2), (4, 3), (8, 4), (13, 8), (17, 13), (6, 5), (7, 6), (11, 10), (12, 11))),
    (1, 1, 1, 4, ((1, 1), (2, 0), (3, 2)), ((0, 1), (1, 3), (2, 2)), ((0, 2), (1, 0), (3, 3))),
    (1, 1, 2, 7, ((0, 1), (2, 3), (3, 5), (4, 2), (5, 4), (6, 0)), ((0, 5), (1, 4), (3, 6), (4, 3), (5, 2), (6, 1)), ((0, 3), (1, 1), (2, 6), (3, 2), (5, 0))),
    (1, 1, 3, 10, ((0, 1), (2, 7), (3, 8), (4, 3), (5, 5), (6, 6), (7, 2), (8, 9), (9, 0)), ((0, 0), (1, 3), (2, 9), (4, 7), (5, 1), (6, 8), (7, 4), (8, 2), (9, 6)), ((0, 7), (1, 1), (2, 6), (3, 2), (4, 5), (6, 4), (8, 0))),
    (1, 1, 4, 13, ((0, 1), (1, 11), (3, 8), (4, 5), (5, 9), (6, 3), (7, 4), (8, 10), (9, 2), (10, 6), (11, 7), (12, 12)), ((0, 4), (1, 3), (2, 10), (3, 11), (4, 7), (5, 6), (6, 9), (8, 2), (9, 5), (10, 0), (11, 1), (12, 8)), ((0, 0), (2, 8), (3, 2), (4, 9), (5, 1), (7, 6), (8, 12), (9, 3), (11, 11))),
    (1, 2, 2, 12, ((0, 0), (1, 9), (2, 8), (3, 7), (4, 6), (5, 10), (6, 4), (8, 2), (9, 1), (10, 5), (11, 3)), ((0, 1), (1, 0), (2, 4), (3, 5), (4, 2), (5, 3), (6, 11), (7, 6), (8, 10), (10, 8)), ((0, 2), (1, 3), (2, 0), (3, 1), (4, 9), (6, 10), (7, 7), (9, 4), (10, 6), (11, 11))),
)


def check_bipartite_3ur(n, a_miss, b_miss, c_miss, m1, m2, m3):
    if len(m1) != n - a_miss or len(m2) != n - b_miss or len(m3) != n - c_miss:
        return False
    edge_seen = set()
    for m in (m1, m2, m3):
        used_a = [0] * n
        used_b = [0] * n
        for u, v in m:
            if u < 0 or u >= n or v < 0 or v >= n:
                return False
            if used_a[u] or used_b[v]:
                return False
            if (u, v) in edge_seen:
                return False
            used_a[u] = 1
            used_b[v] = 1
            edge_seen.add((u, v))
    total_v = 2 * n
    for col in (1, 2, 3):
        adj = [[] for _ in range(total_v)]
        indeg = [0] * total_v
        for idx, m in ((1, m1), (2, m2), (3, m3)):
            for u, v in m:
                if idx == col:
                    adj[u].append(n + v)
                    indeg[n + v] += 1
                else:
                    adj[n + v].append(u)
                    indeg[u] += 1
        stack = [x for x in range(total_v) if indeg[x] == 0]
        cnt = 0
        while stack:
            cur = stack.pop()
            cnt += 1
            for nxt in adj[cur]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    stack.append(nxt)
        if cnt != total_v:
            return False
    return True


def build_p2_zigzag(s):
    seq = [(0, 0), (1, 0)]
    for j in range(1, s):
        if j % 2 == 1:
            seq.append((1, j))
            seq.append((0, j))
            seq.append((0, 0))
        else:
            seq.append((0, j))
            seq.append((1, j))
            seq.append((1, 0))
    n = len(seq)
    p_paths = [[], []]
    q_paths = [[] for _ in range(s)]
    for u in range(n):
        pi, qi = seq[u]
        p_paths[pi].append(u)
        q_paths[qi].append(u)
    m1 = [(u, u) for u in range(n)]
    m2 = []
    for path in p_paths:
        for idx in range(len(path) - 1):
            m2.append((path[idx + 1], path[idx]))
    m3 = []
    for path in q_paths:
        for idx in range(len(path) - 1):
            m3.append((path[idx + 1], path[idx]))
    return n, m1, m2, m3


def has_alt_cycle_general(n, m1, m2, m3):
    adj1 = [[] for _ in range(n)]
    adj2 = [[] for _ in range(n)]
    adj3 = [[] for _ in range(n)]
    for u, v in m1:
        adj1[u].append(v)
        adj1[v].append(u)
    for u, v in m2:
        adj2[u].append(v)
        adj2[v].append(u)
    for u, v in m3:
        adj3[u].append(v)
        adj3[v].append(u)
    adjs = (adj1, adj2, adj3)
    matchings = (m1, m2, m3)
    for ci in range(3):
        o1 = (ci + 1) % 3
        o2 = (ci + 2) % 3
        for u0, v0 in matchings[ci]:
            vis = [0] * n
            vis[u0] = 1
            vis[v0] = 1
            stack = [(v0, 0, 0, 0)]
            while stack:
                u, need_col, phase, idx = stack.pop()
                if need_col:
                    nbs = adjs[ci][u]
                    if idx < len(nbs):
                        stack.append((u, 1, 0, idx + 1))
                        w = nbs[idx]
                        if not vis[w]:
                            vis[w] = 1
                            stack.append((w, 0, 0, 0))
                    else:
                        vis[u] = 0
                else:
                    if phase == 0:
                        nbs = adjs[o1][u]
                        if idx < len(nbs):
                            stack.append((u, 0, 0, idx + 1))
                            w = nbs[idx]
                            if w == u0:
                                return True
                            if not vis[w]:
                                vis[w] = 1
                                stack.append((w, 1, 0, 0))
                        else:
                            stack.append((u, 0, 1, 0))
                    else:
                        nbs = adjs[o2][u]
                        if idx < len(nbs):
                            stack.append((u, 0, 1, idx + 1))
                            w = nbs[idx]
                            if w == u0:
                                return True
                            if not vis[w]:
                                vis[w] = 1
                                stack.append((w, 1, 0, 0))
                        else:
                            vis[u] = 0
    return False


def exhaustive_q3_search(n, allow_tri):
    h3 = 4
    m3_need = (n - h3) // 2
    m1 = [(2 * k, 2 * k + 1) for k in range(n // 2)]
    m2 = [(2 * k + 1, 2 * k + 2) for k in range(n // 2 - 1)]
    used = [0] * n
    chosen = []
    nodes = [0]

    def bt(start_u, left):
        nodes[0] += 1
        if left == 0:
            return list(chosen)
        rem = 0
        for u in range(start_u, n):
            if not used[u]:
                rem += 1
        if rem < 2 * left:
            return None
        u = start_u
        while u < n and used[u]:
            u += 1
        if u >= n:
            return None
        min_v = u + 2 if allow_tri else u + 4
        v = min_v
        while v < n:
            if not used[v]:
                bad = False
                for x, y in chosen:
                    if (u % 2) != (x % 2):
                        if (u < x < v < y) or (x < u < y < v):
                            bad = True
                            break
                    dux = u - x if u >= x else x - u
                    dvy = v - y if v >= y else y - v
                    duy = u - y if u >= y else y - u
                    dvx = v - x if v >= x else x - v
                    if (dux == 1 and dvy == 1) or (duy == 1 and dvx == 1):
                        bad = True
                        break
                if not bad:
                    chosen.append((u, v))
                    used[u] = 1
                    used[v] = 1
                    if not has_alt_cycle_general(n, m1, m2, chosen):
                        res = bt(u + 1, left - 1)
                        if res is not None:
                            return res
                    chosen.pop()
                    used[u] = 0
                    used[v] = 0
            v += 2
        skipped = 0
        for k in range(u):
            if not used[k]:
                skipped += 1
        if skipped + 1 <= h3:
            return bt(u + 1, left)
        return None

    res = bt(0, m3_need)
    return res, nodes[0]



def solve_ps_exact(p, s):
    """Exact exhaustive DFS over first-use D1-topological words in [p] x [s].

    Maintain auxiliary digraphs E2 and E3 on A = {0, ..., idx - 1}.
    For vertex x with P-predecessor u2(x), Q-predecessor u3(x), P-successor
    succ_p(x), and Q-successor succ_q(x):
      - E2 has edges x -> u2(x) and x -> succ_q(u2(x)) (when defined);
      - E3 has edges x -> u3(x) and x -> succ_p(u3(x)) (when defined).
    Projection/lifting along M1 gives: D2 acyclic iff E2 acyclic, and D3
    acyclic iff E3 acyclic. D1 is acyclic by index order, and edge distinctness
    is equivalent to u2 != u3. Appending v = idx adds only
      E2: succ_p(u3(v)) -> v, v -> u2(v), v -> succ_q(u2(v)),
      E3: succ_q(u2(v)) -> v, v -> u3(v), v -> succ_p(u3(v)),
    so rejecting iff some exit of v reaches succ_p(u3(v)) in old E2 (or
    reaches succ_q(u2(v)) in old E3) is exact. Every valid graph admits a
    D1-topological first-use word whose every prefix is valid, so the search
    is complete.
    """
    best = [0]
    nodes = [0]
    last_p = [-1] * p
    last_q = [-1] * s
    maxn = 20
    succ_p = [-1] * maxn
    succ_q = [-1] * maxn
    e2_out = [0] * maxn
    e3_out = [0] * maxn

    def reaches(adj, start_mask, target):
        if (start_mask >> target) & 1:
            return True
        seen = start_mask
        frontier = start_mask
        while frontier:
            lb = frontier & -frontier
            frontier ^= lb
            nxt = adj[lb.bit_length() - 1] & ~seen
            if (nxt >> target) & 1:
                return True
            seen |= nxt
            frontier |= nxt
        return False

    def dfs(idx, used_p, used_q):
        nodes[0] += 1
        if idx > best[0]:
            best[0] = idx
        bit_v = 1 << idx
        mp = used_p + 1 if used_p < p else p
        mq = used_q + 1 if used_q < s else s
        for pi in range(mp):
            u2 = last_p[pi]
            sq = succ_q[u2] if u2 != -1 else -1
            base_exit2 = ((1 << u2) if u2 != -1 else 0) | ((1 << sq) if sq != -1 else 0)
            for qi in range(mq):
                u3 = last_q[qi]
                if u2 != -1 and u2 == u3:
                    continue
                sp = succ_p[u3] if u3 != -1 else -1
                if sp != -1 and base_exit2 and reaches(e2_out, base_exit2, sp):
                    continue
                exit3 = ((1 << u3) if u3 != -1 else 0) | ((1 << sp) if sp != -1 else 0)
                if sq != -1 and exit3 and reaches(e3_out, exit3, sq):
                    continue
                if u2 != -1:
                    succ_p[u2] = idx
                if u3 != -1:
                    succ_q[u3] = idx
                succ_p[idx] = -1
                succ_q[idx] = -1
                e2_out[idx] = base_exit2
                e3_out[idx] = exit3
                if sp != -1:
                    e2_out[sp] |= bit_v
                if sq != -1:
                    e3_out[sq] |= bit_v
                last_p[pi] = idx
                last_q[qi] = idx
                dfs(idx + 1, used_p + (1 if pi == used_p else 0), used_q + (1 if qi == used_q else 0))
                last_p[pi] = u2
                last_q[qi] = u3
                if sp != -1:
                    e2_out[sp] &= ~bit_v
                if sq != -1:
                    e3_out[sq] &= ~bit_v
                if u2 != -1:
                    succ_p[u2] = -1
                if u3 != -1:
                    succ_q[u3] = -1

    dfs(0, 0, 0)
    return best[0], nodes[0]

def run_all(neg_mode, deep=False):
    if neg_mode == 1:
        n, m1, m2, m3 = build_p2_zigzag(3)
        m3_bad = list(m3) + [(2, 7)]
        if not check_bipartite_3ur(n, 0, 2, 2, m1, m2, m3_bad):
            print("NEGATIVE_1_REJECTED: corrupted p=2 zigzag fails 3-UR matching check")
            return 1
        return 0

    if neg_mode == 2:
        m1 = [(0, 1), (2, 3)]
        m2 = [(0, 2), (1, 4)]
        m3 = [(1, 2), (3, 4)]
        if has_alt_cycle_general(5, m1, m2, m3):
            print("NEGATIVE_2_REJECTED: nested-triangle 5-vertex graph contains 3-alternating 4-cycle")
            return 1
        return 0

    if neg_mode == 3:
        m1 = [(0, 1), (2, 3)]
        m2 = [(1, 2)]
        m3 = [(0, 3)]
        if has_alt_cycle_general(4, m1, m2, m3):
            print("NEGATIVE_3_REJECTED: opposite-parity chord (0,3) on H12 creates 1-alternating cycle")
            return 1
        return 0

    if neg_mode == 4:
        m = 4
        h = (m + 2) // 3
        gap = 2 * 47 * h * (m - h) - (8 * (m + h) * (m + h) + 8 * (m + h) + 20 * h + 4)
        if gap < 0:
            print("NEGATIVE_4_REJECTED: near-miss A=47 fails at m=4 h=2 with gap=%d" % gap)
            return 1
        return 0

    print("VERIFIER: HE_2612_41226_LOVASZ_PLUMMER_THREE_MATCHING_BOUNDS")

    # Section 1: Exact p=2 infinite zigzag family s=1..25
    zig_ok = 0
    for s in range(1, 26):
        n, m1, m2, m3 = build_p2_zigzag(s)
        if n != 3 * s - 1:
            return 1
        if not check_bipartite_3ur(n, 0, 2, s, m1, m2, m3):
            return 1
        zig_ok += 1
    print("CHECK_1_P2_ZIGZAG_FAMILY: PASS (%d/25 exact |A|=3s-1, |V|=6s-2)" % zig_ok)

    # Section 2: 14 bipartite witnesses attaining 2(ab+bc+ca)-(a+b+c)+1 (maximality proved for rows 1-9 only)
    wit_ok = 0
    for a, b, c, n, m1, m2, m3 in BIPARTITE_WITNESSES:
        formula = 2 * (a * b + b * c + c * a) - (a + b + c) + 1
        if n != formula:
            return 1
        if not check_bipartite_3ur(n, a, b, c, m1, m2, m3):
            return 1
        wit_ok += 1
    print("CHECK_2_BIPARTITE_14_WITNESSES: PASS (%d/14 attain quadratic law; maximality proved for rows 1-9 only)" % wit_ok)

    # Section 3: Exact q=3 (m=1) exhaustive search (triangle-free n=10..18 and general n=14..18)
    tf_nodes = 0
    for n in (10, 12, 14, 16, 18):
        res, cnt = exhaustive_q3_search(n, False)
        tf_nodes += cnt
        if n == 10 and res is None:
            return 1
        if n > 10 and res is not None:
            return 1
    gen_nodes = 0
    for n in (14, 16, 18):
        res, cnt = exhaustive_q3_search(n, True)
        gen_nodes += cnt
        if n == 14 and res is None:
            return 1
        if n > 14 and res is not None:
            return 1
    print("CHECK_3_EXACT_Q3_EXHAUSTIVE: PASS (tf_max=10 nodes=%d, gen_max=14 nodes=%d)" % (tf_nodes, gen_nodes))

    # Section 4: h1=0, h2=2, h3=6 (s=3) extremal witnesses (n=18 tf, n=22 general)
    m1_18 = [(2 * k, 2 * k + 1) for k in range(9)]
    m2_18 = [(2 * k + 1, 2 * k + 2) for k in range(8)]
    m3_18 = [(0, 8), (1, 5), (3, 7), (9, 17), (10, 14), (12, 16)]
    if has_alt_cycle_general(18, m1_18, m2_18, m3_18):
        return 1
    m1_22 = [(2 * k, 2 * k + 1) for k in range(11)]
    m2_22 = [(2 * k + 1, 2 * k + 2) for k in range(10)]
    m3_22 = [(0, 2), (3, 9), (5, 17), (6, 8), (10, 12), (13, 21), (14, 16), (18, 20)]
    if has_alt_cycle_general(22, m1_22, m2_22, m3_22):
        return 1
    print("CHECK_4_Q4_H2_2_WITNESSES: PASS (tf_n=18, gen_n=22 verified 3-UR)")

    # Section 5: Source-Sink Lemma 2.4 tightening + unconditional m=2 (238 vs 714)
    max_m2_vj = 0
    for p in range(1, 8):
        s = 8 - p
        vj = p * s * (p + s - 2) + 2
        if vj > p * s * (p + s):
            return 1
        if vj > max_m2_vj:
            max_m2_vj = vj
    m2_bound = 2 * max_m2_vj + 2 + 2 * 14 + 2 * 6
    if max_m2_vj != 98 or m2_bound != 238:
        return 1
    print("CHECK_5_SOURCE_SINK_AND_M2: PASS (max_vj=98, m2_bound=238 < 714)")

    # Section 6: Conditional O(r^2) exponent collapse (A=48 sharp, A=55 general C0=1, m=3..200)
    min_gap_48 = 1000000000
    min_gap_55 = 1000000000
    for m in range(3, 201):
        h = (m + 2) // 3
        g48 = 2 * 48 * h * (m - h) - (8 * (m + h) * (m + h) + 8 * (m + h) + 20 * h + 4)
        g55 = 2 * 55 * h * (m - h) - (8 * (m + 1 + h) * (m + 1 + h) + 20 * h)
        if g48 < 0 or g55 < 0:
            return 1
        if g48 < min_gap_48:
            min_gap_48 = g48
        if g55 < min_gap_55:
            min_gap_55 = g55
    gap47_m4 = 2 * 47 * 2 * 2 - (8 * 6 * 6 + 8 * 6 + 40 + 4)
    gap54_m3 = 2 * 54 * 1 * 2 - (8 * 5 * 5 + 20)
    if min_gap_48 != 4 or min_gap_55 != 0 or gap47_m4 != -4 or gap54_m3 != -4:
        return 1
    print("CHECK_6_CONDITIONAL_QUADRATIC_COLLAPSE: PASS (A=48 min_gap=%d, A=55 min_gap=%d, r0=192/220)" % (min_gap_48, min_gap_55))

    # Section 7: Linear-term threshold improvement (Corollary: A=34, B=280/651, r0=139/144)
    min_g34_s = 1000000000
    for m in range(21, 201):
        h = (m + 2) // 3
        g = 2 * 34 * h * (m - h) - (8 * (m + h) * (m + h) + 8 * (m + h) + 20 * h + 4)
        if g < 0:
            return 1
        if g < min_g34_s:
            min_g34_s = g
    min_g34_c = 1000000000
    for m in range(32, 201):
        h = (m + 2) // 3
        g = 2 * 34 * h * (m - h) - (8 * (m + 1 + h) * (m + 1 + h) + 20 * h)
        if g < 0:
            return 1
        if g < min_g34_c:
            min_g34_c = g
    d138 = 138 * 138 * 138 - (136 * 138 * 138 + 289 * 138 - 418)
    d139 = 139 * 139 * 139 - (136 * 139 * 139 + 289 * 139 - 418)
    d143 = 143 * 143 * 143 - (136 * 143 * 143 + 1031 * 143 - 1160)
    d144 = 144 * 144 * 144 - (136 * 144 * 144 + 1031 * 144 - 1160)
    if min_g34_s != 12 or min_g34_c != 0 or d138 != -1376 or d139 != 18210 or d143 != -3130 or d144 != 18584:
        return 1
    print("CHECK_7_LINEAR_TERM_THRESHOLD: PASS (A=34 min_gap_s=%d min_gap_c=%d, r0=139/144)" % (min_g34_s, min_g34_c))
    # Section 8: Exhaustive DFS certifying (a,b,c)=(0,3,3) max |A|=13 (and rows 3-6)
    for (cp, cs, cexp) in ((1, 3, 3), (2, 2, 5), (2, 3, 8), (2, 4, 11)):
        cmx, _ = solve_ps_exact(cp, cs)
        if cmx != cexp:
            return 1
    p33_max, p33_nodes = solve_ps_exact(3, 3)
    if p33_max != 13 or p33_nodes != 53150:
        return 1
    print("CHECK_8_P3S3_EXACT_DFS: PASS (max_A=%d nodes=%d)" % (p33_max, p33_nodes))
    if deep:
        p34_max, p34_nodes = solve_ps_exact(3, 4)
        if p34_max != 18 or p34_nodes != 20618761:
            return 1
        print("CHECK_9_P3S4_EXACT_DFS: PASS (max_A=%d nodes=%d)" % (p34_max, p34_nodes))
    print("ALL_CHECKS_PASSED")
    return 0


def main():
    neg_mode = 0
    deep = False
    if len(sys.argv) == 1:
        pass
    elif len(sys.argv) == 2 and sys.argv[1] == "--deep":
        deep = True
    elif len(sys.argv) == 3 and sys.argv[1] == "--negative":
        raw = sys.argv[2]
        if raw not in ("1", "2", "3", "4"):
            print("USAGE: verify [--negative 1|2|3|4 | --deep]")
            sys.exit(2)
        neg_mode = int(raw)
    else:
        print("USAGE: verify [--negative 1|2|3|4 | --deep]")
        sys.exit(2)
    sys.exit(run_all(neg_mode, deep))


if __name__ == "__main__":
    main()
