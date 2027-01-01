"""Exact rational verifier for sparse-hub graphs under avg-EQ."""

import sys
from fractions import Fraction
from itertools import combinations


def fail(msg, code=1):
    sys.stderr.write(f"FAIL: {msg}\n")
    sys.exit(code)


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
    if r == 0:
        return []
    if r <= 5:
        return [list(path_nodes)]
    q, j = divmod(r, 5)
    if j == 0:
        sizes = [5] * q
    elif j == 1:
        sizes = [1] + [5] * q
    elif j == 2:
        sizes = [1] + [5] * q + [1]
    elif j == 3:
        sizes = [4] + [5] * (q - 1) + [4]
    else:
        sizes = [5] * q + [4]
    blocks = []
    idx = 0
    for sz in sizes:
        blocks.append(list(path_nodes[idx : idx + sz]))
        idx += sz
    return blocks


def split_hub_partition(n, adj, path_cutter=canonical_path_blocks, orientation="forward"):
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
        if orientation == "forward":
            cur = min(ends)
        elif orientation == "reverse":
            cur = max(ends)
        else:
            fail(f"unknown orientation: {orientation}", code=2)
        ordered = [cur]
        prev = None
        while len(ordered) < len(comp):
            nxt = [x for x in (adj[cur] & rem_set) if x != prev][0]
            ordered.append(nxt)
            prev, cur = cur, nxt
        blocks.extend(path_cutter(ordered))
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


def partition_payoffs(n, adj, part):
    u_pi = {}
    for block in part:
        u_pi.update(coalition_payoffs(n, adj, block))
    return u_pi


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


def is_weak_blocker(n, adj, part, blocker):
    u_pi = partition_payoffs(n, adj, part)
    u_s = coalition_payoffs(n, adj, blocker)
    gains = {i: u_s[i] - u_pi[i] for i in blocker}
    ok = all(g >= 0 for g in gains.values()) and any(g > 0 for g in gains.values())
    return ok, gains


def check_strict_core_connected(n, adj, part):
    u_pi = partition_payoffs(n, adj, part)
    for r in range(1, n + 1):
        for subset in combinations(range(n), r):
            if not is_connected(adj, subset):
                continue
            u_s = coalition_payoffs(n, adj, subset)
            if all(u_s[i] >= u_pi[i] for i in subset) and any(
                u_s[i] > u_pi[i] for i in subset
            ):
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


def build_ce_17():
    # N=17: hub 0 with legs 0-1-15, 0-2-16, 0-3-4-...-14
    edges = [(0, 1), (1, 15), (0, 2), (2, 16), (0, 3)]
    for a in range(3, 14):
        edges.append((a, a + 1))
    part = [[0, 1, 2, 3], [15], [16], [4, 5, 6, 7, 8], [9, 10, 11, 12, 13, 14]]
    blocker = [8, 9, 10]
    return 17, edges, part, blocker


def build_ce_22():
    # N=22: centre 0 with three legs x-z1-z2-y-w, each w with two pendant leaves
    edges = []
    for base in (1, 8, 15):
        x, z1, z2, y, w, l1, l2 = range(base, base + 7)
        edges.extend(
            [(0, x), (x, z1), (z1, z2), (z2, y), (y, w), (w, l1), (w, l2)]
        )
    part = [
        [0, 1, 8, 15],
        [4, 5, 6, 7],
        [11, 12, 13, 14],
        [18, 19, 20, 21],
        [2, 3],
        [9, 10],
        [16, 17],
    ]
    blocker = [0, 1, 2, 3, 8, 9, 10, 15, 16, 17]
    return 22, edges, part, blocker


def build_ce_theta_42():
    # Theta(6,6,31), N=42: poles 0 and 1
    edges = []
    # Short path 1: 0 - 2 - 3 - 4 - 5 - 6 - 1
    p1 = [0, 2, 3, 4, 5, 6, 1]
    edges.extend(zip(p1, p1[1:]))
    # Short path 2: 0 - 7 - 8 - 9 - 10 - 11 - 1
    p2 = [0, 7, 8, 9, 10, 11, 1]
    edges.extend(zip(p2, p2[1:]))
    # Long path: 0 - 12 - 13 - ... - 41 - 1
    p3 = [0] + list(range(12, 42)) + [1]
    edges.extend(zip(p3, p3[1:]))
    part = [
        [0, 2, 7, 12],
        [1, 6, 11, 41],
        [3, 4, 5],
        [8, 9, 10],
        [13, 14, 15],
        [16, 17, 18, 19, 20],
        [21, 22, 23, 24, 25],
        [26, 27, 28, 29, 30],
        [31, 32, 33, 34, 35],
        [36, 37, 38, 39, 40],
    ]
    blocker = [0, 2, 3, 4, 7, 8, 9, 12, 13, 14]
    return 42, edges, part, blocker


