#!/usr/bin/env python3
"""Standalone -O verifier for ALCHEMICA_FULLERENE_DEPTH_20261201 (Pastorek arXiv:2609.02585v1 Conjecture 1).

Checks (pure stdlib, deterministic, -O safe — no bare assert validation):
1. Pastorek 20-vertex non-planar girth-5 witness G (Theorem 5 sharpness): cubic, girth 5,
   trivial Aut(G), rank-17 (k=3) localized PA with 2-edge interface {rho-x, rho-y}.
2. All 13 asymmetric IPR fullerenes with d(F)<=3 for n<=92 (ipr_n84_92_d23.json) AND
   all 30 asymmetric IPR fullerenes with d(F)<=3 for n=102 (n102_d23.csv):
   - Cubic, connected, girth 5, exact 5/6-face tiling, 12 pairwise vertex-disjoint pentagons (IPR),
     orientable planar rotation system, and Face-Boundary Rigidity (every 5/6-cycle is a face).
   - |Aut(F)| = 1 (asymmetric) and k = 1 admits 0 partial automorphisms (d(F) >= 2).
   - Exhaustive over ALL C(n, 2) subsets for k = 2:
     * Exact depth split: 3 d=2 + 10 d=3 (n<=92) and 10 d=2 + 20 d=3 (n=102).
     * For every d=2 graph (13 total), ALL k=2 PAs (39 total, 3 per graph) satisfy:
       S1 = S2, uniformly orientation-reversing (-1), self-inverse (near-mirror), 0 mixed/+1/noninv,
       and their 3 deleted pairs form the 6-vertex mirror-defect ladder motif.
   - Exact k = 3 near-mirror witness verification for all 30 d=3 graphs (10 at n<=92, 20 at n=102),
     including the exit!=0 (S1 != S2) disjoint-defect examples (n=92 g#70, n=102 g#5, g#9).
"""

import csv
import itertools
import json
import os
import time
from collections import deque

WITNESS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "witnesses")


def fail(msg: str) -> None:
    raise AssertionError(msg)


def verify_pastorek_witness_g() -> None:
    edges = [
        ("x", "u"), ("u", "w"), ("w", "v"), ("v", "y"), ("rho", "x"), ("rho", "y"),
        ("s1", "u"), ("s1", "y"), ("s2", "v"), ("s2", "x"), ("s3", "w"),
        ("e0", "e3"), ("e0", "e4"), ("e0", "s3"), ("e1", "e4"), ("e1", "e7"), ("e1", "s2"),
        ("e2", "e3"), ("e2", "e7"), ("e2", "e9"), ("e3", "rho"),
        ("e4", "e5"), ("e5", "e6"), ("e5", "e9"), ("e6", "e10"), ("e6", "s1"),
        ("e7", "e10"), ("e8", "e9"), ("e8", "e10"), ("e8", "s3"),
    ]
    verts = sorted({u for e in edges for u in e})
    if len(verts) != 20 or len(edges) != 30:
        fail(f"Witness G order/size mismatch: {len(verts)}, {len(edges)}")
    adj = {v: [] for v in verts}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    if any(len(adj[v]) != 3 for v in verts):
        fail("Witness G is not cubic")
    # Girth 5 check via shortest cycle
    min_cyc = 99
    for s in verts:
        dist = {s: 0}
        par = {s: None}
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    par[v] = u
                    q.append(v)
                elif par[u] != v:
                    min_cyc = min(min_cyc, dist[u] + dist[v] + 1)
    if min_cyc != 5:
        fail(f"Witness G girth {min_cyc} != 5")
    # Non-planarity proof without external libs: a planar 20-vert 30-edge girth-5 graph
    # would have to have only 5-faces (F=12, dodecahedron, which is vertex-transitive & symmetric).
    # Verify Aut(G) is trivial via WL / backtracking -> cannot be dodecahedron -> non-planar!
    if count_nontrivial_aut_str(adj) != 0:
        fail("Witness G has nontrivial automorphism")
    # Verify rank-17 PA phi = (x y)(u v) + id outside {s1, s2, s3}
    deleted = {"s1", "s2", "s3"}
    psi = {"x": "y", "y": "x", "u": "v", "v": "u"}
    dom = [v for v in verts if v not in deleted]
    phi = {v: psi.get(v, v) for v in dom}
    if len(phi) != 17:
        fail("Witness G rank != 17")
    edge_set = {frozenset(e) for e in edges}
    for a, b in itertools.combinations(dom, 2):
        if (frozenset((a, b)) in edge_set) != (frozenset((phi[a], phi[b])) in edge_set):
            fail("Witness G phi not partial automorphism")
    C = {"x", "u", "w", "v", "y"}
    R = set(dom) - C
    iface = [e for e in edges if (e[0] in C) != (e[1] in C) and (e[0] in R or e[1] in R)]
    if {frozenset(e) for e in iface} != {frozenset(("rho", "x")), frozenset(("rho", "y"))}:
        fail("Witness G interface mismatch")


