#!/usr/bin/env python3
"""Pure-integer exhaustive verification of Proposition (Core rigidity of F2)
and comparison with the Baumann et al. three-extension family F1 on A_6.

Zero floats, zero randomness, zero asserts: safe under both `python3 -I -B`
and `python3 -I -B -O` with byte-identical stdout.
"""


def popcount6(mask: int) -> int:
    c = 0
    for i in range(6):
        if (mask >> i) & 1:
            c += 1
    return c


def eval_semantics(adj: list[int]) -> tuple[list[int], list[int], list[int], list[int]]:
    """Return sorted bitmask lists (stb, sem, prf, stg) for an AF on A_6."""
    cf_sets: list[int] = []
    cf_ranges: list[int] = []
    adm_sets: list[int] = []
    adm_ranges: list[int] = []
    stb_sets: list[int] = []

    for s in range(64):
        is_cf = True
        rng = s
        atk_only = 0
        for u in range(6):
            if (s >> u) & 1:
                if adj[u] & s:
                    is_cf = False
                    break
                rng |= adj[u]
                atk_only |= adj[u]
        if not is_cf:
            continue
        cf_sets.append(s)
        cf_ranges.append(rng)
        if rng == 63:
            stb_sets.append(s)

        # Admissible: every w attacking any member of s must be in atk_only (or rng)
        is_adm = True
        for w in range(6):
            if (adj[w] & s) and not ((atk_only >> w) & 1):
                is_adm = False
                break
        if is_adm:
            adm_sets.append(s)
            adm_ranges.append(rng)

    # Stage: CF sets with inclusion-maximal range
    stg_sets: list[int] = []
    for i, s in enumerate(cf_sets):
        r_i = cf_ranges[i]
        is_max = True
        for j in range(len(cf_sets)):
            r_j = cf_ranges[j]
            if r_j != r_i and ((r_i & r_j) == r_i):
                is_max = False
                break
        if is_max:
            stg_sets.append(s)

    # Semi-stable: admissible sets with inclusion-maximal range
    sem_sets: list[int] = []
    for i, s in enumerate(adm_sets):
        r_i = adm_ranges[i]
        is_max = True
        for j in range(len(adm_sets)):
            r_j = adm_ranges[j]
            if r_j != r_i and ((r_i & r_j) == r_i):
                is_max = False
                break
        if is_max:
            sem_sets.append(s)

    # Preferred: inclusion-maximal admissible sets
    prf_sets: list[int] = []
    for i, s in enumerate(adm_sets):
        is_max = True
        for j in range(len(adm_sets)):
            t = adm_sets[j]
            if t != s and ((s & t) == s):
                is_max = False
                break
        if is_max:
            prf_sets.append(s)

    return (
        sorted(stb_sets),
        sorted(sem_sets),
        sorted(prf_sets),
        sorted(stg_sets),
    )


def eval_stb_only(adj: list[int]) -> list[int]:
    stb_sets: list[int] = []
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
            stb_sets.append(s)
    return sorted(stb_sets)


def bits_from_sets(ext_list: list[list[int]]) -> list[int]:
    out = []
    for ext in ext_list:
        m = 0
        for u in ext:
            m |= 1 << u
        out.append(m)
    return sorted(out)


def absent_pairs_for_family(family_masks: list[int]) -> list[tuple[int, int]]:
    pairs: list[tuple[int, int]] = []
    for u in range(6):
        for v in range(u + 1, 6):
            pair_mask = (1 << u) | (1 << v)
            covered = False
            for m in family_masks:
                if (m & pair_mask) == pair_mask:
                    covered = True
                    break
            if not covered:
                pairs.append((u, v))
    return pairs


def edges_to_adj(edges: list[tuple[int, int]]) -> list[int]:
    adj = [0, 0, 0, 0, 0, 0]
    for u, v in edges:
        adj[u] |= 1 << v
    return adj