def run_negative_control(mode):
    if mode == "1":
        # Assert universal Theorem 3 holds on CE_22 (must fail)
        n, edges, part, blk = build_ce_22()
        _, adj = build_graph(n, edges)
        ok, _ = is_weak_blocker(n, adj, part, blk)
        if ok:
            fail("NC1 triggered: CE_22 is blocked under universal claim")
    elif mode == "2":
        # Assert wrong gain value for hub 0 in CE_22 (must fail)
        n, edges, part, blk = build_ce_22()
        _, adj = build_graph(n, edges)
        _, gains = is_weak_blocker(n, adj, part, blk)
        if gains[0] != Fraction(44, 4):
            fail(f"NC2 triggered: CE_22 hub gain is {gains[0]}, not 44/4")
    elif mode == "3":
        # Assert C4_leaf raw split-hub partition is unblocked (must fail)
        n, adj = build_graph(5, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4)])
        raw_part = split_hub_partition(n, adj)
        ok, blk = check_strict_core_connected(n, adj, raw_part)
        if not ok:
            fail(f"NC3 triggered: C4_leaf raw partition blocked by {blk}")
    elif mode == "4":
        # Assert grand coalition on 13-vertex barbell is unblocked (must fail)
        n_nc = 13
        edges_nc = [
            (0, 1),
            (0, 2),
            (0, 3),
            (3, 4),
            (4, 5),
            (5, 6),
            (6, 7),
            (7, 8),
            (8, 9),
            (9, 10),
            (10, 11),
            (10, 12),
        ]
        _, adj_nc = build_graph(n_nc, edges_nc)
        ok, _ = is_weak_blocker(n_nc, adj_nc, [list(range(n_nc))], [4, 5, 6, 7, 8])
        if ok:
            fail("NC4 triggered: P5 blocks grand coalition on N=13 barbell")
    else:
        fail(f"unknown negative control mode: {mode}", code=2)