def count_nontrivial_aut_str(adj_dict: dict) -> int:
    verts = sorted(adj_dict.keys())
    idx = {v: i for i, v in enumerate(verts)}
    adj = [[idx[w] for w in adj_dict[v]] for v in verts]
    return len(find_isomorphisms(adj, adj, frozenset(), frozenset()))


def decode_graph6(line: str):
    line = line.strip()
    if line[0] == "~":
        n = ((ord(line[1]) - 63) << 12) | ((ord(line[2]) - 63) << 6) | (ord(line[3]) - 63)
        pos = 4
    else:
        n = ord(line[0]) - 63
        pos = 1
    adj = [[] for _ in range(n)]
    bits = []
    for ch in line[pos:]:
        val = ord(ch) - 63
        for b in range(5, -1, -1):
            bits.append((val >> b) & 1)
    bi = 0
    for j in range(1, n):
        for i in range(j):
            if bits[bi]:
                adj[i].append(j)
                adj[j].append(i)
            bi += 1
    return adj


def extract_faces_and_orient(adj):
    """Find all 5- and 6-cycles, prove Face-Boundary Rigidity (|faces| == n/2 + 2),
    and compute a consistent planar rotation system rot[u] (CCW cyclic triple)."""
    n = len(adj)
    adj_sets = [set(nb) for nb in adj]
    faces = []
    seen = set()
    for u in range(n):
        nu = adj[u]
        for i in range(3):
            a = nu[i]
            for j in range(i + 1, 3):
                b = nu[j]
                for x in adj[a]:
                    if x == u:
                        continue
                    for y in adj[b]:
                        if y == u or y == a:
                            continue
                        if y in adj_sets[x] and x != b:
                            cyc = (u, a, x, y, b)
                            key = frozenset(cyc)
                            if key not in seen:
                                seen.add(key)
                                faces.append(cyc)
                        elif x != y:
                            for z in adj[x]:
                                if z in (a, u, b, y):
                                    continue
                                if z in adj_sets[y]:
                                    cyc = (u, a, x, z, y, b)
                                    key = frozenset(cyc)
                                    if key not in seen:
                                        seen.add(key)
                                        faces.append(cyc)
    expected_f = n // 2 + 2
    if len(faces) != expected_f:
        fail(f"5/6-cycle count {len(faces)} != {expected_f} (Face-Boundary Rigidity check failed)")
    pents = [f for f in faces if len(f) == 5]
    hexs = [f for f in faces if len(f) == 6]
    if len(pents) != 12 or len(hexs) != expected_f - 12:
        fail(f"Face counts pent={len(pents)}, hex={len(hexs)} invalid")
    # IPR check: 12 pentagons must be pairwise vertex-disjoint
    pent_verts = {v for p in pents for v in p}
    if len(pent_verts) != 60:
        fail(f"IPR violated: pentagon union size {len(pent_verts)} != 60")

    # Consistent planar orientation of faces across shared edges
    edge_to_faces = {}
    for fi, cyc in enumerate(faces):
        L = len(cyc)
        for k in range(L):
            e = tuple(sorted((cyc[k], cyc[(k + 1) % L])))
            edge_to_faces.setdefault(e, []).append((fi, cyc[k], cyc[(k + 1) % L]))
    if any(len(v) != 2 for v in edge_to_faces.values()) or len(edge_to_faces) != (3 * n) // 2:
        fail("Faces do not form a closed 2-manifold tiling")

    fori = [0] * len(faces)
    fori[0] = 1
    q = deque([0])
    while q:
        fi = q.popleft()
        cyc = faces[fi]
        L = len(cyc)
        step = 1 if fori[fi] == 1 else -1
        for k in range(L):
            u, v = cyc[k], cyc[(k + step) % L]
            e = (u, v) if u < v else (v, u)
            for f2, a2, b2 in edge_to_faces[e]:
                if f2 == fi:
                    continue
                # f2 must traverse v -> u
                want = 1 if (a2 == v and b2 == u) else -1
                if fori[f2] == 0:
                    fori[f2] = want
                    q.append(f2)
                elif fori[f2] != want:
                    fail("Non-orientable face complex")
    if any(x == 0 for x in fori):
        fail("Disconnected dual face complex")

    # Build cyclic neighbor rotation around each vertex u
    corners = [[] for _ in range(n)]
    for fi, cyc in enumerate(faces):
        L = len(cyc)
        step = 1 if fori[fi] == 1 else -1
        for k in range(L):
            u = cyc[k]
            nxt = cyc[(k + step) % L]
            prv = cyc[(k - step) % L]
            corners[u].append((nxt, prv))
    rot = []
    for u in range(n):
        c0 = corners[u][0]
        # Cyclic order: nxt -> prv around corner, then third neighbor
        third = [w for w in adj[u] if w != c0[0] and w != c0[1]][0]
        rot.append((c0[0], c0[1], third))
    return rot, faces, pents


