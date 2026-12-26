"""Independent verification of minimum-placement counts for two-pattern definite-entry colorability.

Verifies:
1. Exact characterization and count formula prod_r |V(C_r)| * tau(C_r) by exhaustive
   brute-force enumeration on synthetic loopless multigraphs exercising isolated heads,
   parallel links, and multiple connected components.
2. Exact multigraph Kirchhoff matrix-tree determinant counts for all five archived
   EPANET benchmarks via two independent exact-integer algorithms on distinct cofactors:
   (a) fraction-free Bareiss elimination on L^{(n-1)}, and
   (b) Hadamard-bounded modular CRT Gaussian elimination on L^{(0)}.
3. Parallel-link and isolated-head audit on all five benchmarks, including the
   three-pump parallel cut-set in anytown-3.inp.
4. Complete exhaustive verification of all 33,536 minimum (four-sensor) placements
   on hanoi-3.inp under both M and Mbar definite-entry propagation.
"""

from collections import Counter, defaultdict
from itertools import combinations
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent

BENCHMARKS = [
    ("Hanoi", "hanoi-3.inp", 34, 32, 1, 0, 0, 1048),
    ("AnyTown", "anytown-3.inp", 46, 25, 1, 0, 1, 591031746),
    ("Net3", "net3-bio.inp", 119, 97, 1, 0, 0, 1747746281656800),
    (
        "DTown",
        "d-town.inp",
        459,
        407,
        1,
        0,
        0,
        64649618873384278128802724271599124480,
    ),
    (
        "LTown",
        "KIOS_L-TOWN.inp",
        909,
        785,
        1,
        0,
        0,
        26815749353114364603158881493990686409177477281537978272238348021665142173055021589037347574673330229649352952329273344,
    ),
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parse_epanet(path):
    sections = {}
    section = ""
    for raw in path.read_text(errors="ignore").splitlines():
        row = raw.split(";", 1)[0].split()
        if not row:
            continue
        if row[0].startswith("[") and row[0].endswith("]"):
            section = row[0].upper()
        elif section:
            sections.setdefault(section, []).append(row)
    heads = [
        row[0]
        for key in ("[JUNCTIONS]", "[RESERVOIRS]", "[TANKS]")
        for row in sections.get(key, [])
    ]
    links = [
        (key, row[0], row[1], row[2])
        for key in ("[PIPES]", "[PUMPS]", "[VALVES]")
        for row in sections.get(key, [])
    ]
    require(len(set(heads)) == len(heads), f"Duplicate head ID in {path.name}")
    link_ids = [lid for _, lid, _, _ in links]
    require(len(set(link_ids)) == len(link_ids), f"Duplicate link ID in {path.name}")
    head_set = set(heads)
    for _, lid, u, v in links:
        require(u in head_set and v in head_set, f"Unknown endpoint on link {lid} in {path.name}")
        require(u != v, f"Self-loop on link {lid} in {path.name}")
    return heads, links


def connected_components(heads, edges):
    adj = {h: [] for h in heads}
    for eid, u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = set()
    comps = []
    for h in heads:
        if h in seen:
            continue
        stack = [h]
        seen.add(h)
        verts = []
        while stack:
            cur = stack.pop()
            verts.append(cur)
            for nb in adj[cur]:
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        vset = set(verts)
        cedges = [(eid, u, v) for eid, u, v in edges if u in vset and v in vset]
        comps.append((verts, cedges))
    return comps


def build_laplacian(verts, edges):
    idx = {v: i for i, v in enumerate(verts)}
    n = len(verts)
    lap = [[0] * n for _ in range(n)]
    for _, u, v in edges:
        iu, iv = idx[u], idx[v]
        require(iu != iv, "Self-loop encountered while building Laplacian")
        lap[iu][iu] += 1
        lap[iv][iv] += 1
        lap[iu][iv] -= 1
        lap[iv][iu] -= 1
    return lap


def det_bareiss(mat):
    n = len(mat)
    if n == 0:
        return 1
    m = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k in range(n):
        if m[k][k] == 0:
            swap = -1
            for i in range(k + 1, n):
                if m[i][k] != 0:
                    swap = i
                    break
            if swap == -1:
                return 0
            m[k], m[swap] = m[swap], m[k]
            sign = -sign
        piv = m[k][k]
        row_k = m[k]
        for i in range(k + 1, n):
            row_i = m[i]
            rik = row_i[k]
            if rik == 0:
                for j in range(k + 1, n):
                    if row_i[j]:
                        num = row_i[j] * piv
                        require(num % prev == 0, "Bareiss exact division failed")
                        row_i[j] = num // prev
            else:
                for j in range(k + 1, n):
                    num = row_i[j] * piv - rik * row_k[j]
                    require(num % prev == 0, "Bareiss exact division failed")
                    row_i[j] = num // prev
                row_i[k] = 0
        prev = piv
    return sign * m[n - 1][n - 1]


def is_prime_64(n):
    if n < 2:
        return False
    for d in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == d:
            return True
        if n % d == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def det_mod(mat, p):
    n = len(mat)
    if n == 0:
        return 1
    m = [[x % p for x in row] for row in mat]
    det = 1
    for k in range(n):
        piv = -1
        for i in range(k, n):
            if m[i][k]:
                piv = i
                break
        if piv == -1:
            return 0
        if piv != k:
            m[k], m[piv] = m[piv], m[k]
            det = (p - det) % p
        val = m[k][k]
        det = (det * val) % p
        inv = pow(val, p - 2, p)
        row_k = m[k]
        for i in range(k + 1, n):
            row_i = m[i]
            rik = row_i[k]
            if rik:
                factor = (rik * inv) % p
                for j in range(k + 1, n):
                    if row_k[j]:
                        row_i[j] = (row_i[j] - factor * row_k[j]) % p
    return det


def det_crt_nonneg(mat):
    n = len(mat)
    if n == 0:
        return 1
    bound = 1
    for row in mat:
        s2 = sum(x * x for x in row)
        bound *= math.isqrt(s2) + 1
    primes = []
    prod = 1
    cand = (1 << 61) - 1
    while prod <= bound:
        if is_prime_64(cand):
            primes.append(cand)
            prod *= cand
        cand -= 2
    val = 0
    mod = 1
    for p in primes:
        r = det_mod(mat, p)
        k = ((r - val) % p) * pow(mod, p - 2, p) % p
        val += mod * k
        mod *= p
    return val


def component_spanning_trees(verts, edges):
    if len(verts) == 1:
        require(len(edges) == 0, "Isolated vertex component cannot have loopless edges")
        return 1
    lap = build_laplacian(verts, edges)
    minor_last = [row[:-1] for row in lap[:-1]]
    minor_first = [row[1:] for row in lap[1:]]
    tau_bareiss = det_bareiss(minor_last)
    tau_crt = det_crt_nonneg(minor_first)
    require(tau_bareiss == tau_crt, f"Determinant mismatch: {tau_bareiss} != {tau_crt}")
    require(tau_bareiss > 0, "Connected component must have positive spanning-tree count")
    return tau_bareiss


def is_spanning_tree(verts, edges):
    if len(edges) != len(verts) - 1:
        return False
    parent = {v: v for v in verts}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for _, u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        parent[ru] = rv
    return len({find(v) for v in verts}) == 1


def build_bitmask_patterns(heads, edges):
    coords = [("flow", eid) for eid, _, _ in edges] + [("head", h) for h in heads]
    cidx = {c: i for i, c in enumerate(coords)}
    mbar = {c: 0 for c in coords}
    for eid, u, v in edges:
        fc = ("flow", eid)
        hu = ("head", u)
        hv = ("head", v)
        mbar[fc] |= (1 << cidx[hu]) | (1 << cidx[hv])
        mbar[hu] |= 1 << cidx[fc]
        mbar[hv] |= 1 << cidx[fc]
    masks_mbar = [mbar[c] for c in coords]
    masks_m = [
        mbar[c] | ((1 << cidx[c]) if c[0] == "flow" else 0) for c in coords
    ]
    return coords, cidx, masks_m, masks_mbar


def passes_definite(seed_mask, full_mask, row_masks):
    white = full_mask ^ seed_mask
    while True:
        forced = 0
        for rm in row_masks:
            rem = white & rm
            if rem and (rem & (rem - 1)) == 0:
                forced |= rem
        if not forced:
            return white == 0
        white ^= forced


def verify_synthetic_edge_cases():
    cases = [
        (
            "isolated_single",
            ["h0"],
            [],
            1,
        ),
        (
            "triple_parallel_plus_isolated",
            ["u", "v", "iso"],
            [("e1", "u", "v"), ("e2", "u", "v"), ("e3", "u", "v")],
            6,
        ),
        (
            "doubled_triangle_plus_isolated_plus_edge",
            ["a", "b", "c", "iso", "x", "y"],
            [
                ("e1", "a", "b"),
                ("e2", "a", "b"),
                ("e3", "b", "c"),
                ("e4", "c", "a"),
                ("e5", "x", "y"),
            ],
            30,
        ),
    ]
    for name, heads, edges, expected_count in cases:
        comps = connected_components(heads, edges)
        m, n, c = len(edges), len(heads), len(comps)
        budget = m - n + 2 * c
        formula_count = 1
        for verts, cedges in comps:
            formula_count *= len(verts) * component_spanning_trees(verts, cedges)
        require(
            formula_count == expected_count,
            f"Synthetic {name}: formula {formula_count} != expected {expected_count}",
        )
        coords, cidx, masks_m, masks_mbar = build_bitmask_patterns(heads, edges)
        full_mask = (1 << len(coords)) - 1
        # Confirm budget - 1 is infeasible
        if budget > 0:
            for sub in combinations(range(len(coords)), budget - 1):
                sm = sum(1 << i for i in sub)
                ok = passes_definite(sm, full_mask, masks_m) and passes_definite(
                    sm, full_mask, masks_mbar
                )
                require(not ok, f"Synthetic {name}: sub-budget placement passed")
        # Exhaustively test all placements of size budget
        passing = 0
        for sub in combinations(range(len(coords)), budget):
            sm = sum(1 << i for i in sub)
            ok = passes_definite(sm, full_mask, masks_m) and passes_definite(
                sm, full_mask, masks_mbar
            )
            chosen = {coords[i] for i in sub}
            char_ok = True
            for verts, cedges in comps:
                chosen_heads = [h for h in verts if ("head", h) in chosen]
                unmeasured_edges = [e for e in cedges if ("flow", e[0]) not in chosen]
                if len(chosen_heads) != 1 or not is_spanning_tree(verts, unmeasured_edges):
                    char_ok = False
                    break
            require(
                ok == char_ok,
                f"Synthetic {name}: characterization mismatch on {chosen}",
            )
            if ok:
                passing += 1
        require(
            passing == formula_count,
            f"Synthetic {name}: passing {passing} != formula {formula_count}",
        )
        print(
            f"SYNTHETIC_OK {name}: m={m} n={n} c={c} budget={budget} exact_min_placements={passing}"
        )


def verify_hanoi_exhaustive(heads, edges, expected_tau):
    coords, cidx, masks_m, masks_mbar = build_bitmask_patterns(heads, edges)
    full_mask = (1 << len(coords)) - 1
    head_indices = [cidx[("head", h)] for h in heads]
    all_heads_mask = sum(1 << hi for hi in head_indices)
    flow_idx = {eid: cidx[("flow", eid)] for eid, _, _ in edges}
    edge_ids = [eid for eid, _, _ in edges]
    edge_by_id = {eid: (eid, u, v) for eid, u, v in edges}

    tree_count = 0
    pass_count = 0
    non_tree_rejected = 0
    for chosen_flows in combinations(edge_ids, 3):
        chosen_set = set(chosen_flows)
        unmeasured = [edge_by_id[eid] for eid in edge_ids if eid not in chosen_set]
        fmask = (
            (1 << flow_idx[chosen_flows[0]])
            | (1 << flow_idx[chosen_flows[1]])
            | (1 << flow_idx[chosen_flows[2]])
        )
        if is_spanning_tree(heads, unmeasured):
            tree_count += 1
            for hi in head_indices:
                sm = fmask | (1 << hi)
                ok_m = passes_definite(sm, full_mask, masks_m)
                ok_mb = passes_definite(sm, full_mask, masks_mbar)
                require(ok_m and ok_mb, f"Hanoi spanning-tree placement failed: {chosen_flows}, {hi}")
                pass_count += 1
        else:
            # Even with every head measured, cyclic unmeasured flows block Mbar
            require(
                not passes_definite(fmask | all_heads_mask, full_mask, masks_mbar),
                f"Hanoi non-tree complement unexpectedly passed Mbar: {chosen_flows}",
            )
            non_tree_rejected += 1

    require(tree_count == expected_tau, f"Hanoi tree count {tree_count} != {expected_tau}")
    require(
        pass_count == len(heads) * expected_tau,
        f"Hanoi passing count {pass_count} != {len(heads) * expected_tau}",
    )
    require(
        tree_count + non_tree_rejected == math.comb(len(edges), 3),
        "Incomplete 3-link combination sweep",
    )
    # Also confirm 0 measured heads fails even with all 34 flows measured
    all_flows_mask = sum(1 << flow_idx[eid] for eid in edge_ids)
    require(
        not passes_definite(all_flows_mask, full_mask, masks_mbar),
        "Zero-head placement unexpectedly passed Mbar",
    )
    print(
        f"HANOI_EXHAUSTIVE_OK: trees={tree_count} heads={len(heads)} "
        f"passing_min_placements={pass_count} non_tree_3flow_rejected={non_tree_rejected}"
    )


def verify_benchmarks():
    for label, inp, exp_m, exp_n, exp_c, exp_iso, exp_par_classes, exp_tau in BENCHMARKS:
        heads, raw_links = parse_epanet(ROOT / "inputs" / inp)
        edges = [(lid, u, v) for _, lid, u, v in raw_links]
        comps = connected_components(heads, edges)
        m, n, c = len(edges), len(heads), len(comps)
        require((m, n, c) == (exp_m, exp_n, exp_c), f"Dimension mismatch on {label}")

        deg = Counter()
        pair_groups = defaultdict(list)
        for sec, lid, u, v in raw_links:
            deg[u] += 1
            deg[v] += 1
            pair_groups[tuple(sorted((u, v)))].append((sec, lid, u, v))
        isolated = sum(deg[h] == 0 for h in heads)
        parallel_classes = {k: v for k, v in pair_groups.items() if len(v) > 1}
        require(isolated == exp_iso, f"Isolated head count mismatch on {label}")
        require(
            len(parallel_classes) == exp_par_classes,
            f"Parallel class count mismatch on {label}",
        )

        tau_prod = 1
        min_placements = 1
        for verts, cedges in comps:
            tau_c = component_spanning_trees(verts, cedges)
            tau_prod *= tau_c
            min_placements *= len(verts) * tau_c
        require(tau_prod == exp_tau, f"Spanning-tree count mismatch on {label}")
        require(min_placements == n * exp_tau, f"Placement count mismatch on {label}")

        if label == "AnyTown":
            require(
                list(parallel_classes.keys()) == [("20", "40")],
                f"Unexpected AnyTown parallel endpoints: {list(parallel_classes.keys())}",
            )
            pumps = parallel_classes[("20", "40")]
            require(
                [(sec, lid) for sec, lid, _, _ in pumps]
                == [("[PUMPS]", "78"), ("[PUMPS]", "79"), ("[PUMPS]", "80")],
                f"Unexpected AnyTown parallel links: {pumps}",
            )
            require(deg["40"] == 3, f"Expected head 40 degree 3 in AnyTown, got {deg['40']}")
            # Compare against simple graph with parallel pumps collapsed
            simple_edges = []
            seen_pairs = set()
            for lid, u, v in edges:
                key = tuple(sorted((u, v)))
                if key in seen_pairs:
                    continue
                seen_pairs.add(key)
                simple_edges.append((lid, u, v))
            tau_simple = component_spanning_trees(heads, simple_edges)
            require(
                tau_prod == 3 * tau_simple and tau_simple == 197010582,
                f"AnyTown 3x bridge-bundle identity failed: {tau_prod} vs 3*{tau_simple}",
            )
            print(
                f"ANYTOWN_PARALLEL_OK: pumps 78,79,80 between (40,20), deg(40)=3, "
                f"tau_multi={tau_prod} = 3 * tau_simple={tau_simple}"
            )

        print(
            f"BENCHMARK_OK {label}: m={m} n={n} c={c} budget={m-n+2*c} "
            f"iso={isolated} par_classes={len(parallel_classes)} "
            f"tau={tau_prod} ({len(str(tau_prod))}d) "
            f"min_placements={min_placements} ({len(str(min_placements))}d)"
        )

        if label == "Hanoi":
            verify_hanoi_exhaustive(heads, edges, exp_tau)


def main():
    verify_synthetic_edge_cases()
    verify_benchmarks()
    print("ALL_MIN_PLACEMENT_COUNTS_VERIFIED")


if __name__ == "__main__":
    main()
