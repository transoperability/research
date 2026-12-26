#!/usr/bin/env python3
"""Pure-integer verification of the affine orbit partition (54 + 54 + 18 = 126),
stabilizer orders (1, 1, 3), unordered ratio sets, and short-cycle invariants
(6-cycles and 8-cycles, both through block 0 and total) separating the three
cyclic 19_3 Levi graph isomorphism classes.
"""


def fail(msg):
    raise RuntimeError("AFFINE_ORBITS_FAIL: " + msg)


def build_levi_adj(triple):
    adj = [set() for _ in range(38)]
    for r in range(19):
        for s in triple:
            u = r
            v = 19 + (r + s) % 19
            adj[u].add(v)
            adj[v].add(u)
    return adj


def count_simple_cycles_through_zero(adj, length):
    count = 0
    visited = {0}

    def dfs(u, depth):
        nonlocal count
        if depth == length - 1:
            if 0 in adj[u]:
                count += 1
            return
        for v in adj[u]:
            if v not in visited:
                visited.add(v)
                dfs(v, depth + 1)
                visited.remove(v)

    dfs(0, 0)
    return count // 2


def ratio_sets_for_triple(S):
    out = []
    for a in S:
        rem = sorted((r - a) % 19 for r in S if r != a)
        x, y = rem
        rats = tuple(sorted([(x * pow(y, -1, 19)) % 19, (y * pow(x, -1, 19)) % 19]))
        out.append(rats)
    return out


def main():
    valid = set()
    for u in range(1, 19):
        for v in range(u + 1, 19):
            diffs = sorted({
                min(u, 19 - u),
                min(v, 19 - v),
                min((v - u) % 19, 19 - (v - u) % 19),
            })
            if len(diffs) == 3 and (diffs[0] + diffs[1] == diffs[2] or sum(diffs) == 19):
                valid.add((0, u, v))

    if len(valid) != 126:
        fail(f"Expected 126 valid triples, got {len(valid)}")

    reps = ((0, 1, 3), (0, 1, 4), (0, 1, 8))
    expected_sizes = (54, 54, 18)
    expected_stabs = ([(0, 1)], [(0, 1)], [(0, 1), (1, 11), (8, 7)])
    expected_ratios = (
        [(3, 13), (9, 17), (7, 11)],
        [(4, 5), (6, 16), (14, 15)],
        [(8, 12), (8, 12), (8, 12)],
    )

    orbits = []
    for idx, S in enumerate(reps):
        if ratio_sets_for_triple(S) != expected_ratios[idx]:
            fail(f"Ratio set mismatch for {S}: {ratio_sets_for_triple(S)} != {expected_ratios[idx]}")
        orb = set()
        stab = []
        for a in S:
            for b in range(1, 19):
                T = tuple(sorted(((x - a) * b) % 19 for x in S))
                orb.add(T)
                if T == S:
                    stab.append((a, b))
        if len(orb) != expected_sizes[idx]:
            fail(f"Orbit size mismatch for {S}: {len(orb)} != {expected_sizes[idx]}")
        if sorted(stab) != sorted(expected_stabs[idx]):
            fail(f"Stabilizer mismatch for {S}: {stab}")
        if not orb.issubset(valid):
            fail(f"Orbit for {S} contains invalid triple")
        orbits.append(orb)

    if not (orbits[0].isdisjoint(orbits[1]) and orbits[0].isdisjoint(orbits[2]) and orbits[1].isdisjoint(orbits[2])):
        fail("Orbits are not pairwise disjoint")
    if (orbits[0] | orbits[1] | orbits[2]) != valid:
        fail("Union of three orbits does not equal all 126 valid triples")

    c6 = [count_simple_cycles_through_zero(build_levi_adj(S), 6) for S in reps]
    c8 = [count_simple_cycles_through_zero(build_levi_adj(S), 8) for S in reps]
    total_c6 = [19 * c // 3 for c in c6]
    total_c8 = [19 * c // 4 for c in c8]

    if c6 != [6, 3, 3] or total_c6 != [38, 19, 19]:
        fail(f"Unexpected 6-cycle counts: through_0={c6}, total={total_c6}")
    if c8 != [4, 4, 0] or total_c8 != [19, 19, 0]:
        fail(f"Unexpected 8-cycle counts: through_0={c8}, total={total_c8}")

    print(
        f"AFFINE_ORBITS_OK total={len(valid)} sizes={sorted(len(o) for o in orbits)} "
        f"c6={c6} c8={c8} total_c6={total_c6} total_c8={total_c8}"
    )


if __name__ == "__main__":
    main()