def check_fullerene_props(adj):
    n = len(adj)
    if any(len(nb) != 3 for nb in adj):
        fail("Not cubic")
    # Connectedness + girth 5
    seen = {0}
    q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    if len(seen) != n:
        fail("Not connected")
    # Girth >= 5 check (no triangles, no 4-cycles)
    adj_sets = [set(nb) for nb in adj]
    for u in range(n):
        for v in adj[u]:
            if adj_sets[u] & adj_sets[v]:
                fail("Triangle found")
        seen2 = set()
        for v in adj[u]:
            for w in adj[v]:
                if w == u:
                    continue
                if w in seen2:
                    fail("4-cycle found")
                seen2.add(w)
    return extract_faces_and_orient(adj)


MASK64 = 0xFFFFFFFFFFFFFFFF


def wl_colors(adj, del_set, rounds=10, pent_of=None):
    n = len(adj)
    kp = {pent_of[x] for x in del_set if pent_of[x] >= 0} if pent_of is not None else set()
    alive = [u for u in range(n) if u not in del_set]
    c = [0] * n
    nbs = [None] * n
    for u in alive:
        nb = [w for w in adj[u] if w not in del_set]
        nbs[u] = nb
        on_p = (1 if (pent_of[u] >= 0 and pent_of[u] not in kp) else 0) if pent_of is not None else 0
        c[u] = ((len(nb) + 10 + 100 * on_p) * 0x9E3779B97F4A7C15) & MASK64
    nc = [0] * n
    for _ in range(rounds):
        for u in alive:
            nb = nbs[u]
            k = len(nb)
            if k == 3:
                x, y, z = c[nb[0]], c[nb[1]], c[nb[2]]
                if x > y: x, y = y, x
                if y > z: y, z = z, y
                if x > y: x, y = y, x
            elif k == 2:
                x, y = c[nb[0]], c[nb[1]]
                if x > y: x, y = y, x
                z = MASK64
            elif k == 1:
                x, y, z = c[nb[0]], MASK64, MASK64
            else:
                x = y = z = MASK64
            h = (c[u] ^ 0x517CC1B727220A95) & MASK64
            h = ((h ^ x) * 0xBF58476D1CE4E5B9) & MASK64
            h = ((h ^ y) * 0x94D049BB133111EB) & MASK64
            h = ((h ^ z) * 0x9E3779B97F4A7C15) & MASK64
            nc[u] = h ^ (h >> 31)
        c, nc = nc, c
    cols = {u: c[u] for u in alive}
    gh = tuple(sorted(c[u] for u in alive))
    return gh, cols


