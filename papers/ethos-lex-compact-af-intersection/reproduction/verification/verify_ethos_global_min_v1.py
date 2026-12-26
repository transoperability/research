#!/usr/bin/env python3
"""Pure-integer verifier for the global 7-attack lower bound, uniqueness of F2
at 7 attacks on A_6, functional-digraph symmetry on A_6, and the exact
combinatorial classification of the 49 stable realizations of E1 = stb(F1).

Zero floats, zero divisions, zero asserts, zero randomness, zero file writes:
safe under both `python3 -I -B -W default` and `python3 -I -B -O -W default`
with byte-identical stdout.
"""

import itertools


def eval_stb_6(adj: list[int]) -> list[int]:
    stb: list[int] = []
    for s in range(64):
        is_cf = True
        rng = s
        for u in range(6):
            if (s >> u) & 1:
                if adj[u] & s:
                    is_cf = False
                    break
                rng |= adj[u]
        if is_cf and rng == 63:
            stb.append(s)
    return stb


def is_symmetric_realizable_6(stb_list: list[int]) -> bool:
    adj_sym = [0, 0, 0, 0, 0, 0]
    for u in range(6):
        for v in range(u + 1, 6):
            pair = (1 << u) | (1 << v)
            covered = False
            for s in stb_list:
                if (s & pair) == pair:
                    covered = True
                    break
            if not covered:
                adj_sym[u] |= 1 << v
                adj_sym[v] |= 1 << u
    return eval_stb_6(adj_sym) == stb_list


def canon_family_6(stb_list: list[int]) -> tuple[int, ...]:
    best: tuple[int, ...] | None = None
    for perm in itertools.permutations(range(6)):
        ns: list[int] = []
        for s in stb_list:
            m = 0
            for u in range(6):
                if (s >> u) & 1:
                    m |= 1 << perm[u]
            ns.append(m)
        ns.sort()
        cand = tuple(ns)
        if best is None or cand < best:
            best = cand
    if best is None:
        raise RuntimeError("Empty canonical family")
    return best


def verify_functional_digraphs_6() -> tuple[int, int]:
    """Check all 5^6 = 15,625 loopless functional digraphs on A_6."""
    choices = [[u for u in range(6) if u != v] for v in range(6)]
    compact_cnt = 0
    asym_cnt = 0
    for p0 in choices[0]:
        for p1 in choices[1]:
            for p2 in choices[2]:
                for p3 in choices[3]:
                    for p4 in choices[4]:
                        for p5 in choices[5]:
                            adj = [0, 0, 0, 0, 0, 0]
                            adj[p0] |= 1 << 0
                            adj[p1] |= 1 << 1
                            adj[p2] |= 1 << 2
                            adj[p3] |= 1 << 3
                            adj[p4] |= 1 << 4
                            adj[p5] |= 1 << 5
                            stb = eval_stb_6(adj)
                            if not stb:
                                continue
                            union = 0
                            for s in stb:
                                union |= s
                            if union != 63:
                                continue
                            compact_cnt += 1
                            if not is_symmetric_realizable_6(stb):
                                asym_cnt += 1
    if asym_cnt != 0:
        raise RuntimeError(f"Found asymmetric functional digraph on A_6: {asym_cnt}")
    return compact_cnt, asym_cnt


def verify_7_attack_uniqueness_6() -> tuple[int, int]:
    """Check all 31,250 loopless AFs on A_6 with |R|=7, indeg>=1, indeg(0)=2."""
    in0_choices = list(itertools.combinations([1, 2, 3, 4, 5], 2))
    other_choices = [[u for u in range(6) if u != v] for v in range(1, 6)]
    asym_count = 0
    canon_set: set[tuple[int, ...]] = set()

    for p0 in in0_choices:
        for p1 in other_choices[0]:
            for p2 in other_choices[1]:
                for p3 in other_choices[2]:
                    for p4 in other_choices[3]:
                        for p5 in other_choices[4]:
                            adj = [0, 0, 0, 0, 0, 0]
                            for u in p0:
                                adj[u] |= 1 << 0
                            adj[p1] |= 1 << 1
                            adj[p2] |= 1 << 2
                            adj[p3] |= 1 << 3
                            adj[p4] |= 1 << 4
                            adj[p5] |= 1 << 5
                            stb = eval_stb_6(adj)
                            if not stb:
                                continue
                            union = 0
                            for s in stb:
                                union |= s
                            if union != 63:
                                continue
                            if not is_symmetric_realizable_6(stb):
                                asym_count += 1
                                canon_set.add(canon_family_6(stb))

    e2_sets = [
        (1 << 0) | (1 << 1) | (1 << 4),
        (1 << 0) | (1 << 2) | (1 << 5),
        (1 << 0) | (1 << 4) | (1 << 5),
        (1 << 1) | (1 << 2) | (1 << 3),
    ]
    e2_canon = canon_family_6(sorted(e2_sets))
    if asym_count != 60 or canon_set != {e2_canon}:
        raise RuntimeError(
            f"Unexpected 7-attack uniqueness result: asym={asym_count}, classes={len(canon_set)}"
        )
    return asym_count, len(canon_set)


