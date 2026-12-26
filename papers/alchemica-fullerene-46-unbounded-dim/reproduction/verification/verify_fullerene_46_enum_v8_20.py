#!/usr/bin/env python3
"""Independent pure-stdlib zero-float zero-assert exhaustive enumerator & metric-dimension checker for all 3-connected (4,6)-fullerenes on V = 8..20."""
import itertools
import json
import os
import sys
import time
from collections import deque


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def enumerate_46_duals_with_faces(F):
    adj = [set() for _ in range(F)]
    adj[0].update((1, 2))
    adj[1].update((0, 2))
    adj[2].update((0, 1))
    tris = [(0, 1, 2)]
    results = []

    def check_done():
        d4 = 0
        for v in range(F):
            d = len(adj[v])
            if d == 4:
                d4 += 1
            elif d != 6:
                return False
        return d4 == 6

    def solve(cycles, next_v):
        if not cycles:
            if next_v == F and check_done():
                results.append(([tuple(sorted(s)) for s in adj], list(tris)))
            return
        in_cyc = set()
        for cyc in cycles:
            in_cyc.update(cyc)
        d4_closed = 0
        for v in range(next_v):
            dv = len(adj[v])
            if dv > 6:
                return
            if v not in in_cyc:
                if dv not in (4, 6):
                    return
                if dv == 4:
                    d4_closed += 1
        if d4_closed > 6:
            return
        idx_min = min(range(len(cycles)), key=lambda i: len(cycles[i]))
        B = cycles[idx_min]
        rest_cycles = cycles[:idx_min] + cycles[idx_min + 1:]
        k = len(B)
        b0, b1 = B[0], B[1]
        if next_v < F and len(adj[b0]) < 6 and len(adj[b1]) < 6:
            w = next_v
            adj[b0].add(w)
            adj[w].add(b0)
            adj[b1].add(w)
            adj[w].add(b1)
            tris.append((b0, w, b1))
            solve(rest_cycles + [[b0, w, b1] + B[2:]], next_v + 1)
            tris.pop()
            adj[b0].remove(w)
            adj[w].remove(b0)
            adj[b1].remove(w)
            adj[w].remove(b1)
        for j in range(2, k):
            w = B[j]
            need_e1 = j != k - 1
            need_e2 = j != 2
            if need_e1 and ((w in adj[b0]) or len(adj[b0]) >= 6 or len(adj[w]) >= 6):
                continue
            if need_e2 and ((w in adj[b1]) or len(adj[b1]) >= 6 or len(adj[w]) >= 6):
                continue
            if need_e1 and need_e2 and len(adj[w]) >= 5:
                continue
            if need_e1:
                adj[b0].add(w)
                adj[w].add(b0)
            if need_e2:
                adj[b1].add(w)
                adj[w].add(b1)
            tris.append((b0, w, b1))
            new_cycs = list(rest_cycles)
            if j >= 3:
                new_cycs.append(B[1:j + 1])
            if j <= k - 2:
                new_cycs.append(B[j:] + [b0])
            solve(new_cycs, next_v)
            tris.pop()
            if need_e1:
                adj[b0].remove(w)
                adj[w].remove(b0)
            if need_e2:
                adj[b1].remove(w)
                adj[w].remove(b1)

    solve([[0, 1, 2]], 3)
    return results


def dual_to_primal(tris):
    V = len(tris)
    padj = [[] for _ in range(V)]
    edge_map = {}
    for ti, (a, b, c) in enumerate(tris):
        for e in (tuple(sorted((a, b))), tuple(sorted((b, c))), tuple(sorted((a, c)))):
            edge_map.setdefault(e, []).append(ti)
    for e, lst in edge_map.items():
        if len(lst) != 2:
            fail("Non-manifold dual edge %s" % (str(e),))
        u, v = lst
        padj[u].append(v)
        padj[v].append(u)
    return [sorted(x) for x in padj]


def is_3connected(adj):
    n = len(adj)
    if n < 4:
        return False
    for u in range(n):
        for v in range(u + 1, n):
            start = 0 if u != 0 and v != 0 else (1 if u != 1 and v != 1 else 2)
            vis = {u, v, start}
            q = deque([start])
            while q:
                x = q.popleft()
                for y in adj[x]:
                    if y not in vis:
                        vis.add(y)
                        q.append(y)
            if len(vis) != n:
                return False
    return True


def verify_primal_properties(V, F, padj, tris):
    if len(padj) != V:
        fail("Wrong vertex count")
    ecount = 0
    for u in range(V):
        if len(padj[u]) != 3 or len(set(padj[u])) != 3 or u in padj[u]:
            fail("Not simple 3-regular at vertex %d" % u)
        ecount += len(padj[u])
    E = ecount // 2
    if V - E + F != 2:
        fail("Euler formula violated")
    if not is_3connected(padj):
        fail("Graph on V=%d not 3-connected" % V)
    # Verify dual face degrees [4]*6 + [6]*(F-6) match primal vertex incidence
    deg = [0] * F
    edges_d = set()
    for a, b, c in tris:
        for x, y in ((a, b), (b, c), (a, c)):
            e = (min(x, y), max(x, y))
            edges_d.add(e)
    for x, y in edges_d:
        deg[x] += 1
        deg[y] += 1
    if sorted(deg) != [4] * 6 + [6] * (F - 6):
        fail("Dual face degree sequence mismatch")


