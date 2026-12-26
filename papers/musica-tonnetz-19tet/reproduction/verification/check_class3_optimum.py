#!/usr/bin/env python3
"""Pure-integer verification of m({0,1,8}) = 29 via cycle-transversal embedding,
together with verification of the corrected Proposition 1 isomorphism (9234 edges),
S_3 non-stabilizing multipliers, and the self-duality automorphism of G(S).
"""


def fail(msg):
    raise RuntimeError("CLASS3_OPTIMUM_FAIL: " + msg)


def build_adj(n, edges):
    adj = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        adj[u].append((v, idx))
        adj[v].append((u, idx))
    return adj


def simple_cycles(adj, length):
    cycles = set()

    def dfs(start, cur, path, mask):
        if len(path) == length:
            for nxt, eidx in adj[cur]:
                if nxt == start:
                    cycles.add(mask | (1 << eidx))
            return
        for nxt, eidx in adj[cur]:
            if nxt > start and nxt not in path:
                dfs(start, nxt, path + [nxt], mask | (1 << eidx))

    for s in range(len(adj)):
        dfs(s, s, [s], 0)
    return cycles


def verify_prop1_and_self_duality():
    reps = ((0, 1, 3), (0, 1, 4), (0, 1, 8))
    checked_edges = 0
    for S in reps:
        src_edges = {
            frozenset((r, 19 + (r + s) % 19))
            for r in range(19)
            for s in S
        }
        # Self-duality of G(S): block r -> 19 + ((-r) % 19), point 19+t -> (-t) % 19
        for r in range(19):
            for s in S:
                t = (r + s) % 19
                u_img = 19 + ((-r) % 19)
                v_img = (-t) % 19
                if frozenset((u_img, v_img)) not in src_edges:
                    fail(f"Self-duality failed for S={S}, r={r}, s={s}")
        # Affine isomorphism G(S) -> G(b(S-a))
        for a in S:
            for b in range(1, 19):
                T = tuple(sorted(((x - a) * b) % 19 for x in S))
                tgt_edges = {
                    frozenset((r, 19 + (r + u) % 19))
                    for r in range(19)
                    for u in T
                }
                for r in range(19):
                    for s in S:
                        t = (r + s) % 19
                        u_img = (b * r) % 19
                        v_img = 19 + (b * (t - a)) % 19
                        if frozenset((u_img, v_img)) not in tgt_edges:
                            fail(f"Prop 1 map failed for S={S}, a={a}, b={b}, r={r}, s={s}")
                        checked_edges += 1
    if checked_edges != 9234:
        fail(f"Expected 9234 checked edges, got {checked_edges}")

    # S_3 non-stabilizing multipliers
    S3 = (0, 1, 8)
    non_stab = []
    for a, b in ((0, 8), (1, 18), (8, 18)):
        img = tuple(sorted(((x - a) * b) % 19 for x in S3))
        non_stab.append(img)
    if non_stab != [(0, 7, 8), (0, 1, 12), (0, 7, 8)]:
        fail(f"Unexpected S_3 non-stabilizing images: {non_stab}")


def verify_class3_optimum():
    tonnetz_edges = [(k, 12 + (k + d) % 12) for k in range(12) for d in (0, 4, 9)]
    src_adj = build_adj(24, tonnetz_edges)
    cycles_8 = simple_cycles(src_adj, 8)
    if len(cycles_8) != 39:
        fail(f"Expected 39 8-cycles in G_12, got {len(cycles_8)}")

    target_edges = [(r, 19 + (r + s) % 19) for r in range(19) for s in (0, 1, 8)]
    tgt_adj = build_adj(38, target_edges)
    tgt_c6 = simple_cycles(tgt_adj, 6)
    tgt_c8 = simple_cycles(tgt_adj, 8)
    if len(tgt_c6) != 19 or len(tgt_c8) != 0:
        fail(f"Unexpected target cycle counts: c6={len(tgt_c6)}, c8={len(tgt_c8)}")

    sorted_cycles = sorted(cycles_8)
    covers = set()
    seen = set()

    def enumerate_covers(mask):
        if mask in seen:
            return
        seen.add(mask)
        if mask.bit_count() > 6:
            return
        for cyc in sorted_cycles:
            if not (mask & cyc):
                if mask.bit_count() == 6:
                    return
                rem = cyc
                while rem:
                    bit = rem & -rem
                    rem -= bit
                    enumerate_covers(mask | bit)
                return
        covers.add(mask)

    enumerate_covers(0)
    if len(covers) != 54 or {m.bit_count() for m in covers} != {6} or len(seen) != 113855:
        fail(f"Unexpected cover counts: covers={len(covers)}, seen={len(seen)}")

    nbr_masks = [sum(1 << v for v, _ in row) for row in tgt_adj]
    full_mask = (1 << 38) - 1
    calls = 0
    found_witness = None

    for mask in sorted(covers):
        sub_adj = [[v for v, idx in row if not ((mask >> idx) & 1)] for row in src_adj]
        mapping = [-1] * 24
        mapping[0] = 0

        def search(used, remaining):
            nonlocal calls
            calls += 1
            if not remaining:
                return True
            best = None
            for u in remaining:
                dom = full_mask ^ used
                assigned_nbrs = 0
                for v in sub_adj[u]:
                    if mapping[v] >= 0:
                        dom &= nbr_masks[mapping[v]]
                        assigned_nbrs += 1
                if not dom:
                    return False
                key = (dom.bit_count(), -assigned_nbrs, -len(sub_adj[u]), u)
                if best is None or key < best[0]:
                    best = (key, u, dom)
            _, u, dom = best
            rest = remaining - {u}
            while dom:
                bit = dom & -dom
                dom -= bit
                mapping[u] = bit.bit_length() - 1
                if search(used | bit, rest):
                    return True
            mapping[u] = -1
            return False

        if search(1, set(range(1, 24))):
            found_witness = mapping[:]
            break

    if found_witness is not None or calls != 9852:
        fail(f"Expected no 30-edge embedding in 9852 calls, got witness={found_witness}, calls={calls}")

    # Verify explicit 29-edge witness
    witness = [0, 4, 13, 18, 9, 12, 2, 17, 11, 1, 5, 10, 19, 28, 32, 29, 36, 31, 21, 25, 30, 20, 24, 37]
    if len(witness) != 24 or len(set(witness)) != 24 or min(witness) < 0 or max(witness) >= 38:
        fail("Witness is not a valid injection into 0..37")
    tgt_edge_set = {frozenset(e) for e in target_edges}
    preserved = []
    lost = []
    for u, v in tonnetz_edges:
        if frozenset((witness[u], witness[v])) in tgt_edge_set:
            preserved.append((u, v))
        else:
            lost.append((u, v))
    expected_lost = [(0, 16), (1, 13), (2, 23), (3, 15), (3, 19), (4, 20), (6, 22)]
    if len(preserved) != 29 or sorted(lost) != expected_lost:
        fail(f"Witness edge mismatch: preserved={len(preserved)}, lost={sorted(lost)}")

    return len(cycles_8), len(covers), len(seen), calls, len(preserved)


def main():
    verify_prop1_and_self_duality()
    c8_src, covers, seen, calls, preserved = verify_class3_optimum()
    print(
        f"CLASS3_OPTIMUM_OK prop1_edges=9234 src_c8={c8_src} covers={covers} "
        f"cover_nodes={seen} embed_calls={calls} m_018={preserved}"
    )


if __name__ == "__main__":
    main()
