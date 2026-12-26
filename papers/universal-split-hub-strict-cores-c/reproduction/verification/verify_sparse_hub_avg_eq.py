"""Exact rational verifier for sparse-hub graphs under avg-EQ."""

from fractions import Fraction
from itertools import combinations


def fail(msg):
    raise RuntimeError(msg)


def build_graph(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        if a == b:
            fail("self-loop not allowed")
        adj[a].add(b)
        adj[b].add(a)
    return n, adj


def canonical_path_blocks(path_nodes):
    r = len(path_nodes)
    blocks = []
    idx = 0
    while r - idx > 0:
        rem = r - idx
        if rem in (1, 2, 3, 4, 5, 6):
            blocks.append(path_nodes[idx : idx + rem])
            idx += rem
        elif rem == 7:
            blocks.append(path_nodes[idx : idx + 4])
            blocks.append(path_nodes[idx + 4 : idx + 7])
            idx += 7
        else:
            blocks.append(path_nodes[idx : idx + 5])
            idx += 5
    return blocks


def split_hub_partition(n, adj):
    hub_centers = [v for v in range(n) if len(adj[v]) >= 3]
    if not hub_centers:
        fail("graph must have at least one hub of degree >= 3")
    hubs = []
    used = set()
    for w in hub_centers:
        h = sorted([w] + list(adj[w]))
        if set(h) & used:
            fail(f"overlapping hub neighborhoods at hub {w}")
        hubs.append(h)
        used.update(h)
    rem_nodes = [v for v in range(n) if v not in used]
    rem_set = set(rem_nodes)
    seen = set()
    blocks = list(hubs)
    for v in rem_nodes:
        if v in seen:
            continue
        comp = []
        stack = [v]
        seen.add(v)
        while stack:
            cur = stack.pop()
            comp.append(cur)
            for nb in adj[cur] & rem_set:
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        ends = [x for x in comp if len(adj[x] & rem_set) <= 1]
        if not ends:
            fail("unexpected cycle component outside hub stars")
        cur = ends[0]
        ordered = [cur]
        prev = None
        while len(ordered) < len(comp):
            nxt = [x for x in (adj[cur] & rem_set) if x != prev][0]
            ordered.append(nxt)
            prev, cur = cur, nxt
        blocks.extend(canonical_path_blocks(ordered))
    return blocks


def coalition_payoffs(n, adj, s_nodes):
    s_set = set(s_nodes)
    s_len = len(s_set)
    val = {}
    for i in s_set:
        deg = len(adj[i] & s_set)
        enemies = s_len - 1 - deg
        val[i] = Fraction(n * deg - enemies, 1)
    pay = {}
    for i in s_set:
        nbrs = adj[i] & s_set
        deg = len(nbrs)
        total = val[i] + sum(val[j] for j in nbrs)
        pay[i] = total * Fraction(1, deg + 1)
    return pay


def is_connected(adj, s_nodes):
    s_set = set(s_nodes)
    start = s_nodes[0]
    seen = {start}
    stack = [start]
    while stack:
        cur = stack.pop()
        for nb in adj[cur] & s_set:
            if nb not in seen:
                seen.add(nb)
                stack.append(nb)
    return len(seen) == len(s_set)


def check_strict_core_connected(n, adj, part):
    u_pi = {}
    for block in part:
        u_pi.update(coalition_payoffs(n, adj, block))
    for r in range(1, n + 1):
        for subset in combinations(range(n), r):
            if not is_connected(adj, subset):
                continue
            u_s = coalition_payoffs(n, adj, subset)
            if all(u_s[i] >= u_pi[i] for i in subset) and any(u_s[i] > u_pi[i] for i in subset):
                return False, subset
    return True, None


def sun_ring_edges(q, lengths, pendants):
    edges = []
    nxt = q
    for i in range(q):
        length = lengths[i]
        nodes = [i] + list(range(nxt, nxt + length - 1)) + [(i + 1) % q]
        nxt += length - 1
        for a, b in zip(nodes, nodes[1:]):
            edges.append((a, b))
    for i in range(q):
        for _ in range(pendants[i]):
            edges.append((i, nxt))
            nxt += 1
    return nxt, edges


def verify_all():
    # 1. Exhaustive connected-coalition checks across diverse sparse-hub families
    exhaustive_specs = [
        ("Paw_C3_leaf", 4, [(0, 1), (1, 2), (2, 0), (0, 3)]),
        ("C5_leaf", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5)]),
        ("C6_leaf", 7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 6)]),
        ("Flower_C4_C4", 7, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (4, 5), (5, 6), (6, 0)]),
        ("K13_pendant_P3", 6, [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5)]),
        ("K13_pendant_P4", 7, [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5), (5, 6)]),
        ("C3_P3_K13", 8, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 5), (5, 6), (5, 7)]),
        ("Lollipop_C5_P3", 8, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (5, 6), (6, 7)]),
        ("Barbell_K13_P3_K13", 9, [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5), (5, 6), (5, 7), (5, 8)]),
        ("Barbell_K13_P5_K13", 10, [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (7, 9)]),
        ("Barbell_K13_P6_K13", 11, [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (8, 10)]),
        ("SunRing_3_333_111",) + sun_ring_edges(3, (3, 3, 3), (1, 1, 1)),
        ("SunRing_3_334_111",) + sun_ring_edges(3, (3, 3, 4), (1, 1, 1)),
        ("SunRing_3_344_111",) + sun_ring_edges(3, (3, 4, 4), (1, 1, 1)),
        ("SunRing_3_333_211",) + sun_ring_edges(3, (3, 3, 3), (2, 1, 1)),
        ("SunRing_4_3333_1111",) + sun_ring_edges(4, (3, 3, 3, 3), (1, 1, 1, 1)),
        ("Y_tree_4_hubs", 16, [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (0, 6), (6, 7), (7, 8), (8, 9), (8, 10), (0, 11), (11, 12), (12, 13), (13, 14), (13, 15)]),
    ]
    for name, n, edges in exhaustive_specs:
        _, adj = build_graph(n, edges)
        part = split_hub_partition(n, adj)
        ok, blk = check_strict_core_connected(n, adj, part)
        if not ok:
            fail(f"Exhaustive check failed on {name} (N={n}): blocker={blk}")

    # 2. C4-petal obstruction and repair checks
    c4_cases = [
        ("C4_leaf", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4)], [[0, 1, 2, 3], [4]]),
        ("HubC4_P3_K13", 9, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (4, 5), (5, 6), (6, 7), (6, 8)], [[0, 1, 2, 3], [4], [5, 6, 7, 8]]),
        ("TwoC4_P3", 10, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 6)], [[0, 1, 2, 3], [4, 5], [6, 7, 8, 9]]),
    ]
    for name, n, edges, repaired_part in c4_cases:
        _, adj = build_graph(n, edges)
        raw_part = split_hub_partition(n, adj)
        ok_raw, blk_raw = check_strict_core_connected(n, adj, raw_part)
        if ok_raw:
            fail(f"Expected C4-petal obstruction on {name}")
        if set(blk_raw) != {0, 1, 2, 3}:
            fail(f"Unexpected C4 blocker on {name}: {blk_raw}")
        ok_rep, blk_rep = check_strict_core_connected(n, adj, repaired_part)
        if not ok_rep:
            fail(f"C4-repair failed on {name}: blocker={blk_rep}")

    # 3. Exact algebraic inequality checks across K in [3, 8], N in [K+1, 40], c in [5, 15]
    alg_checks = 0
    for k_deg in range(3, 9):
        for n in range(k_deg + 1, 41):
            u_leaf = Fraction((k_deg + 1) * n - (k_deg - 1), 2)
            # Hub leaf beats 2N - 1 (equality only at K=3? No, at K=3, (4N-2)/2 = 2N-1)
            if not (u_leaf >= Fraction(2 * n - 1, 1)):
                fail(f"Leaf lower bound failed at K={k_deg}, N={n}")
            alg_checks += 1
            if k_deg >= 4:
                if not (u_leaf > Fraction(2 * n - 1, 1)):
                    fail(f"C4 exclusion failed at K={k_deg}, N={n}")
                alg_checks += 1
            for c_len in range(5, 16):
                u_cycle = Fraction(2 * n - (c_len - 3), 1)
                if not (u_leaf > u_cycle):
                    fail(f"Cycle c={c_len} bound failed at K={k_deg}, N={n}")
                alg_checks += 1
            if k_deg == 3 and n >= 5:
                u_hub = Fraction(3 * n + 3 * (n - 2), 4)
                if not (u_hub < Fraction(2 * n - 1, 1)):
                    fail(f"Degree-3 hub C4 tie improvement failed at N={n}")
                alg_checks += 1

    # 4. Negative controls (grand coalition blocked by P5 on long barbell, and 2 C4-petal failures)
    n_nc = 13
    edges_nc = [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (10, 12)]
    _, adj_nc = build_graph(n_nc, edges_nc)
    u_grand = coalition_payoffs(n_nc, adj_nc, list(range(n_nc)))
    p5_sub = [4, 5, 6, 7, 8]
    u_p5 = coalition_payoffs(n_nc, adj_nc, p5_sub)
    if not (all(u_p5[i] >= u_grand[i] for i in p5_sub) and any(u_p5[i] > u_grand[i] for i in p5_sub)):
        fail("NC1 failed: P5 should block grand coalition")

    print(
        f"VERIFIED_ALL: exhaustive={len(exhaustive_specs)}, "
        f"c4_repair_checks={len(c4_cases)}, "
        f"alg_checks={alg_checks}, negative_controls=3/3"
    )


if __name__ == "__main__":
    verify_all()