def verify_e1_classification() -> dict[int, int]:
    """Verify exact equivalence between analytical conditions and 49 realizations of E1."""
    e1_target = sorted([
        (1 << 0) | (1 << 1) | (1 << 3),
        (1 << 0) | (1 << 2) | (1 << 4),
        (1 << 1) | (1 << 2) | (1 << 5),
    ])
    absent_e1 = [(0, 5), (1, 4), (2, 3), (3, 4), (3, 5), (4, 5)]
    cand_e1 = [(u, v) for u, v in absent_e1] + [(v, u) for u, v in absent_e1]

    size_counts: dict[int, int] = {8: 0, 9: 0, 10: 0, 11: 0}
    total_reals = 0

    for mask in range(1 << 12):
        edge_set = {cand_e1[i] for i in range(12) if (mask >> i) & 1}
        adj = [0, 0, 0, 0, 0, 0]
        for u, v in edge_set:
            adj[u] |= 1 << v
        is_stb_e1 = eval_stb_6(adj) == e1_target

        # Analytical characterization:
        has_forced = {(3, 2), (4, 1), (5, 0)}.issubset(edge_set)
        x0 = (0, 5) in edge_set
        x1 = (1, 4) in edge_set
        x2 = (2, 3) in edge_set
        not_all_outward = not (x0 and x1 and x2)
        pair_34 = ((3, 4) in edge_set or (4, 3) in edge_set) and (x1 or (3, 4) in edge_set) and (x2 or (4, 3) in edge_set)
        pair_35 = ((3, 5) in edge_set or (5, 3) in edge_set) and (x0 or (3, 5) in edge_set) and (x2 or (5, 3) in edge_set)
        pair_45 = ((4, 5) in edge_set or (5, 4) in edge_set) and (x0 or (4, 5) in edge_set) and (x1 or (5, 4) in edge_set)
        analytical_ok = has_forced and not_all_outward and pair_34 and pair_35 and pair_45

        if is_stb_e1 != analytical_ok:
            raise RuntimeError(f"Analytical mismatch for {sorted(edge_set)}: stb={is_stb_e1}, ana={analytical_ok}")
        if is_stb_e1:
            total_reals += 1
            sz = len(edge_set)
            if sz not in size_counts:
                raise RuntimeError(f"Unexpected E1 realization size {sz}")
            size_counts[sz] += 1

    if total_reals != 49 or size_counts != {8: 9, 9: 22, 10: 15, 11: 3}:
        raise RuntimeError(f"Unexpected E1 counts: total={total_reals}, sizes={size_counts}")
    return size_counts


def verify_negative_controls() -> int:
    # Control 1: Removing (3,0) from R2 breaks stb(F2)
    r2_minus = [(1, 5), (5, 1), (2, 4), (4, 2), (4, 3), (5, 3)]
    adj1 = [0, 0, 0, 0, 0, 0]
    for u, v in r2_minus:
        adj1[u] |= 1 << v
    e2_target = sorted([
        (1 << 0) | (1 << 1) | (1 << 4),
        (1 << 0) | (1 << 2) | (1 << 5),
        (1 << 0) | (1 << 4) | (1 << 5),
        (1 << 1) | (1 << 2) | (1 << 3),
    ])
    if eval_stb_6(adj1) == e2_target:
        raise RuntimeError("Negative control 1 failed: R2 minus (3,0) should not realize E2")

    # Control 2: Adding all three outward edges (0,5),(1,4),(2,3) to R1 creates extra stable {0,1,2}
    r1_bad = [(3, 2), (4, 1), (5, 0), (0, 5), (1, 4), (2, 3), (3, 4), (3, 5), (4, 5)]
    adj2 = [0, 0, 0, 0, 0, 0]
    for u, v in r1_bad:
        adj2[u] |= 1 << v
    if (1 << 0) | (1 << 1) | (1 << 2) not in eval_stb_6(adj2):
        raise RuntimeError("Negative control 2 failed: {0,1,2} should become stable")

    # Control 3: Odd directed 3-cycle + 3-cycle functional digraph has 0 stable extensions
    adj3 = [0, 0, 0, 0, 0, 0]
    for u, v in [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)]:
        adj3[u] |= 1 << v
    if eval_stb_6(adj3) != []:
        raise RuntimeError("Negative control 3 failed: disjoint 3-cycles should have no stable extensions")

    return 3


def main() -> None:
    func_compact, func_asym = verify_functional_digraphs_6()
    asym7_cnt, asym7_classes = verify_7_attack_uniqueness_6()
    e1_sizes = verify_e1_classification()
    neg_controls = verify_negative_controls()
    print(
        f"ETHOS_GLOBAL_MIN_VERIFIED "
        f"func6_compact={func_compact} "
        f"func6_asym={func_asym} "
        f"n6_7atk_asym_indeg0_2={asym7_cnt} "
        f"n6_7atk_classes={asym7_classes} "
        f"e1_total=49 "
        f"e1_sizes=8:{e1_sizes[8]},9:{e1_sizes[9]},10:{e1_sizes[10]},11:{e1_sizes[11]} "
        f"neg_controls={neg_controls}"
    )


if __name__ == "__main__":
    main()
