#!/usr/bin/env python3
"""Independent stdlib-only (-O immune) Farkas tree & Condorcet-dimension verifier.

Reconstructs every symmetry group G <= S_m, committee orbits, candidate-choice
orbits, and permutation orbits directly from mathematical definitions (zero
imports from generator, zero external libraries, zero floating-point math).
"""
import copy
import itertools
import json
import pathlib
import time
from fractions import Fraction


def _gen_group(m, gens):
    def comp(p, q):
        return tuple(p[q[i]] for i in range(m))
    seen = {tuple(range(m))}
    queue = [tuple(range(m))]
    while queue:
        cur = queue.pop()
        for g in gens:
            nxt = comp(g, cur)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return list(seen)


def build_group_by_name(name):
    if name == "Z_6":
        return 6, _gen_group(6, [tuple((i + 1) % 6 for i in range(6))])
    if name == "2xZ_3":
        return 6, [tuple(((i // 3) * 3 + (i % 3 + sh) % 3) for i in range(6)) for sh in range(3)]
    if name == "AGL(1,7)":
        return 7, [tuple((a * i + b) % 7 for i in range(7)) for a in range(1, 7) for b in range(7)]
    if name == "Z_6+1":
        return 7, [tuple((((i + sh) % 6) if i < 6 else 6) for i in range(7)) for sh in range(6)]
    if name == "Z_7":
        return 7, _gen_group(7, [tuple((i + 1) % 7 for i in range(7))])
    if name == "PSL(2,7)":
        inv7 = lambda x: pow(x, 5, 7)
        return 8, _gen_group(8, [
            tuple(((i + 1) % 7 if i < 7 else 7) for i in range(8)),
            tuple((7 if i == 0 else (0 if i == 7 else (-inv7(i)) % 7)) for i in range(8)),
            tuple(((2 * i) % 7 if i < 7 else 7) for i in range(8)),
        ])
    if name == "AGL(1,8)":
        def mul8(x, y):
            r = 0
            for _ in range(3):
                if y & 1:
                    r ^= x
                hi = x & 4
                x = (x << 1) & 7
                if hi:
                    x ^= 3
                y >>= 1
            return r
        return 8, [tuple(mul8(a, i) ^ b for i in range(8)) for a in range(1, 8) for b in range(8)]
    if name == "D_8":
        return 8, _gen_group(8, [tuple((i + 1) % 8 for i in range(8)), tuple((-i) % 8 for i in range(8))])
    if name == "Z_2^3":
        return 8, [tuple(i ^ a for i in range(8)) for a in range(8)]
    if name == "Z_8":
        return 8, _gen_group(8, [tuple((i + 1) % 8 for i in range(8))])
    if name == "Z_4xZ_2":
        return 8, _gen_group(8, [
            tuple(((i // 2 + 1) % 4) * 2 + i % 2 for i in range(8)),
            tuple((i // 2) * 2 + (i % 2 + 1) % 2 for i in range(8)),
        ])
    if name == "2xZ_4":
        return 8, [tuple(((i // 4) * 4 + (i % 4 + sh) % 4) for i in range(8)) for sh in range(4)]
    if name == "AGL(2,3)":
        pts3 = [(x, y) for x in range(3) for y in range(3)]
        p2i = {p: i for i, p in enumerate(pts3)}
        return 9, _gen_group(9, [
            tuple(p2i[((x + 1) % 3, y)] for x, y in pts3),
            tuple(p2i[(x, (y + 1) % 3)] for x, y in pts3),
            tuple(p2i[((x + y) % 3, y)] for x, y in pts3),
            tuple(p2i[((2 * y) % 3, x)] for x, y in pts3),
            tuple(p2i[((2 * x) % 3, y)] for x, y in pts3),
        ])
    if name == "AGL(1,9)":
        elems = [(a, b) for a in range(3) for b in range(3)]
        e2i = {e: i for i, e in enumerate(elems)}
        def mul(u, v):
            return ((u[0] * v[0] + 2 * u[1] * v[1]) % 3, (u[0] * v[1] + u[1] * v[0]) % 3)
        def add(u, v):
            return ((u[0] + v[0]) % 3, (u[1] + v[1]) % 3)
        return 9, [tuple(e2i[add(mul(a, e), b)] for e in elems) for a in elems if a != (0, 0) for b in elems]
    raise ValueError(f"Unknown group {name}")


def reconstruct_space(m, G, k):
    S_orbits = {}
    S_reps = []
    for S in itertools.combinations(range(m), k):
        canon = min(tuple(sorted(g[x] for x in S)) for g in G)
        if canon not in S_orbits:
            S_orbits[canon] = len(S_reps)
            S_reps.append(canon)

    cand_choices = []
    for S in S_reps:
        stab = [g for g in G if tuple(sorted(g[x] for x in S)) == S]
        seen_a = set()
        ch = []
        for a in range(m):
            if a in S:
                continue
            ca = min(g[a] for g in stab)
            if ca not in seen_a:
                seen_a.add(ca)
                ch.append(a)
        cand_choices.append(ch)

    g_orb_min = {x: min(g[x] for g in G) for x in range(m)}
    allowed_starts = {x for x in range(m) if g_orb_min[x] == x}
    stabs = {x: [g for g in G if g[x] == x] for x in allowed_starts}
    perm_orbits = []
    for x0 in sorted(allowed_starts):
        rem = [y for y in range(m) if y != x0]
        st = stabs[x0]
        for tail in itertools.permutations(rem):
            pi = (x0,) + tail
            if min(tuple(g[y] for y in pi) for g in st) == pi:
                perm_orbits.append(pi)

    pos_list = []
    for pi in perm_orbits:
        pos = [0] * m
        for idx, c in enumerate(pi):
            pos[c] = idx
        pos_list.append(pos)

    ginvs = []
    for g in G:
        gi = [0] * m
        for i, v in enumerate(g):
            gi[v] = i
        ginvs.append(gi)
    return S_reps, cand_choices, pos_list, ginvs


def verify_tree_exact(entry):
    name = entry["name"]
    m_exp, G = build_group_by_name(name)
    if m_exp != entry["m"] or len(G) != entry["group_size"]:
        raise ValueError(f"{name}: group mismatch")
    k = entry["k"]
    S_reps, choices, pos_list, ginvs = reconstruct_space(m_exp, G, k)
    R = len(pos_list)
    L = len(S_reps)
    if R != entry["perm_orbits"] or L != entry["triple_orbits"]:
        raise ValueError(f"{name}: orbit count mismatch R={R}, L={L}")

    # 1. Exact prefix-tree completeness check (covers 100% of product space)!
    total_leaves = 1
    for ch in choices:
        total_leaves *= len(ch)
    node_prefixes = {tuple(nd["prefix"]): nd for nd in entry["nodes"]}
    if len(node_prefixes) != len(entry["nodes"]):
        raise ValueError(f"{name}: duplicate prefixes")

    # Verify prefix partition covers full search tree without gaps or overlaps
    covered_weight = Fraction(0, 1)
    for pref in node_prefixes:
        if len(pref) < 1 or len(pref) > L:
            raise ValueError(f"{name}: invalid prefix depth {pref}")
        frac = Fraction(1, 1)
        for d, ci in enumerate(pref):
            if not (0 <= ci < len(choices[d])):
                raise ValueError(f"{name}: invalid choice idx {ci} at depth {d}")
            frac /= len(choices[d])
        covered_weight += frac
        # Also verify no proper ancestor is also in node_prefixes
        for d in range(1, len(pref)):
            if pref[:d] in node_prefixes:
                raise ValueError(f"{name}: overlapping prefix {pref[:d]} and {pref}")
    if covered_weight != Fraction(1, 1):
        raise ValueError(f"{name}: incomplete prefix tree! covered={covered_weight}")

    # 2. Precompute integer dominance counts per (s_idx, c_idx) and check EVERY leaf in exact Fraction!
    row_cache = {}
    for nd in entry["nodes"]:
        pref = nd["prefix"]
        y_entries = nd["y_ints"]
        denom = nd["denom"]
        if denom <= 0 or sum(wt for _, wt in y_entries) != denom:
            raise ValueError(f"{name}: invalid dual weight sum")
        col_sums = [0] * R
        for s_idx, wt in y_entries:
            if wt <= 0 or not (0 <= s_idx < len(pref)):
                raise ValueError(f"{name}: invalid y index {s_idx}")
            key = (s_idx, pref[s_idx])
            if key not in row_cache:
                S = S_reps[s_idx]
                a = choices[s_idx][pref[s_idx]]
                row = [0] * R
                for ginv in ginvs:
                    ai = ginv[a]
                    Si = tuple(ginv[s] for s in S)
                    for r_idx, pos in enumerate(pos_list):
                        pa = pos[ai]
                        if all(pa < pos[s] for s in Si):
                            row[r_idx] += 1
                row_cache[key] = row
            row = row_cache[key]
            for r_idx in range(R):
                col_sums[r_idx] += wt * row[r_idx]
        mx = max(col_sums)
        bnd = Fraction(mx, denom * len(G))
        if bnd >= Fraction(1, 2):
            raise ValueError(f"{name}: leaf {pref} fails < 1/2! bound={bnd}")
        if bnd != Fraction(nd["bound_num"], nd["bound_den"]):
            raise ValueError(f"{name}: stored bound mismatch")
    return True


def run_posctrl_and_tamper(certs):
    # POSCTRL 1: Table 4 (6x6) -> Condorcet dim = 3 (k=2 >= 1/2 dominated; k=3 undominated)
    t4 = [
        (0, 3, 1, 2, 5, 4), (1, 4, 2, 0, 3, 5), (2, 5, 0, 1, 4, 3),
        (3, 2, 5, 0, 1, 4), (4, 0, 3, 1, 2, 5), (5, 1, 4, 2, 0, 3),
    ]
    p4 = [{c: i for i, c in enumerate(v)} for v in t4]
    for S in itertools.combinations(range(6), 2):
        if not any(2 * sum(1 for p in p4 if all(p[a] < p[s] for s in S)) >= 6 for a in range(6) if a not in S):
            raise ValueError("POSCTRL Table 4 k=2 failed")
    k3_win = any(
        all(2 * sum(1 for p in p4 if all(p[a] < p[s] for s in S)) < 6 for a in range(6) if a not in S)
        for S in itertools.combinations(range(6), 3)
    )
    if not k3_win:
        raise ValueError("POSCTRL Table 4 k=3 failed")

    # POSCTRL 2: Table 3 (15x15 Z_3xZ_5) -> k=2 >= 8/15 >= 1/2, k=3 undominated
    c15 = [(p, q) for p in range(3) for q in range(5)]
    t3 = [tuple(sorted(range(15), key=lambda i: ((c15[i][0] - p) % 3, (c15[i][1] - q) % 5))) for p in range(3) for q in range(5)]
    p3 = [{c: i for i, c in enumerate(v)} for v in t3]
    for S in itertools.combinations(range(15), 2):
        if not any(sum(1 for p in p3 if all(p[a] < p[s] for s in S)) >= 8 for a in range(15) if a not in S):
            raise ValueError("POSCTRL Table 3 k=2 failed")
    if not any(all(2 * sum(1 for p in p3 if all(p[a] < p[s] for s in S)) < 15 for a in range(15) if a not in S) for S in itertools.combinations(range(15), 3)):
        raise ValueError("POSCTRL Table 3 k=3 failed")

    # NEGCTRL Tamper Suite (3 attacks against Z_6 / AGL(1,7)):
    sample = copy.deepcopy(certs[0])
    # Attack 1: drop a leaf (incomplete tree)
    t1 = copy.deepcopy(sample)
    t1["nodes"].pop()
    try:
        verify_tree_exact(t1)
        raise RuntimeError("Tamper 1 (dropped leaf) was NOT caught!")
    except ValueError:
        pass
    # Attack 2: replace dual with bad denom
    t2 = copy.deepcopy(sample)
    t2["nodes"][0]["denom"] += 1
    try:
        verify_tree_exact(t2)
        raise RuntimeError("Tamper 2 (bad denom) was NOT caught!")
    except ValueError:
        pass
    # Attack 3: replace AGL(1,7) single-orbit dual with dummy 1/2>=1/2 violation or bad orbit count
    t3_tamper = copy.deepcopy(certs[2])
    t3_tamper["perm_orbits"] += 1
    try:
        verify_tree_exact(t3_tamper)
        raise RuntimeError("Tamper 3 (bad orbit count) was NOT caught!")
    except ValueError:
        pass


def main():
    t0 = time.time()
    p = pathlib.Path(__file__).resolve().parent / "farkas_certs.json"
    if not p.exists():
        p = pathlib.Path(__file__).resolve().parent.parent / "certificates" / "farkas_certs.json"
    certs = json.loads(p.read_text())
    for c in certs:
        verify_tree_exact(c)
        print(f"VERIFIED EXACT: {c['name']:10s} m={c['m']} R={c['perm_orbits']:4d} leaves={c['pruned_leaves']:3d} upper={c['cert_upper_bound']} < 1/2")
    run_posctrl_and_tamper(certs)
    print(f"CONTROLS PASS: POSCTRL Table 4 (6x6), POSCTRL Table 3 (15x15), NEGCTRL 3/3 tampers rejected ({time.time()-t0:.2f}s)")


if __name__ == "__main__":
    main()