def main() -> None:
    e2_target = bits_from_sets([[0, 1, 4], [0, 2, 5], [0, 4, 5], [1, 2, 3]])
    e1_target = bits_from_sets([[0, 1, 3], [0, 2, 4], [1, 2, 5]])

    r2_core = [(1, 5), (5, 1), (2, 4), (4, 2), (4, 3), (5, 3), (3, 0)]
    r2_core_set = set(r2_core)

    absent_e2 = absent_pairs_for_family(e2_target)
    if len(absent_e2) != 5:
        raise RuntimeError(f"Expected 5 absent pairs for E2, got {len(absent_e2)}")

    cand_e2 = [(u, v) for u, v in absent_e2] + [(v, u) for u, v in absent_e2]
    e2_realizations: list[list[tuple[int, int]]] = []
    for mask in range(1 << len(cand_e2)):
        edges = [cand_e2[i] for i in range(len(cand_e2)) if (mask >> i) & 1]
        if eval_stb_only(edges_to_adj(edges)) == e2_target:
            e2_realizations.append(edges)

    if len(e2_realizations) != 4:
        raise RuntimeError(f"Expected 4 E2 realizations, got {len(e2_realizations)}")

    e2_sizes = sorted(len(r) for r in e2_realizations)
    if e2_sizes != [7, 8, 8, 9]:
        raise RuntimeError(f"Unexpected E2 realization sizes: {e2_sizes}")

    allowed_extra = {(3, 4), (3, 5)}
    all_four_sem_eq = 0
    min_e2_count = 0
    for edges in e2_realizations:
        edge_set = set(edges)
        if not r2_core_set.issubset(edge_set):
            raise RuntimeError(f"E2 realization missing core R2: {edges}")
        extra = edge_set - r2_core_set
        if not extra.issubset(allowed_extra):
            raise RuntimeError(f"Unexpected extra edges in E2 realization: {extra}")
        if len(edges) == 7:
            min_e2_count += 1
        stb_s, sem_s, prf_s, stg_s = eval_semantics(edges_to_adj(edges))
        if stb_s == e2_target and sem_s == e2_target and prf_s == e2_target and stg_s == e2_target:
            all_four_sem_eq += 1

    if min_e2_count != 1 or all_four_sem_eq != 4:
        raise RuntimeError(
            f"Unexpected E2 min/equality counts: min={min_e2_count}, eq={all_four_sem_eq}"
        )

    absent_e1 = absent_pairs_for_family(e1_target)
    if len(absent_e1) != 6:
        raise RuntimeError(f"Expected 6 absent pairs for E1, got {len(absent_e1)}")

    cand_e1 = [(u, v) for u, v in absent_e1] + [(v, u) for u, v in absent_e1]
    e1_realizations: list[list[tuple[int, int]]] = []
    for mask in range(1 << len(cand_e1)):
        edges = [cand_e1[i] for i in range(len(cand_e1)) if (mask >> i) & 1]
        if eval_stb_only(edges_to_adj(edges)) == e1_target:
            e1_realizations.append(edges)

    if len(e1_realizations) != 49:
        raise RuntimeError(f"Expected 49 E1 realizations, got {len(e1_realizations)}")

    e1_min_attacks = min(len(r) for r in e1_realizations)
    e1_min_count = sum(1 for r in e1_realizations if len(r) == e1_min_attacks)
    if e1_min_attacks != 8 or e1_min_count != 9:
        raise RuntimeError(
            f"Unexpected E1 min stats: min={e1_min_attacks}, count={e1_min_count}"
        )

    # Negative controls: removing (3,0) or adding (0,3) to R2 breaks E2 realization
    neg_controls = 0
    r2_minus = [e for e in r2_core_set if e != (3, 0)]
    if eval_stb_only(edges_to_adj(r2_minus)) == e2_target:
        raise RuntimeError("Negative control failed: removing (3,0) preserved E2")
    neg_controls += 1
    r2_plus = list(r2_core_set) + [(0, 3)]
    if eval_stb_only(edges_to_adj(r2_plus)) == e2_target:
        raise RuntimeError("Negative control failed: adding (0,3) preserved E2")
    neg_controls += 1

    print(
        f"ETHOS_F2_RIGIDITY_VERIFIED "
        f"e2_realizations={len(e2_realizations)} "
        f"e2_min_attacks=7 "
        f"e2_min_count={min_e2_count} "
        f"e2_all_four_sem_eq={all_four_sem_eq} "
        f"e1_realizations={len(e1_realizations)} "
        f"e1_min_attacks={e1_min_attacks} "
        f"e1_min_count={e1_min_count} "
        f"neg_controls={neg_controls}"
    )


if __name__ == "__main__":
    main()
