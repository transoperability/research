#!/usr/bin/env python3
"""Pure-integer verifier for Corollary (Four-semantics coincidence and
isomorphism classes of E1 = stb(F1) and E2 = stb(F2)) on A_6.

Zero floats, zero divisions, zero asserts, zero randomness, zero file writes:
safe under both `python3 -I -B -W default` and `python3 -I -B -O -W default`
with byte-identical stdout.
"""

import itertools


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def eval_all_6(adj: list[int]) -> tuple[list[int], list[int], list[int], list[int]]:
    cf: list[int] = []
    rng: dict[int, int] = {}
    for s in range(64):
        ok = True
        r = s
        for u in range(6):
            if (s >> u) & 1:
                if adj[u] & s:
                    ok = False
                    break
                r |= adj[u]
        if ok:
            cf.append(s)
            rng[s] = r

    adm: list[int] = []
    for s in cf:
        atk_by_s = rng[s] & ~s
        ok = True
        for u in range(6):
            if (s >> u) & 1:
                for v in range(6):
                    if (adj[v] >> u) & 1:
                        if not ((atk_by_s >> v) & 1):
                            ok = False
                            break
                if not ok:
                    break
        if ok:
            adm.append(s)

    stb = sorted(s for s in cf if rng[s] == 63)
    prf = sorted(m for m in adm if not any(m != o and (m & o) == m for o in adm))
    sem = sorted(m for m in adm if not any(rng[m] != rng[o] and (rng[m] & rng[o]) == rng[m] for o in adm))
    stg = sorted(m for m in cf if not any(rng[m] != rng[o] and (rng[m] & rng[o]) == rng[m] for o in cf))
    return stb, sem, prf, stg


def canon_adj_under_perms(adj: tuple[int, ...], perms: list[tuple[int, ...]]) -> tuple[int, ...]:
    best: tuple[int, ...] | None = None
    for perm in perms:
        nadj = [0, 0, 0, 0, 0, 0]
        for u in range(6):
            for v in range(6):
                if (adj[u] >> v) & 1:
                    nadj[perm[u]] |= 1 << perm[v]
        cand = tuple(nadj)
        if best is None or cand < best:
            best = cand
    if best is None:
        raise RuntimeError("Empty permutation list")
    return best


def verify_e1_four_sem_and_orbits() -> tuple[int, dict[int, int]]:
    e1_target = sorted([
        (1 << 0) | (1 << 1) | (1 << 3),
        (1 << 0) | (1 << 2) | (1 << 4),
        (1 << 1) | (1 << 2) | (1 << 5),
    ])
    e1_set = set(e1_target)
    all_perms = list(itertools.permutations(range(6)))

    aut_e1: list[tuple[int, ...]] = []
    for p in all_perms:
        mapped = set()
        for s in e1_target:
            ns = 0
            for u in range(6):
                if (s >> u) & 1:
                    ns |= 1 << p[u]
            mapped.add(ns)
        if mapped == e1_set:
            aut_e1.append(p)
    require(len(aut_e1) == 6, f"expected |Aut(E1)|=6, got {len(aut_e1)}")

    absent_e1 = [(0, 5), (1, 4), (2, 3), (3, 4), (3, 5), (4, 5)]
    cand_e1 = [(u, v) for u, v in absent_e1] + [(v, u) for u, v in absent_e1]

    total = 0
    four_eq = 0
    by_size: dict[int, list[tuple[int, ...]]] = {8: [], 9: [], 10: [], 11: []}
    for mask in range(1 << 12):
        edge_set = {cand_e1[i] for i in range(12) if (mask >> i) & 1}
        adj = [0, 0, 0, 0, 0, 0]
        for u, v in edge_set:
            adj[u] |= 1 << v
        stb, sem, prf, stg = eval_all_6(adj)
        if stb == e1_target:
            total += 1
            if sem == stb and prf == stb and stg == stb:
                four_eq += 1
            by_size[len(edge_set)].append(tuple(adj))

    require(total == 49, f"expected 49 realizations of E1, got {total}")
    require(four_eq == 49, f"expected 49/49 four-semantics equality, got {four_eq}")

    orbit_counts: dict[int, int] = {}
    for sz in (8, 9, 10, 11):
        orbits_aut: dict[tuple[int, ...], int] = {}
        orbits_s6: set[tuple[int, ...]] = set()
        for adj in by_size[sz]:
            c_aut = canon_adj_under_perms(adj, aut_e1)
            orbits_aut[c_aut] = orbits_aut.get(c_aut, 0) + 1
            orbits_s6.add(canon_adj_under_perms(adj, all_perms))
        require(len(orbits_aut) == len(orbits_s6), f"Aut(E1) vs S6 orbit mismatch at size {sz}")
        orbit_counts[sz] = len(orbits_aut)
        if sz == 8:
            require(sorted(orbits_aut.values()) == [3, 6], f"expected size-8 orbit sizes [3, 6], got {sorted(orbits_aut.values())}")

    require(orbit_counts == {8: 2, 9: 5, 10: 3, 11: 1}, f"unexpected E1 orbit counts: {orbit_counts}")
    return four_eq, orbit_counts