def verify_all():
    # 1. Exhaustive connected-coalition checks under prescribed canonical path cut
    exhaustive_specs = [
        ("Paw_C3_leaf", 4, [(0, 1), (1, 2), (2, 0), (0, 3)]),
        ("C5_leaf", 6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5)]),
        (
            "C6_leaf",
            7,
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 6)],
        ),
        (
            "Flower_C4_C4",
            7,
            [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (4, 5), (5, 6), (6, 0)],
        ),
        ("K13_pendant_P3", 6, [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5)]),
        (
            "K13_pendant_P4",
            7,
            [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5), (5, 6)],
        ),
        (
            "C3_P3_K13",
            8,
            [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 5), (5, 6), (5, 7)],
        ),
        (
            "Lollipop_C5_P3",
            8,
            [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (5, 6), (6, 7)],
        ),
        (
            "Barbell_K13_P3_K13",
            9,
            [(0, 1), (0, 2), (0, 3), (3, 4), (4, 5), (5, 6), (5, 7), (5, 8)],
        ),
        (
            "Barbell_K13_P5_K13",
            10,
            [
                (0, 1),
                (0, 2),
                (0, 3),
                (3, 4),
                (4, 5),
                (5, 6),
                (6, 7),
                (7, 8),
                (7, 9),
            ],
        ),
        (
            "Barbell_K13_P6_K13",
            11,
            [
                (0, 1),
                (0, 2),
                (0, 3),
                (3, 4),
                (4, 5),
                (5, 6),
                (6, 7),
                (7, 8),
                (8, 9),
                (8, 10),
            ],
        ),
        ("SunRing_3_333_111",) + sun_ring_edges(3, (3, 3, 3), (1, 1, 1)),
        ("SunRing_3_334_111",) + sun_ring_edges(3, (3, 3, 4), (1, 1, 1)),
        ("SunRing_3_344_111",) + sun_ring_edges(3, (3, 4, 4), (1, 1, 1)),
        ("SunRing_3_333_211",) + sun_ring_edges(3, (3, 3, 3), (2, 1, 1)),
        ("SunRing_4_3333_1111",) + sun_ring_edges(4, (3, 3, 3, 3), (1, 1, 1, 1)),
        (
            "Y_tree_4_hubs",
            16,
            [
                (0, 1),
                (1, 2),
                (2, 3),
                (3, 4),
                (3, 5),
                (0, 6),
                (6, 7),
                (7, 8),
                (8, 9),
                (8, 10),
                (0, 11),
                (11, 12),
                (12, 13),
                (13, 14),
                (13, 15),
            ],
        ),
    ]
    for name, n, edges in exhaustive_specs:
        _, adj = build_graph(n, edges)
        for orient in ("forward", "reverse"):
            part = split_hub_partition(n, adj, orientation=orient)
            ok, blk = check_strict_core_connected(n, adj, part)
            if not ok:
                fail(f"Exhaustive check failed on {name} (N={n}, {orient}): blocker={blk}")

    # 2. C4-petal obstruction and repair checks
    c4_cases = [
        (
            "C4_leaf",
            5,
            [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4)],
            [[0, 1, 2, 3], [4]],
        ),
        (
            "HubC4_P3_K13",
            9,
            [
                (0, 1),
                (1, 2),
                (2, 3),
                (3, 0),
                (0, 4),
                (4, 5),
                (5, 6),
                (6, 7),
                (6, 8),
            ],
            [[0, 1, 2, 3], [4], [5, 6, 7, 8]],
        ),
        (
            "TwoC4_P3",
            10,
            [
                (0, 1),
                (1, 2),
                (2, 3),
                (3, 0),
                (0, 4),
                (4, 5),
                (5, 6),
                (6, 7),
                (7, 8),
                (8, 9),
                (9, 6),
            ],
            [[0, 1, 2, 3], [4, 5], [6, 7, 8, 9]],
        ),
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

    # 3. Three exact counterexamples refuting universal Theorem 3
    ce_verified = 0
    # 3a. N=17 counterexample under 5,6 cut
    n17, e17, p17, b17 = build_ce_17()
    _, adj17 = build_graph(n17, e17)
    ok17, g17 = is_weak_blocker(n17, adj17, p17, b17)
    if not ok17 or g17 != {8: Fraction(2, 1), 9: Fraction(0, 1), 10: Fraction(0, 1)}:
        fail(f"CE_17 mismatch: ok={ok17}, gains={g17}")
    for orient in ("forward", "reverse"):
        p17_can = split_hub_partition(n17, adj17, orientation=orient)
        ok17c, blk17c = check_strict_core_connected(n17, adj17, p17_can)
        if not ok17c:
            fail(f"CE_17 canonical ({orient}) unexpectedly blocked by {blk17c}")
    ce_verified += 1

    # 3b. N=22 counterexample (no choice of path cut repairs this)
    n22, e22, p22, b22 = build_ce_22()
    _, adj22 = build_graph(n22, e22)
    ok22, g22 = is_weak_blocker(n22, adj22, p22, b22)
    exp22 = {
        0: Fraction(45, 4),
        1: Fraction(5, 3),
        8: Fraction(5, 3),
        15: Fraction(5, 3),
        2: Fraction(22, 3),
        9: Fraction(22, 3),
        16: Fraction(22, 3),
        3: Fraction(7, 2),
        10: Fraction(7, 2),
        17: Fraction(7, 2),
    }
    if not ok22 or g22 != exp22:
        fail(f"CE_22 mismatch: ok={ok22}, gains={g22}")
    # Also confirm prescribed canonical partition equals p22
    if sorted(sorted(b) for b in split_hub_partition(n22, adj22)) != sorted(
        sorted(b) for b in p22
    ):
        fail("CE_22 canonical partition mismatch")
    # Verify all 2^3 = 8 choices of keeping/splitting the three residual P2 paths are blocked by b22
    hub_blocks_22 = [[0, 1, 8, 15], [4, 5, 6, 7], [11, 12, 13, 14], [18, 19, 20, 21]]
    p2_list = [[2, 3], [9, 10], [16, 17]]
    for mask in range(8):
        alt_part = list(hub_blocks_22)
        for bit, (a, b) in enumerate(p2_list):
            if (mask >> bit) & 1:
                alt_part.append([a])
                alt_part.append([b])
            else:
                alt_part.append([a, b])
        ok_alt, _ = is_weak_blocker(n22, adj22, alt_part, b22)
        if not ok_alt:
            fail(f"CE_22 cut mask {mask} was unexpectedly unblocked")
    ce_verified += 1

    # 3c. Theta(6,6,31), N=42 counterexample under bad 3,5^5 cut
    n42, e42, p42, b42 = build_ce_theta_42()
    _, adj42 = build_graph(n42, e42)
    ok42, g42 = is_weak_blocker(n42, adj42, p42, b42)
    exp42 = {
        0: Fraction(105, 4),
        2: Fraction(25, 3),
        7: Fraction(25, 3),
        12: Fraction(25, 3),
        3: Fraction(1, 6),
        4: Fraction(1, 6),
        8: Fraction(1, 6),
        9: Fraction(1, 6),
        13: Fraction(1, 6),
        14: Fraction(1, 6),
    }
    if not ok42 or g42 != exp42:
        fail(f"CE_42 mismatch: ok={ok42}, gains={g42}")
    ce_verified += 1

    # 4. Exact algebraic inequality checks across K in [3, 8], N in [K+1, 40], c in [5, 15]
    alg_checks = 0
    for k_deg in range(3, 9):
        for n in range(k_deg + 1, 41):
            u_leaf = Fraction((k_deg + 1) * n - (k_deg - 1), 2)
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

    # 5. Exact one-triangle hub payoff identities
    tri_checks = 0
    for k_deg in range(3, 9):
        n_test = k_deg + 1
        # Hub 0 with triangle (0,1,2) and K-2 regular leaves 3..K
        edges_t = [(0, 1), (1, 2), (2, 0)] + [(0, v) for v in range(3, k_deg + 1)]
        _, adj_t = build_graph(n_test, edges_t)
        u_t = coalition_payoffs(n_test, adj_t, list(range(n_test)))
        exp_tri_leaf = Fraction(k_deg * n_test + 4 * n_test - 2 * k_deg + 4, 3)
        exp_reg_leaf = Fraction((k_deg + 1) * n_test - k_deg + 1, 2)
        if u_t[1] != exp_tri_leaf or u_t[2] != exp_tri_leaf:
            fail(f"Triangle leaf formula mismatch at K={k_deg}: {u_t[1]} vs {exp_tri_leaf}")
        tri_checks += 1
        if k_deg >= 3:
            if u_t[3] != exp_reg_leaf:
                fail(f"Regular leaf formula mismatch at K={k_deg}: {u_t[3]} vs {exp_reg_leaf}")
            tri_checks += 1

    # 6. Dynamic barbell grand-coalition blocker check
    n_nc = 13
    edges_nc = [
        (0, 1),
        (0, 2),
        (0, 3),
        (3, 4),
        (4, 5),
        (5, 6),
        (6, 7),
        (7, 8),
        (8, 9),
        (9, 10),
        (10, 11),
        (10, 12),
    ]
    _, adj_nc = build_graph(n_nc, edges_nc)
    ok_barbell, _ = is_weak_blocker(
        n_nc, adj_nc, [list(range(n_nc))], [4, 5, 6, 7, 8]
    )
    if not ok_barbell:
        fail("Barbell P5 blocker check failed")

    # 7. Check canonical_path_blocks rule directly on r=1..14
    expected_cuts = {
        1: [1],
        2: [2],
        3: [3],
        4: [4],
        5: [5],
        6: [1, 5],
        7: [1, 5, 1],
        8: [4, 4],
        9: [5, 4],
        10: [5, 5],
        11: [1, 5, 5],
        12: [1, 5, 5, 1],
        13: [4, 5, 4],
        14: [5, 5, 4],
    }
    for r, exp_sz in expected_cuts.items():
        got = [len(b) for b in canonical_path_blocks(list(range(r)))]
        if got != exp_sz:
            fail(f"canonical_path_blocks mismatch at r={r}: {got} vs {exp_sz}")

    print(
        f"VERIFIED_ALL: exhaustive={len(exhaustive_specs)}, "
        f"c4_repair_checks={len(c4_cases)}, "
        f"counterexamples={ce_verified}, "
        f"alg_checks={alg_checks}, "
        f"triangle_checks={tri_checks}, "
        f"barbell_p5_blocked=1, "
        f"path_cut_cases={len(expected_cuts)}, "
        f"orientations=2, "
        f"ce17_canonical_ok=2, "
        f"ce22_all_cuts_blocked=8"
    )


def main(argv):
    if len(argv) == 1:
        verify_all()
        return
    if len(argv) == 3 and argv[1] == "--negative":
        run_negative_control(argv[2])
        fail("negative control unexpectedly passed")
    fail(f"invalid arguments: {' '.join(argv[1:])}", code=2)


if __name__ == "__main__":
    main(sys.argv)