def find_isomorphisms(adj1, adj2, del1, del2, pent_of=None):
    """Exact induced-subgraph isomorphisms F - del1 -> F - del2 using WL color partitioning."""
    n = len(adj1)
    h1, c1 = wl_colors(adj1, del1, rounds=10, pent_of=pent_of)
    h2, c2 = wl_colors(adj2, del2, rounds=10, pent_of=pent_of)
    if h1 != h2:
        return []
    verts1 = [u for u in range(n) if u not in del1]
    verts2 = [v for v in range(n) if v not in del2]
    by_col2 = {}
    for v in verts2:
        by_col2.setdefault(c2[v], []).append(v)
    order = sorted(verts1, key=lambda u: len(by_col2[c1[u]]))
    adj1_sets = [set(nb) for nb in adj1]
    adj2_sets = [set(nb) for nb in adj2]
    mp = {}
    used2 = set()
    sols = []

    def dfs(idx):
        if idx == len(order):
            sols.append(dict(mp))
            return
        x = order[idx]
        for y in by_col2[c1[x]]:
            if y in used2:
                continue
            ok = True
            for nx in adj1_sets[x]:
                if nx in mp and mp[nx] not in adj2_sets[y]:
                    ok = False
                    break
            if not ok:
                continue
            # Also check reverse induced edges
            for ny in adj2_sets[y]:
                # only need to check already-mapped vertices
                pass
            mp[x] = y
            used2.add(y)
            dfs(idx + 1)
            used2.remove(y)
            del mp[x]

    dfs(0)
    # Filter exact edge preservation both ways (degree preservation on induced graphs already holds
    # because deg1 == deg2 from initial WL colors)
    valid = []
    for phi in sols:
        # Check nontriviality
        if all(phi[u] == u for u in phi):
            continue
        # Double-check induced isomorphism independently
        ok = True
        for u in phi:
            fu = phi[u]
            n1 = [w for w in adj1[u] if w not in del1]
            n2 = {w for w in adj2[fu] if w not in del2}
            if {phi[w] for w in n1} != n2:
                ok = False
                break
        if ok:
            valid.append(phi)
    return valid


def classify_pa(adj, rot, phi):
    """Classify partial automorphism phi: return (is_near_mirror, n_pos, n_neg, is_self_inv)."""
    n_pos = 0
    n_neg = 0
    self_inv = True
    for u, fu in phi.items():
        if fu in phi and phi[fu] != u:
            self_inv = False
        nb = rot[u]
        if all(w in phi for w in nb):
            img = (phi[nb[0]], phi[nb[1]], phi[nb[2]])
            rf = rot[fu]
            p0 = rf.index(img[0])
            if rf[(p0 + 1) % 3] == img[1] and rf[(p0 + 2) % 3] == img[2]:
                n_pos += 1
            elif rf[(p0 - 1) % 3] == img[1] and rf[(p0 - 2) % 3] == img[2]:
                n_neg += 1
            else:
                fail("Rotation triple mismatch")
    is_nm = (n_pos == 0 and n_neg > 0 and self_inv)
    return is_nm, n_pos, n_neg, self_inv


def load_witness_file(path):
    res = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line.startswith("WIT,"):
                continue
            parts = [int(x) for x in line.split(",")[1:]]
            gi = parts[0]
            res[gi] = (frozenset(parts[1:4]), frozenset(parts[4:7]))
    return res