def canonical_graph(adj):
    n = len(adj)
    adj_set = [set(nb) for nb in adj]

    def refine(cols):
        for _ in range(4):
            sigs = [(cols[i], tuple(sorted(cols[j] for j in adj[i]))) for i in range(n)]
            mp = {s: idx for idx, s in enumerate(sorted(set(sigs)))}
            cols = [mp[s] for s in sigs]
        return cols

    def ir_canon(cols):
        cols = refine(cols)
        grps = {}
        for i, c in enumerate(cols):
            grps.setdefault(c, []).append(i)
        og = [grps[c] for c in sorted(grps)]
        for g in og:
            if len(g) > 1:
                best_e = None
                for pick in g:
                    nc = [2 * cols[i] + (0 if i == pick else 1) for i in range(n)]
                    res = ir_canon(nc)
                    if best_e is None or res < best_e:
                        best_e = res
                return best_e
        p = [og[k][0] for k in range(n)]
        return tuple((u, v) for u in range(n) for v in range(u + 1, n) if p[v] in adj_set[p[u]])

    return ir_canon([len(adj[i]) for i in range(n)])


def apsp(adj):
    n = len(adj)
    dist = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if d[v] == -1:
                    d[v] = d[u] + 1
                    q.append(v)
        dist.append(d)
    return dist


def resolves(dist, wset):
    n = len(dist)
    seen = set()
    for v in range(n):
        vec = tuple(dist[u][v] for u in wset)
        if vec in seen:
            return False
        seen.add(vec)
    return True


def main():
    t0 = time.monotonic()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(root, "witnesses", "enum_v8_20_witnesses.json")) as f:
        wit_doc = json.load(f)

    expected_counts = {8: 1, 10: 0, 12: 1, 14: 1, 16: 1, 18: 1, 20: 3}
    expected_dims = {8: [3], 10: [], 12: [3], 14: [3], 16: [3], 18: [3], 20: [4, 3, 3]}

    records_by_v = {r["V"]: r for r in wit_doc["records"]}
    total_raw = 0
    total_classes = 0
    v16_18_dims = []

    for V in [8, 10, 12, 14, 16, 18, 20]:
        F = V // 2 + 2
        raw = enumerate_46_duals_with_faces(F)
        total_raw += len(raw)
        uniq = {}
        for _, tris in raw:
            padj = dual_to_primal(tris)
            verify_primal_properties(V, F, padj, tris)
            can = canonical_graph(padj)
            if can not in uniq:
                uniq[can] = padj
        if len(uniq) != expected_counts[V]:
            fail("Class count mismatch at V=%d: got %d" % (V, len(uniq)))
        total_classes += len(uniq)
        rec = records_by_v[V]
        if rec["iso_classes"] != len(uniq):
            fail("Witness iso_classes mismatch at V=%d" % V)

        dims_found = []
        for idx, can in enumerate(sorted(uniq)):
            padj = uniq[can]
            dist = apsp(padj)
            # Exhaustively check NO pair resolves (dim >= 3)
            for pair in itertools.combinations(range(V), 2):
                if resolves(dist, pair):
                    fail("Unexpected dim<=2 at V=%d" % V)
            # Check exact dim
            found_r = -1
            for r in [3, 4]:
                ok = False
                for comb in itertools.combinations(range(V), r):
                    if resolves(dist, comb):
                        ok = True
                        break
                if ok:
                    found_r = r
                    break
            dims_found.append(found_r)
            # Verify witness file resolves
            w_edges = rec["classes"][idx]["primal_edges"]
            w_adj = [[] for _ in range(V)]
            for u, v in w_edges:
                w_adj[u].append(v)
                w_adj[v].append(u)
            if canonical_graph(w_adj) != can:
                fail("Witness graph mismatch at V=%d idx=%d" % (V, idx))
            if not resolves(apsp(w_adj), rec["classes"][idx]["resolving_set"]):
                fail("Witness resolving set invalid at V=%d idx=%d" % (V, idx))
            if len(rec["classes"][idx]["resolving_set"]) != found_r:
                fail("Witness dim size mismatch at V=%d idx=%d" % (V, idx))
            if V in (16, 18):
                v16_18_dims.append(found_r)

        if sorted(dims_found) != sorted(expected_dims[V]):
            fail("Metric dims mismatch at V=%d: %s" % (V, str(dims_found)))

    # NEGCTRL 1 & 2: check non-resolving pair on Cube (V=8) and non-resolving triple on T46(3) (V=20)
    neg = 0
    cube_adj = dual_to_primal(records_by_v[8]["classes"][0]["dual_triangles"])
    if resolves(apsp(cube_adj), (0, 1)):
        fail("NEGCTRL cube pair unexpectedly resolves")
    neg += 1
    t46_3_adj = dual_to_primal(records_by_v[20]["classes"][0]["dual_triangles"])
    if resolves(apsp(t46_3_adj), (0, 1, 4)):
        fail("NEGCTRL T46(3) triple unexpectedly resolves")
    neg += 1
    # NEGCTRL 3: non-3-connected graph rejected by is_3connected (K_3,3 minus edge split)
    fake_2conn = [[1, 2, 3], [0, 2, 3], [0, 1, 4], [0, 1, 5], [2, 5], [3, 4]]
    if is_3connected(fake_2conn):
        fail("NEGCTRL 2-connected accepted")
    neg += 1

    dt = time.monotonic() - t0
    print(
        "ALCHEMICA_46_ENUM_V8_20_VERIFIED "
        "classes=1_0_1_1_1_1_3 v16_18_dims=%s v20_dims=4_3_3 negctrl=%d/3 time=%.2fs"
        % ("_".join(str(x) for x in v16_18_dims), neg, dt)
    )


if __name__ == "__main__":
    main()
