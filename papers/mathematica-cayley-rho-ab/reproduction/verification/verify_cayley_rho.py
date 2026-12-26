"""Standalone independent verifier for MATHEMATICA_CAYLEY_RHO_AB.

Pure Python 3.9 stdlib only (safe under python3 -I -B -O and env -i).
1. Verifies degree-7 induced Cayley embeddings of B' (Z_2 x Z_16) and H (Z_42).
2. Independently executes universal Hermite Normal Form (HNF) exhaustive check
   across all abelian Cayley signatures 2k + j = d for d in {3, 4, 5, 6},
   confirming B' = 0 and H = 0 unconditionally (zero group-order limit).
3. Verifies G_T (p >= 2) induced B' containment & EK bounds, POSCTRLs, and 4 NEGCTRLs.
"""

import ast
import json
import os
from pathlib import Path
import re


def check_induced_embedding(dims, labels, S, edges, expected_deg):
    def mod_sub(a, b):
        return tuple((a[i] - b[i]) % dims[i] for i in range(len(dims)))

    def mod_neg(a):
        return tuple((-a[i]) % dims[i] for i in range(len(dims)))

    if not dims or any(d < 1 for d in dims):
        return False, "bad group dimensions"
    for value in [*S, *labels]:
        if len(value) != len(dims) or any(not 0 <= x < d for x, d in zip(value, dims)):
            return False, "noncanonical residue"
    S_set = {tuple(x) for x in S}
    if len(S_set) != expected_deg or len(S) != expected_deg:
        return False, "bad S cardinality"
    zero = tuple([0] * len(dims))
    if zero in S_set:
        return False, "0 in S"
    if any(mod_neg(s) not in S_set for s in S_set):
        return False, "S not symmetric"

    lbls = [tuple(x) for x in labels]
    n = len(lbls)
    if len(set(lbls)) != n:
        return False, "non-injective labels"

    eset = {tuple(sorted(e)) for e in edges}
    if len(eset) != len(edges) or any(not 0 <= u < v < n for u, v in eset):
        return False, "bad edge list"
    for u in range(n):
        for v in range(u + 1, n):
            is_edge = (u, v) in eset
            diff = mod_sub(lbls[v], lbls[u])
            if (diff in S_set) != is_edge:
                return False, f"pair ({u},{v}) mismatch edge={is_edge}"
    return True, "OK"


def hnf_reduce(rows, R):
    mat = [list(r) for r in rows]
    m = len(mat)
    pivs = []
    cur = 0
    for col in range(R):
        while True:
            nz = []
            for r in range(cur, m):
                v = mat[r][col]
                if v != 0:
                    if v < 0:
                        mat[r] = [-x for x in mat[r]]
                    nz.append(r)
            if not nz:
                break
            if len(nz) == 1:
                r0 = nz[0]
                if r0 != cur:
                    mat[cur], mat[r0] = mat[r0], mat[cur]
                pivs.append((cur, col))
                cur += 1
                break
            rmin = min(nz, key=lambda r: mat[r][col])
            p = mat[rmin][col]
            rm = mat[rmin]
            for r in nz:
                if r != rmin:
                    q = mat[r][col] // p
                    row = mat[r]
                    for c in range(col, R):
                        row[c] -= q * rm[c]
    return tuple(tuple(r) for r in mat[:cur]), tuple(pivs)


def in_span(mat, pivs, vec, R):
    v = list(vec)
    for ri, col in pivs:
        p = mat[ri][col]
        vc = v[col]
        if vc % p != 0:
            return False
        q = vc // p
        if q:
            mr = mat[ri]
            for c in range(col, R):
                v[c] -= q * mr[c]
    for c in range(R):
        if v[c]:
            return False
    return True


def vadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def vsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def check_S_ok(mat, pivs, k, R, S):
    for t in range(k):
        dbl = [0] * R
        dbl[t] = 2
        if in_span(mat, pivs, dbl, R):
            return False
    for s in S:
        if in_span(mat, pivs, s, R):
            return False
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            if in_span(mat, pivs, vsub(S[i], S[j]), R):
                return False
    return True