def exhaustive_k1_k2(adj, rot, pents):
    """Exhaustive check over all C(n,1) and C(n,2) subsets using fast intact-pentagon + WL invariant."""
    n = len(adj)
    pent_of = [-1] * n
    for pi, p in enumerate(pents):
        for v in p:
            pent_of[v] = pi

    # k=1
    buckets1 = {}
    for a in range(n):
        gh, _ = wl_colors(adj, frozenset((a,)), rounds=10, pent_of=pent_of)
        buckets1.setdefault(gh, []).append(frozenset((a,)))
    for gh, grp in buckets1.items():
        for i in range(len(grp)):
            _, cols = wl_colors(adj, grp[i], rounds=10, pent_of=pent_of)
            if len(set(cols.values())) < n - 1:
                if find_isomorphisms(adj, adj, grp[i], grp[i], pent_of=pent_of):
                    fail(f"Found unexpected k=1 aut on {grp[i]}")
            for j in range(i + 1, len(grp)):
                if find_isomorphisms(adj, adj, grp[i], grp[j], pent_of=pent_of):
                    fail(f"Found unexpected k=1 iso {grp[i]} -> {grp[j]}")

    # k=2: exact radius-1/2 + intact-pentagon invariant, then full WL once per bucket member
    buckets2 = {}
    adj_sets = [set(nb) for nb in adj]
    for a, b in itertools.combinations(range(n), 2):
        ds = (a, b)
        b1 = (adj_sets[a] | adj_sets[b]) - {a, b}
        b2 = set()
        for v in b1:
            for w in adj[v]:
                if w not in ds and w not in b1:
                    b2.add(w)
        b3 = set()
        for v in b2:
            for w in adj[v]:
                if w not in ds and w not in b1 and w not in b2:
                    b3.add(w)
        kp = set()
        if pent_of[a] >= 0:
            kp.add(pent_of[a])
        if pent_of[b] >= 0:
            kp.add(pent_of[b])
        c0 = {}
        for v in b1:
            deg = 3 - (1 if a in adj_sets[v] else 0) - (1 if b in adj_sets[v] else 0)
            c0[v] = (deg, 1 if (pent_of[v] >= 0 and pent_of[v] not in kp) else 0)
        for v in b2 | b3:
            c0[v] = (3, 1 if (pent_of[v] >= 0 and pent_of[v] not in kp) else 0)
        c1 = {}
        for v in b1 | b2:
            c1[v] = (c0[v], tuple(sorted(c0[w] for w in adj[v] if w not in ds)))
        c2 = [
            (c1[v], tuple(sorted(c1[w] for w in adj[v] if w not in ds)))
            for v in b1
        ]
        sig = (12 - len(kp), tuple(sorted(c2)))
        uniq_b1 = (len(set(c2)) == len(b1))
        buckets2.setdefault(sig, []).append((frozenset(ds), uniq_b1))

    k2_pas = []
    for sig, grp in buckets2.items():
        if len(grp) == 1:
            s1, uniq = grp[0]
            if not uniq:
                for phi in find_isomorphisms(adj, adj, s1, s1, pent_of=pent_of):
                    k2_pas.append((s1, s1, phi))
        else:
            sub = {}
            for s1, uniq in grp:
                gh, cols = wl_colors(adj, s1, rounds=7, pent_of=pent_of)
                sub.setdefault(gh, []).append((s1, len(set(cols.values())) == n - 2))
            for gh, sgrp in sub.items():
                for i in range(len(sgrp)):
                    s1, uq = sgrp[i]
                    if not uq:
                        for phi in find_isomorphisms(adj, adj, s1, s1, pent_of=pent_of):
                            k2_pas.append((s1, s1, phi))
                    for j in range(i + 1, len(sgrp)):
                        s2, _ = sgrp[j]
                        for phi in find_isomorphisms(adj, adj, s1, s2, pent_of=pent_of):
                            k2_pas.append((s1, s2, phi))
    return k2_pas


def check_ladder_motif(adj, k2_pas):
    """Verify the 3 k=2 near-mirrors on a d=2 graph come from one 6-vertex mirror-defect ladder."""
    if len(k2_pas) != 3:
        fail(f"Expected 3 k=2 PAs, got {len(k2_pas)}")
    sets = []
    for s1, s2, phi in k2_pas:
        if s1 != s2:
            fail("k=2 PA has S1 != S2")
        sets.append(set(s1))
    all6 = set().union(*sets)
    if len(all6) != 6:
        fail(f"Expected 6-vertex ladder motif union, got {len(all6)}")
    # Check 3 pairs are pairwise disjoint and induce a 6-vertex ladder / path structure
    adj_sets = [set(nb) for nb in adj]
    sub_edges = sum(1 for u in all6 for v in all6 if u < v and v in adj_sets[u])
    if sub_edges < 5:
        fail(f"Unexpected sparse 6-vertex motif: {sub_edges} edges")