def verify_e2_orbits() -> int:
    e2_target = sorted([
        (1 << 0) | (1 << 1) | (1 << 4),
        (1 << 0) | (1 << 2) | (1 << 5),
        (1 << 0) | (1 << 4) | (1 << 5),
        (1 << 1) | (1 << 2) | (1 << 3),
    ])
    e2_set = set(e2_target)
    all_perms = list(itertools.permutations(range(6)))
    aut_e2 = []
    for p in all_perms:
        mapped = set()
        for s in e2_target:
            ns = 0
            for u in range(6):
                if (s >> u) & 1:
                    ns |= 1 << p[u]
            mapped.add(ns)
        if mapped == e2_set:
            aut_e2.append(p)
    require(len(aut_e2) == 2, f"expected |Aut(E2)|=2, got {len(aut_e2)}")

    r2 = [(1, 5), (5, 1), (2, 4), (4, 2), (3, 0), (4, 3), (5, 3)]
    opt = [(3, 4), (3, 5)]
    orbits = set()
    for mask in range(4):
        edges = list(r2)
        for i in range(2):
            if (mask >> i) & 1:
                edges.append(opt[i])
        adj = [0, 0, 0, 0, 0, 0]
        for u, v in edges:
            adj[u] |= 1 << v
        orbits.add(canon_adj_under_perms(tuple(adj), aut_e2))
    require(len(orbits) == 3, f"expected 3 E2 isomorphism classes, got {len(orbits)}")
    return len(orbits)


def verify_negative_controls() -> int:
    e1_target = sorted([
        (1 << 0) | (1 << 1) | (1 << 3),
        (1 << 0) | (1 << 2) | (1 << 4),
        (1 << 1) | (1 << 2) | (1 << 5),
    ])
    # NC1: outward triple (0,5),(1,4),(2,3) creates {0,1,2} in prf
    adj1 = [0, 0, 0, 0, 0, 0]
    for u, v in [(3, 2), (4, 1), (5, 0), (0, 5), (1, 4), (2, 3), (3, 4), (3, 5), (4, 5)]:
        adj1[u] |= 1 << v
    _, _, prf1, _ = eval_all_6(adj1)
    require(prf1 != e1_target, "NC1 must fail prf == E1")

    # NC2: removing forced inward attack (3,2) from a size-8 realization breaks prf == E1
    adj2 = [0, 0, 0, 0, 0, 0]
    for u, v in [(4, 1), (5, 0), (0, 5), (3, 4), (3, 5), (4, 5), (5, 4)]:
        adj2[u] |= 1 << v
    _, _, prf2, _ = eval_all_6(adj2)
    require(prf2 != e1_target, "NC2 must fail prf == E1")

    # NC3: permutation (0,1,2,4,3,5) does not preserve E1
    e1_set = set(e1_target)
    bad_p = (0, 1, 2, 4, 3, 5)
    mapped = set()
    for s in e1_target:
        ns = 0
        for u in range(6):
            if (s >> u) & 1:
                ns |= 1 << bad_p[u]
        mapped.add(ns)
    require(mapped != e1_set, "NC3 must not preserve E1")
    return 3


def main() -> None:
    four_eq, orbit_counts = verify_e1_four_sem_and_orbits()
    e2_orbits = verify_e2_orbits()
    neg = verify_negative_controls()
    print(
        f"ETHOS_E1_ORBITS_VERIFIED e1_four_sem_eq={four_eq}/49 "
        f"e1_iso_classes=8:{orbit_counts[8]},9:{orbit_counts[9]},10:{orbit_counts[10]},11:{orbit_counts[11]} "
        f"e1_iso_total=11 e2_iso_total={e2_orbits} neg_controls={neg}"
    )


if __name__ == "__main__":
    main()