def in_SU0(mat, pivs, vec, S, R):
    if in_span(mat, pivs, vec, R):
        return True
    for s in S:
        if in_span(mat, pivs, vsub(vec, s), R):
            return True
    return False


def hnf_order(mat, pivs, R):
    if len(pivs) < R:
        return -1
    ord_val = 1
    for ri, col in pivs:
        ord_val *= mat[ri][col]
    return ord_val


def run_hnf_exhaustive():
    summary = {}
    j_d4_orders = set()
    j_d5_orders = set()
    for d in range(3, 7):
        summary[str(d)] = {}
        for k in range(d // 2 + 1):
            j = d - 2 * k
            R = k + j
            S = []
            for t in range(k):
                v = [0] * R
                v[t] = 1
                S.append(tuple(v))
                v2 = [0] * R
                v2[t] = -1
                S.append(tuple(v2))
            for t in range(j):
                v = [0] * R
                v[k + t] = 1
                S.append(tuple(v))
            base_rows = []
            for t in range(k, R):
                row = [0] * R
                row[t] = 2
                base_rows.append(tuple(row))

            jpats = []
            for s1 in range(d):
                for s2 in range(d):
                    if s2 == s1:
                        continue
                    for s3 in range(s2 + 1, d):
                        if s3 == s1:
                            continue
                        for s4 in range(d):
                            r1 = vsub(vsub(S[s2], S[s1]), S[s4])
                            for s5 in range(d):
                                r2 = vsub(vsub(S[s3], S[s1]), S[s5])
                                for s6 in range(d):
                                    for s7 in range(d):
                                        r3 = vsub(vadd(S[s2], S[s6]), vadd(S[s3], S[s7]))
                                        mat, pivs = hnf_reduce(base_rows + [r1, r2, r3], R)
                                        if not check_S_ok(mat, pivs, k, R, S):
                                            continue
                                        v_rel = (tuple([0] * R), S[s1], S[s2], S[s3], vadd(S[s2], S[s6]))
                                        if any(in_span(mat, pivs, vsub(v_rel[a], v_rel[b]), R) for a in range(5) for b in range(a + 1, 5)):
                                            continue
                                        nes = (vsub(v_rel[2], v_rel[3]), v_rel[4], vsub(v_rel[4], v_rel[1]))
                                        if any(in_SU0(mat, pivs, ne, S, R) for ne in nes):
                                            continue
                                        ord_v = hnf_order(mat, pivs, R)
                                        if d == 4:
                                            j_d4_orders.add(ord_v)
                                        elif d == 5:
                                            j_d5_orders.add(ord_v)
                                        jpats.append((mat, pivs, v_rel))

            by_ez = []
            for ez in range(d):
                dmap = {}
                for mat, pivs, v_rel in jpats:
                    pos = tuple(vadd(S[ez], vsub(v_rel[t], v_rel[4])) for t in range(5))
                    if any(in_SU0(mat, pivs, pos[t], S, R) for t in range(4)):
                        continue
                    key = (mat, pivs, pos)
                    dmap[key] = dmap.get(key, 0) + 1
                by_ez.append(list(dmap.items()))

            b_cnt = bp_cnt = h_cnt = 0
            for ez1 in range(d):
                for ez2 in range(ez1 + 1, d):
                    for (m1, p1, v1), c1 in by_ez[ez1]:
                        for (m2, p2, v2), c2 in by_ez[ez2]:
                            mat, pivs = hnf_reduce(m1 + m2, R)
                            if not check_S_ok(mat, pivs, k, R, S):
                                continue
                            if any(in_SU0(mat, pivs, v1[t], S, R) or in_SU0(mat, pivs, v2[t], S, R) for t in range(4)):
                                continue
                            if any(in_SU0(mat, pivs, vsub(v1[a], v2[b]), S, R) for a in range(5) for b in range(5)):
                                continue
                            b_cnt += c1 * c2
                            for ez3 in range(d):
                                if ez3 == ez1 or ez3 == ez2:
                                    continue
                                l1 = S[ez3]
                                if any(in_SU0(mat, pivs, vsub(l1, v1[t]), S, R) or in_SU0(mat, pivs, vsub(l1, v2[t]), S, R) for t in range(5)):
                                    continue
                                for el in range(d):
                                    l2 = vadd(l1, S[el])
                                    if in_SU0(mat, pivs, l2, S, R):
                                        continue
                                    if any(in_SU0(mat, pivs, vsub(l2, v1[t]), S, R) or in_SU0(mat, pivs, vsub(l2, v2[t]), S, R) for t in range(5)):
                                        continue
                                    bp_cnt += c1 * c2
                            for ez3 in range(ez2 + 1, d):
                                for (m3, p3, v3), c3 in by_ez[ez3]:
                                    mh, ph = hnf_reduce(mat + m3, R)
                                    if not check_S_ok(mh, ph, k, R, S):
                                        continue
                                    if any(in_SU0(mh, ph, v3[t], S, R) for t in range(4)):
                                        continue
                                    if any(in_SU0(mh, ph, vsub(v3[a], v1[b]), S, R) or in_SU0(mh, ph, vsub(v3[a], v2[b]), S, R) for a in range(5) for b in range(5)):
                                        continue
                                    h_cnt += c1 * c2 * c3
            summary[str(d)][f"({k},{j})"] = {"J": len(jpats), "B": b_cnt, "Bp": bp_cnt, "H": h_cnt}
    return summary, j_d4_orders, j_d5_orders


def make_J(off):
    a, b, c, d, s = range(off, off + 5)
    return [(a, b), (a, c), (a, d), (b, c), (b, d), (c, s), (d, s)], s


def graph_edges(copies, tail=False):
    edges = set()
    for i in range(copies):
        part, s = make_J(1 + 5 * i)
        edges.update(part)
        edges.add((0, s))
    if tail:
        n = 1 + 5 * copies
        edges.update(((0, n), (n, n + 1)))
    return edges


def check_witness_source(witness, edges, prefix, lean):
    if {tuple(edge) for edge in witness["edges"]} != edges:
        return False
    for field, suffix in (("labels", "Labels"), ("S", "S"), ("edges", "Edges")):
        match = re.search(rf"^def {prefix}{suffix} : .* := (\[.*\])$", lean, re.M)
        expected = [tuple(x) for x in witness[field]]
        if field != "edges" and len(witness["dims"]) == 1:
            expected = [(0, *value) for value in expected]
        if not match or ast.literal_eval(match.group(1)) != expected:
            return False
    return True


def ek_floor(n, m, minimum_degree):
    for N in range(n, 2 * n + 1):
        t = N - n
        for d in range(7, N):
            deficit = n * d - 2 * m
            if (
                t * d >= deficit
                and t >= d - minimum_degree
                and t * t - (d + 1) * t + deficit >= 0
                and N * d % 2 == 0
            ):
                return N
    raise ValueError("Erdos–Kelly floor not found")


def check_gt_induced_bp(p_max=6):
    # Test paths P_p and stars S_1,3 (p=4)
    trees = [[(i, i + 1) for i in range(p - 1)] for p in range(2, p_max + 1)]
    trees.append([(0, 1), (0, 2), (0, 3)]) # K_{1,3}
    for t_edges in trees:
        p = max(max(u, v) for u, v in t_edges) + 1
        tdeg = [0] * p
        for u, v in t_edges:
            tdeg[u] += 1
            tdeg[v] += 1
        gt_edges = list(t_edges)
        nxt = p
        j_by_host = {i: [] for i in range(p)}
        for x in range(p):
            for _ in range(3 - tdeg[x]):
                ej, sx = make_J(nxt)
                gt_edges.extend(ej)
                gt_edges.append((x, sx))
                j_by_host[x].append(list(range(nxt, nxt + 5)))
                nxt += 5
        # Pick leaf x, its unique T-neighbor y, and another G_T-neighbor w of y
        x = next(i for i in range(p) if tdeg[i] == 1)
        y = next(v if u == x else u for u, v in t_edges if x in (u, v))
        adj_y = [v if u == y else u for u, v in gt_edges if y in (u, v) and x not in (u, v)]
        w = adj_y[0]
        sub_nodes = [x] + j_by_host[x][0] + j_by_host[x][1] + [y, w]
        if len(set(sub_nodes)) != 13:
            return False
        eset = {tuple(sorted(e)) for e in gt_edges}
        sub_edges = [(i, j) for i in range(13) for j in range(i + 1, 13) if tuple(sorted((sub_nodes[i], sub_nodes[j]))) in eset]
        if set(sub_edges) != graph_edges(2, tail=True):
            return False
    return True


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    d7 = json.load(open(os.path.join(root, "certificates", "d7_witnesses.json")))
    ref_hnf = json.load(open(os.path.join(root, "certificates", "hnf_d3_to_d6.json")))

    bp = d7["Bp"]
    hh = d7["H"]
    lean = (Path(root) / "verification/CayleyRhoBounds.lean").read_text(encoding="utf-8")
    if (
        not check_witness_source(bp, graph_edges(2, tail=True), "bp", lean)
        or not check_witness_source(hh, graph_edges(3), "h", lean)
    ):
        print("FAIL graph definition or Lean witness differs from the replay input")
        return 1
    if (ek_floor(13, 18, 1), ek_floor(16, 24, 3)) != (22, 26):
        print("FAIL degree-deficiency floor")
        return 1
    ok_bp, msg_bp = check_induced_embedding(bp["dims"], bp["labels"], bp["S"], bp["edges"], 7)
    ok_h, msg_h = check_induced_embedding(hh["dims"], hh["labels"], hh["S"], hh["edges"], 7)
    if not ok_bp or not ok_h:
        print("FAIL witness check:", msg_bp, msg_h)
        return 1

    hnf_res, j_d4_ord, j_d5_ord = run_hnf_exhaustive()
    if hnf_res != ref_hnf:
        print("FAIL HNF table mismatch vs certificate")
        return 1
    if any(hnf_res[str(d)][sp]["Bp"] != 0 or hnf_res[str(d)][sp]["H"] != 0 for d in range(3, 7) for sp in hnf_res[str(d)]):
        print("FAIL non-zero degree <= 6 hit")
        return 1

    # POSCTRL: Theorem 4.5 J orders {7} for d=4 and {8,10,14} for d=5, plus B degree-6 survival
    pos_thm45 = (j_d4_ord == {7}) and (j_d5_ord == {8, 10, 14})
    pos_b_d6 = (hnf_res["6"]["(3,0)"]["B"] == 528) and (hnf_res["6"]["(2,2)"]["B"] == 16)
    if not (pos_thm45 and pos_b_d6 and check_gt_induced_bp()):
        print("FAIL posctrl or G_T induced check")
        return 1

    # 4 NEGCTRL checks
    # 1. Corrupt one vertex label in B'
    bad_lbls = [list(x) for x in bp["labels"]]
    bad_lbls[1][1] = (bad_lbls[1][1] + 1) % 16
    neg1 = not check_induced_embedding(bp["dims"], bad_lbls, bp["S"], bp["edges"], 7)[0]

    # 2. Break S symmetry in H (Z_42)
    bad_S = hh["S"][:-1]
    neg2 = not check_induced_embedding(hh["dims"], hh["labels"], bad_S, hh["edges"], 7)[0]

    # 3. Duplicate two vertex labels in H
    dup_lbls = [list(x) for x in hh["labels"]]
    dup_lbls[5] = list(dup_lbls[0])
    neg3 = not check_induced_embedding(hh["dims"], dup_lbls, hh["S"], hh["edges"], 7)[0]

    # 4. Drop edge in B' so non-edge has diff in S
    neg4 = not check_induced_embedding(bp["dims"], bp["labels"], bp["S"], bp["edges"][:-1], 7)[0]

    neg_cnt = sum([neg1, neg2, neg3, neg4])
    if neg_cnt != 4:
        print(f"FAIL negctrl={neg_cnt}/4")
        return 1

    print(
        f"VERIFIED_OK Bp_deg7=Z2xZ16 H_deg7=Z42 hnf_d3_6_bp=0 hnf_d3_6_h=0 "
        f"posctrl=2/2 gt_bp=True negctrl={neg_cnt}/4 graph_inputs=2/2 ek=22/26"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
