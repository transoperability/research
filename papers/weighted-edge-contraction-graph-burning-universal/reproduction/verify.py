"""Read-only exact verifier (1.0.0) for weighted edge contraction stability."""

import heapq
import itertools
import random


def apsp_floyd_warshall(n, edges):
    inf = 10**12
    dist = [[inf] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            dist[v][u] = w
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik >= inf:
                continue
            di = dist[i]
            for j in range(n):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd
    return dist


def apsp_dijkstra(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    inf = 10**12
    dist = [[inf] * n for _ in range(n)]
    for src in range(n):
        d = dist[src]
        d[src] = 0
        pq = [(0, src)]
        while pq:
            du, u = heapq.heappop(pq)
            if du != d[u]:
                continue
            for v, w in adj[u]:
                nd = du + w
                if nd < d[v]:
                    d[v] = nd
                    heapq.heappush(pq, (nd, v))
    return dist


def can_burn_bitmask(n, dist, length):
    if length >= n:
        return True
    full = (1 << n) - 1
    cands = []
    for rad in range(length):
        seen = set()
        lst = []
        for v in range(n):
            mask = 0
            dv = dist[v]
            for x in range(n):
                if dv[x] <= rad:
                    mask |= 1 << x
            if mask not in seen:
                seen.add(mask)
                lst.append(mask)
        cands.append(lst)

    def dfs(round_idx, covered):
        if covered == full:
            return True
        if round_idx == length:
            return False
        rad = length - 1 - round_idx
        for mask in cands[rad]:
            nxt = covered | mask
            if nxt != covered and dfs(round_idx + 1, nxt):
                return True
        return False

    return dfs(0, 0)


def exact_burning_sequence_bitmask(n, edges):
    dist = apsp_floyd_warshall(n, edges)
    for length in range(1, n + 1):
        if can_burn_bitmask(n, dist, length):
            full = (1 << n) - 1
            if length >= n:
                return length, list(range(n))[:length]
            cands = []
            for rad in range(length):
                seen = set()
                lst = []
                for v in range(n):
                    mask = 0
                    dv = dist[v]
                    for x in range(n):
                        if dv[x] <= rad:
                            mask |= 1 << x
                    if mask not in seen:
                        seen.add(mask)
                        lst.append((v, mask))
                cands.append(lst)

            seq = []

            def dfs_seq(round_idx, covered):
                if covered == full:
                    return True
                if round_idx == length:
                    return False
                rad = length - 1 - round_idx
                for v, mask in cands[rad]:
                    nxt = covered | mask
                    if nxt != covered:
                        seq.append(v)
                        if dfs_seq(round_idx + 1, nxt):
                            return True
                        seq.pop()
                return False

            dfs_seq(0, 0)
            while len(seq) < length:
                seq.append(0)
            return length, seq
    return n, list(range(n))


def exact_burning_number_bruteforce(n, edges):
    dist = apsp_dijkstra(n, edges)
    for length in range(1, n + 1):
        if length >= n:
            return length
        for seq in itertools.permutations(range(n), length):
            covered = 0
            for t, b in enumerate(seq):
                rad = length - 1 - t
                db = dist[b]
                for x in range(n):
                    if db[x] <= rad:
                        covered |= 1 << x
            if covered == (1 << n) - 1:
                return length
    return n


def verify_schedule(n, dist, seq):
    length = len(seq)
    for x in range(n):
        ok = False
        for t, b in enumerate(seq):
            if dist[b][x] <= length - 1 - t:
                ok = True
                break
        if not ok:
            return False
    return True


def contract_edge(n, edges, u, v):
    mapping = {}
    idx = 0
    for i in range(n):
        if i == v:
            continue
        mapping[i] = idx
        idx += 1
    z = mapping[u]
    mapping[v] = z
    new_edges = []
    for a, b, w in edges:
        na, nb = mapping[a], mapping[b]
        if na != nb:
            new_edges.append((na, nb, w))
    return n - 1, new_edges, mapping, z


def constructive_lift(n, edges, u, v, seq_ge):
    """
    Constructive (L+1)-round burning sequence on G from an L-round sequence on G/e
    using the one-sided casualty dichotomy proof of Theorem 1:
      - Prepend u if there are no v-casualties, otherwise prepend v.
      - Replace the first occurrence of z (if any) by the opposite endpoint,
        and later occurrences of z by u.
    """
    nc, ec, mapping, z = contract_edge(n, edges, u, v)
    inv_map = {}
    for orig, mapped in mapping.items():
        if orig not in (u, v):
            inv_map[mapped] = orig

    dist_g = apsp_floyd_warshall(n, edges)
    dist_ge = apsp_floyd_warshall(nc, ec)
    length = len(seq_ge)

    has_v_casualty = False
    for x in range(n):
        mx = mapping[x]
        covered_in_g = False
        for t, bt in enumerate(seq_ge):
            if bt == z:
                continue
            bg = inv_map[bt]
            if dist_g[bg][x] <= length - 1 - t:
                covered_in_g = True
                break
        if covered_in_g:
            continue
        for t, bt in enumerate(seq_ge):
            if bt == z:
                continue
            bg = inv_map[bt]
            rad = length - 1 - t
            if dist_ge[bt][mx] <= rad:
                # x is a casualty; check if it is a v-casualty
                if dist_g[bg][u] + dist_g[v][x] <= rad:
                    has_v_casualty = True
                    break
        if has_v_casualty:
            break

    first_vertex = v if has_v_casualty else u
    other_vertex = u if has_v_casualty else v

    lifted = [first_vertex]
    first_z_seen = False
    for bt in seq_ge:
        if bt == z:
            if not first_z_seen:
                lifted.append(other_vertex)
                first_z_seen = True
            else:
                lifted.append(first_vertex)
        else:
            lifted.append(inv_map[bt])
    return lifted


def make_tight_family(length_ge, weight):
    """
    Construct connected graph G_{L, W} with L = length_ge >= 2 and edge e = (1, 2) of weight W >= L
    and pendant edge weight 2*L such that b_w(G / e) = L and b_w(G) = L + 1.
    """
    edges = [(0, 1, 1), (1, 2, weight), (2, 3, 1)]
    n = 4
    if length_ge >= 3:
        pendant_w = 2 * length_ge
        for _ in range(length_ge - 1):
            edges.append((0, n, pendant_w))
            n += 1
    return n, edges, (1, 2)


def make_star(m_leaves, weight):
    edges = [(0, i, weight) for i in range(1, m_leaves + 1)]
    return m_leaves + 1, edges


def run_all_checks():
    checks = 0
    failures = 0

    def check(cond, msg):
        nonlocal checks, failures
        checks += 1
        if not cond:
            failures += 1
            print("FAIL:", msg)

    # 1. Dual APSP & Dual Burning Solver Parity on 25 small graphs
    rng = random.Random(20261217)
    for idx in range(25):
        n = rng.randint(4, 7)
        edges = [(i - 1, i, rng.choice([1, 2, 3, 10])) for i in range(1, n)]
        for _ in range(rng.randint(0, 2)):
            a, b = rng.sample(range(n), 2)
            edges.append((a, b, rng.choice([1, 2, 5, 20])))
        d1 = apsp_floyd_warshall(n, edges)
        d2 = apsp_dijkstra(n, edges)
        check(d1 == d2, f"APSP mismatch on trial {idx}")
        b1, seq1 = exact_burning_sequence_bitmask(n, edges)
        b2 = exact_burning_number_bruteforce(n, edges)
        check(b1 == b2, f"Burning solver mismatch on trial {idx}: {b1} vs {b2}")
        check(verify_schedule(n, d1, seq1), f"Witness invalid on trial {idx}")

    # 2. Theorem 1 & New Constructive Lift across 250 random weighted graphs (n=4..9)
    lift_success = 0
    for idx in range(250):
        n = rng.randint(4, 9)
        edges = [(rng.randint(0, i - 1), i, rng.choice([1, 2, 3, 5, 25, 100])) for i in range(1, n)]
        for _ in range(rng.randint(0, 3)):
            a, b = rng.sample(range(n), 2)
            edges.append((a, b, rng.choice([1, 2, 4, 15, 100])))
        bw_g, _ = exact_burning_sequence_bitmask(n, edges)
        u, v, _ = edges[rng.randrange(len(edges))]
        nc, ec, _, _ = contract_edge(n, edges, u, v)
        bw_ge, seq_ge = exact_burning_sequence_bitmask(nc, ec)
        check(bw_ge <= bw_g <= bw_ge + 1, f"Theorem 1 violated at {idx}: {bw_ge}, {bw_g}")
        lifted = constructive_lift(n, edges, u, v, seq_ge)
        dist_g = apsp_floyd_warshall(n, edges)
        ok_lift = len(lifted) == bw_ge + 1 and verify_schedule(n, dist_g, lifted)
        check(ok_lift, f"Constructive lift failed at {idx}")
        if ok_lift:
            lift_success += 1

    # 3. Theorem 2: Tightness family G_{L, W} with pendant weight 2*L for L=2,3,4,5
    for length_ge in (2, 3, 4, 5):
        for weight in (length_ge, length_ge + 3, 20, 100):
            n, edges, (u, v) = make_tight_family(length_ge, weight)
            bw_g, _ = exact_burning_sequence_bitmask(n, edges)
            nc, ec, _, _ = contract_edge(n, edges, u, v)
            bw_ge, _ = exact_burning_sequence_bitmask(nc, ec)
            check(bw_ge == length_ge, f"Tight family G/e mismatch L={length_ge}, W={weight}: {bw_ge}")
            check(bw_g == length_ge + 1, f"Tight family G mismatch L={length_ge}, W={weight}: {bw_g}")

    # 4. Theorem 2 stars: equality for W <= m - 1, plus counterexample m=3, W=10 (4 vs 3)
    for m_leaves, w in ((2, 1), (3, 2), (4, 3), (5, 4)):
        n, edges = make_star(m_leaves, w)
        bw_g, _ = exact_burning_sequence_bitmask(n, edges)
        nc, ec, _, _ = contract_edge(n, edges, 0, 1)
        bw_ge, _ = exact_burning_sequence_bitmask(nc, ec)
        check(bw_g == bw_ge == w + 1, f"Star equality failed m={m_leaves}, W={w}: {bw_g}, {bw_ge}")

    n_ce, edges_ce = make_star(3, 10)
    bw_star_ce, _ = exact_burning_sequence_bitmask(n_ce, edges_ce)
    nc_ce, ec_ce, _, _ = contract_edge(n_ce, edges_ce, 0, 1)
    bw_star_ce_c, _ = exact_burning_sequence_bitmask(nc_ce, ec_ce)
    check(bw_star_ce == 4 and bw_star_ce_c == 3, f"Star CE failed: {bw_star_ce} vs {bw_star_ce_c}")

    # 5. Regression control: old Case 1 counterexample (vertices 0..6, e={3,1}, weight 3)
    ce_n = 7
    ce_edges = [(1, 0, 2), (2, 1, 3), (3, 1, 3), (4, 2, 3), (5, 3, 1), (6, 3, 4), (5, 6, 2)]
    ce_nc, ce_ec, ce_map, ce_z = contract_edge(ce_n, ce_edges, 3, 1)
    ce_dist_g = apsp_floyd_warshall(ce_n, ce_edges)
    ce_dist_ge = apsp_floyd_warshall(ce_nc, ce_ec)
    ce_seq_ge = [ce_map[5], ce_map[4], ce_map[2], ce_z]
    check(verify_schedule(ce_nc, ce_dist_ge, ce_seq_ge), "CE G/e schedule invalid")
    check(not verify_schedule(ce_n, ce_dist_g, [5, 4, 2, 3, 1]), "Old Case 1 (3,1) unexpectedly passed")
    check(not verify_schedule(ce_n, ce_dist_g, [5, 4, 2, 1, 3]), "Old Case 1 (1,3) unexpectedly passed")
    ce_lifted = constructive_lift(ce_n, ce_edges, 3, 1, ce_seq_ge)
    check(len(ce_lifted) == 5 and verify_schedule(ce_n, ce_dist_g, ce_lifted), f"New lift failed on CE: {ce_lifted}")

    # 6. Corollary 1: Multi-edge contraction |F|=1,2,3
    for idx in range(20):
        n = 8
        edges = [(rng.randint(0, i - 1), i, rng.choice([1, 2, 4, 20])) for i in range(1, n)]
        bw_0, _ = exact_burning_sequence_bitmask(n, edges)
        cur_n, cur_edges = n, list(edges)
        for step in range(1, 4):
            u, v, _ = cur_edges[0]
            cur_n, cur_edges, _, _ = contract_edge(cur_n, cur_edges, u, v)
            bw_k, _ = exact_burning_sequence_bitmask(cur_n, cur_edges)
            check(bw_k <= bw_0 <= bw_k + step, f"Multi-edge bound violated at step {step}")

    # 7. Corollary 2 (edge addition stability): 50 random connected graphs + non-edge e*
    for idx in range(50):
        n = rng.randint(4, 8)
        h_edges = [(rng.randint(0, i - 1), i, rng.choice([1, 2, 3, 5, 15])) for i in range(1, n)]
        existing = {(min(a, b), max(a, b)) for a, b, _ in h_edges}
        non_edges = [(i, j) for i in range(n) for j in range(i + 1, n) if (i, j) not in existing]
        if not non_edges:
            continue
        u, v = rng.choice(non_edges)
        w_star = rng.choice([1, 2, 5, 25])
        g_edges = h_edges + [(u, v, w_star)]
        bw_h, _ = exact_burning_sequence_bitmask(n, h_edges)
        bw_g, _ = exact_burning_sequence_bitmask(n, g_edges)
        check(bw_g <= bw_h <= bw_g + 1, f"Edge-addition bound violated at {idx}: H={bw_h}, G={bw_g}")

    print(f"CHECKS={checks} FAILURES={failures} LIFT_SUCCESS={lift_success}/250")
    return failures == 0


if __name__ == "__main__":
    ok = run_all_checks()
    raise SystemExit(0 if ok else 1)