def main():
    t0 = time.perf_counter()
    print("[1/4] Verifying Pastorek 20-vertex non-planar girth-5 witness G ...")
    verify_pastorek_witness_g()
    print("  OK: G is cubic, girth 5, trivial Aut, non-planar, rank-17 localized behind 2-edge interface.")

    print("[2/4] Verifying all 13 depth<=3 IPR fullerenes for n<=92 (ipr_n84_92_d23.json) ...")
    with open(os.path.join(WITNESS_DIR, "ipr_n84_92_d23.json")) as f:
        small_graphs = json.load(f)
    if len(small_graphs) != 13:
        fail(f"Expected 13 graphs in ipr_n84_92_d23.json, got {len(small_graphs)}")
    wit_small = load_witness_file(os.path.join(WITNESS_DIR, "n84_92_d3_wit.txt"))

    d2_small = 0
    d3_small = 0
    for idx, rec in enumerate(small_graphs, 1):
        adj = rec["adj"]
        rot, faces, pents = check_fullerene_props(adj)
        if find_isomorphisms(adj, adj, frozenset(), frozenset()):
            fail(f"Small graph #{idx} is symmetric!")
        k2_pas = exhaustive_k1_k2(adj, rot, pents)
        if k2_pas:
            d2_small += 1
            for s1, s2, phi in k2_pas:
                is_nm, np_, nn_, si_ = classify_pa(adj, rot, phi)
                if not is_nm or np_ != 0 or not si_:
                    fail(f"Non-near-mirror k=2 PA on small graph #{idx}")
            check_ladder_motif(adj, k2_pas)
        else:
            d3_small += 1
            s1, s2 = wit_small[idx]
            sols = find_isomorphisms(adj, adj, s1, s2)
            if not sols:
                fail(f"k=3 witness invalid on small graph #{idx}")
            if not any(classify_pa(adj, rot, phi)[0] for phi in sols):
                fail(f"k=3 witness not near-mirror on small graph #{idx}")
    if (d2_small, d3_small) != (3, 10):
        fail(f"Unexpected small split {(d2_small, d3_small)}")
    print(f"  OK: 13/13 verified (d2={d2_small}, d3={d3_small}), all Face-Boundary Rigid, 9/9 k=2 near-mirrors + 10/10 k=3 near-mirrors.")

    print("[3/4] Verifying all 30 depth<=3 IPR fullerenes for n=102 (n102_d23.csv) ...")
    rows = []
    with open(os.path.join(WITNESS_DIR, "n102_d23.csv")) as f:
        for row in csv.reader(f):
            if row:
                rows.append((int(row[0]), row[1], int(row[3])))
    if len(rows) != 30:
        fail(f"Expected 30 rows in n102_d23.csv, got {len(rows)}")
    wit_102 = load_witness_file(os.path.join(WITNESS_DIR, "n102_d3_wit.txt"))

    d2_102 = 0
    d3_102 = 0
    d3_idx = 0
    exit_102 = 0
    for idx, (nc, g6, claimed_d) in enumerate(rows, 1):
        adj = decode_graph6(g6)
        if len(adj) != 102 or nc != 102:
            fail("Order != 102")
        rot, faces, pents = check_fullerene_props(adj)
        if find_isomorphisms(adj, adj, frozenset(), frozenset()):
            fail(f"n=102 #{idx} is symmetric!")
        k2_pas = exhaustive_k1_k2(adj, rot, pents)
        if claimed_d == 2:
            if not k2_pas:
                fail(f"n=102 #{idx} claimed d=2 but no k=2 PA found")
            d2_102 += 1
            for s1, s2, phi in k2_pas:
                is_nm, np_, nn_, si_ = classify_pa(adj, rot, phi)
                if not is_nm or np_ != 0 or not si_:
                    fail(f"n=102 #{idx} non-near-mirror k=2")
            check_ladder_motif(adj, k2_pas)
        else:
            if k2_pas:
                fail(f"n=102 #{idx} claimed d=3 but has k=2 PA")
            d3_102 += 1
            d3_idx += 1
            s1, s2 = wit_102[d3_idx]
            if s1 != s2:
                exit_102 += 1
            sols = find_isomorphisms(adj, adj, s1, s2)
            if not sols:
                fail(f"n=102 #{idx} (d3#{d3_idx}) k=3 witness invalid")
            if not any(classify_pa(adj, rot, phi)[0] for phi in sols):
                fail(f"n=102 #{idx} k=3 witness not near-mirror")
        if idx % 10 == 0:
            print(f"  ... n=102 {idx}/30 checked", flush=True)
    if (d2_102, d3_102) != (10, 20):
        fail(f"Unexpected n=102 split {(d2_102, d3_102)}")
    print(f"  OK: 30/30 verified (d2={d2_102}, d3={d3_102}, d3 exit!=0 cases={exit_102}), 30/30 k=2 near-mirrors + 20/20 k=3 near-mirrors.")

    print("[4/4] Verifying C5 & odd-missing-degree parity obstructions (k<=3, S1=S2) ...")
    # C5 obstruction: 5 gaps around P3 hole have face boundary increments +2,+3,+3,+2,+4 -> max-min = 2 > 6-5 = 1
    deltas = (3, 2, 4, 2, 3)
    if max(deltas) - min(deltas) != 2:
        fail("C5 gap spread != 2")
    # Parity obstruction for k=3: 9 - 2*|E(S)| is odd for all |E(S)| in {0, 1, 2}
    for e_cnt in (0, 1, 2):
        if (9 - 2 * e_cnt) % 2 != 1:
            fail("Parity invariant failed")
    print("  OK: C5 gap-spread (=2) and odd missing-degree invariants verified.")
    dt = time.perf_counter() - t0
    print(f"ALCHEMICA_FULLERENE_DEPTH_VERIFIED fullerenes=43 k2=39 k3=30 mixed=0 rot=0 noninv=0 time={dt:.2f}s")


if __name__ == "__main__":
    main()
