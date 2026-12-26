#!/usr/bin/env python3
"""
Pure-stdlib exact integer/GF(2)/LC-orbit verifier for:
  encoded-fusion-lc-bounds (arXiv:2611.22412v1)
The Python standard library and a C11 compiler suffice.
"""
import json
import os
import sys
import time
from itertools import combinations, permutations, product
from pathlib import Path
import subprocess
import tempfile
from collections import Counter, deque


def fail(msg):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    raise SystemExit(1)


def popcount(x):
    return bin(x).count("1")


def gf2_rank(rows, ncols):
    rows = list(rows)
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(rows)):
            if (rows[i] >> c) & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and ((rows[i] >> c) & 1):
                rows[i] ^= rows[r]
        r += 1
    return r


def parse_pauli(s):
    n = len(s)
    x = 0
    z = 0
    for i, ch in enumerate(s):
        if ch in ("X", "Y"):
            x |= 1 << i
        if ch in ("Z", "Y"):
            z |= 1 << i
    return (x << n) | z


def comm_pauli(a, b, n):
    mask = (1 << n) - 1
    ax, az = a >> n, a & mask
    bx, bz = b >> n, b & mask
    return (popcount(ax & bz) + popcount(az & bx)) & 1


def verify_css_and_fixed_bases(r1_q):
    # 1. Rotated Surface Codes d = 3, 5, 7, 9, 11 (R* = 1 via all-Y)
    for d in (3, 5, 7, 9, 11):
        n = d * d
        x_stabs = []
        z_stabs = []
        for r in range(d - 1):
            for c in range(d - 1):
                pts = [r * d + c, r * d + c + 1, (r + 1) * d + c, (r + 1) * d + c + 1]
                if (r + c) % 2 == 0:
                    x_stabs.append(pts)
                else:
                    z_stabs.append(pts)
        for c in range(0, d - 1, 2):
            z_stabs.append([c, c + 1])
            z_stabs.append([(d - 1) * d + c + 1, (d - 1) * d + c + 2])
        for r in range(1, d - 1, 2):
            x_stabs.append([r * d, (r + 1) * d])
        for r in range(0, d - 1, 2):
            x_stabs.append([r * d + (d - 1), (r + 1) * d + (d - 1)])

        gens = []
        sx_rows = []
        sz_rows = []
        for xs in x_stabs:
            v = 0
            for i in xs:
                v |= 1 << i
            sx_rows.append(v)
            gens.append(v << n)
        for zs in z_stabs:
            v = 0
            for i in zs:
                v |= 1 << i
            sz_rows.append(v)
            gens.append(v)

        for i in range(len(gens)):
            for j in range(i + 1, len(gens)):
                if comm_pauli(gens[i], gens[j], n) != 0:
                    fail("Surface d=%d stabilizer pair fails commutativity" % d)
        if gf2_rank(gens, 2 * n) != n - 1:
            fail("Surface d=%d wrong stabilizer rank" % d)
        if len(sx_rows) + len(sz_rows) - gf2_rank(sx_rows + sz_rows, n) != 0:
            fail("Surface d=%d S_X cap S_Z != {0}" % d)
        FY = [((1 << i) << n) | (1 << i) for i in range(n)]
        if gf2_rank(gens + FY, 2 * n) != 2 * n - 1:
            fail("Surface d=%d all-Y fails R*=1" % d)

    # 2. Generalized Shor Codes p = 3, 5, 7 (R* = 1 via all-Y)
    for p in (3, 5, 7):
        n = p * p
        gens = []
        for b in range(p):
            for i in range(p - 1):
                q1, q2 = b * p + i, b * p + i + 1
                gens.append((1 << q1) | (1 << q2))
        for b in range(p - 1):
            vx = 0
            for q in range(b * p, (b + 2) * p):
                vx |= 1 << q
            gens.append(vx << n)
        if gf2_rank(gens, 2 * n) != n - 1:
            fail("Shor p=%d wrong rank" % p)
        FY = [((1 << i) << n) | (1 << i) for i in range(n)]
        if gf2_rank(gens + FY, 2 * n) != 2 * n - 1:
            fail("Shor p=%d all-Y fails R*=1" % p)

    # 3. Five [[5,1,3]], Steane [[7,1,3]], QRM [[15,1,3]], Q4 [[15,1]]
    five = [parse_pauli(s) for s in ("XZZXI", "IXZZX", "XIXZZ", "ZXIXZ")]
    FY5 = [((1 << i) << 5) | (1 << i) for i in range(5)]
    if (gf2_rank(five, 10) != 4 or gf2_rank(five + FY5, 10) != 9
            or any(comm_pauli(g, parse_pauli("YYYYY"), 5) for g in five)):
        fail("Five [[5,1,3]] all-Y failed")

    def check_basis_rank(gens, n, q, label):
        if len(q) != n or any(x not in (0, 1, 2) for x in q):
            fail("%s invalid q length" % label)
        if gf2_rank(gens, 2 * n) != n - 1:
            fail("%s wrong rank" % label)
        Fq = [((1 << i if q[i] in (0, 2) else 0) << n) | (1 << i if q[i] in (1, 2) else 0) for i in range(n)]
        if gf2_rank(gens + Fq, 2 * n) != 2 * n - 1:
            fail("%s q witness fails S cap F_q = {0}" % label)

    steane = [parse_pauli(s) for s in ("IIIXXXX", "IXXIIXX", "XIXIXIX", "IIIZZZZ", "IZZIIZZ", "ZIZIZIZ")]
    check_basis_rank(steane, 7, r1_q["Steane_7"], "Steane_7")

    H15 = [[(c >> b) & 1 for c in range(1, 16)] for b in range(4)]
    rm_gens = [parse_pauli("".join("X" if H15[b][c] else "I" for c in range(15))) for b in range(4)]
    rm_Z_rows = list(H15) + [[H15[i][c] & H15[j][c] for c in range(15)] for i in range(4) for j in range(i + 1, 4)]
    rm_gens += [parse_pauli("".join("Z" if r[c] else "I" for c in range(15))) for r in rm_Z_rows]
    check_basis_rank(rm_gens, 15, r1_q["QRM_15"], "QRM_15")
    rm_word = "XXXYYYXYYXYYXYY"
    check_basis_rank(rm_gens, 15, ["XZY".index(q) for q in rm_word], "QRM corrected basis")
    if any(comm_pauli(g, parse_pauli(rm_word), 15) for g in rm_gens):
        fail("Reed-Muller full word does not commute")

    def is_perfect(gens, n, word):
        full = parse_pauli(word)
        if any(comm_pauli(g, full, n) for g in gens):
            return False
        bases = [parse_pauli("I" * i + q + "I" * (n - i - 1)) for i, q in enumerate(word)]
        return gf2_rank(gens + bases, 2 * n) == 2 * n - 1

    if any(is_perfect(steane, 7, "".join(q)) for q in product("XYZ", repeat=7)):
        fail("A Steane one-round assignment should not exist")


    adj_q4 = [0] * 16
    for u in range(16):
        for b in range(4):
            v = u ^ (1 << b)
            adj_q4[u] |= 1 << v
    u0 = 1
    sg_q4 = [
        (((1 << (u - 1)) | ((1 << (u0 - 1)) if (adj_q4[0] >> u) & 1 else 0)) << 15)
        | ((adj_q4[u] >> 1) ^ ((adj_q4[u0] >> 1) if (adj_q4[0] >> u) & 1 else 0))
        for u in range(1, 16)
        if u != u0
    ]
    check_basis_rank(sg_q4, 15, r1_q["Q4_15"], "Q4_15")
    all_vertices = (1 << 16) - 1
    for x in range(1 << 16):
        z = sum((popcount(row & x) % 2) << i for i, row in enumerate(adj_q4))
        if (x | z) != all_vertices:
            continue
        word = "".join("IZXY"[2 * ((x >> i) & 1) + ((z >> i) & 1)] for i in range(1, 16))
        if is_perfect(sg_q4, 15, word):
            fail("A rooted Q4 one-round assignment should not exist")



def lc_mask(adj, v):
    n1 = len(adj)
    nb = [u for u in range(n1) if (adj[v] >> u) & 1]
    res = list(adj)
    for i in range(len(nb)):
        u = nb[i]
        for j in range(i + 1, len(nb)):
            w = nb[j]
            res[u] ^= 1 << w
            res[w] ^= 1 << u
    return tuple(res)


def ecc0_adj(adj):
    n1 = len(adj)
    all_mask = (1 << n1) - 1
    vis = 1 | adj[0]
    if not adj[0]:
        return 99
    if vis == all_mask:
        return 1
    f2 = 0
    m = adj[0]
    while m:
        lsb = m & -m
        u = lsb.bit_length() - 1
        m ^= lsb
        f2 |= adj[u]
    vis |= f2
    if vis == all_mask:
        return 2
    f = vis
    for _ in range(n1):
        nf = f
        mm = f
        while mm:
            lsb = mm & -mm
            u = lsb.bit_length() - 1
            mm ^= lsb
            nf |= adj[u]
        if nf == f:
            break
        f = nf
    return 3 if f == all_mask else 99


def code_distance_graph(adj):
    n1 = len(adj)
    min_wt = 99
    for a in range(1, 1 << n1):
        a0 = a & 1
        ga0 = popcount(adj[0] & a) & 1
        if a0 == 0 and ga0 == 0:
            continue
        x_phys = a >> 1
        z_phys = 0
        for i in range(1, n1):
            if popcount(adj[i] & a) & 1:
                z_phys |= 1 << (i - 1)
        wt = popcount(x_phys | z_phys)
        if wt < min_wt:
            min_wt = wt
    return min_wt


def verify_exhaustive_n5_and_orbits():
    # 1. Exhaustive n=5 qubits (n1=6, 32768 graphs)
    n1 = 6
    idx = 0
    pidx = [[0] * n1 for _ in range(n1)]
    for i in range(n1):
        for j in range(i + 1, n1):
            pidx[i][j] = pidx[j][i] = idx
            idx += 1
    done = bytearray(1 << idx)

    def g_to_adj(g):
        adj = [0] * n1
        k = 0
        for i in range(n1):
            for j in range(i + 1, n1):
                if (g >> k) & 1:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
                k += 1
        return tuple(adj)

    def lc_g(g, v):
        nb = [u for u in range(n1) if u != v and ((g >> pidx[v][u]) & 1)]
        for i in range(len(nb)):
            for j in range(i + 1, len(nb)):
                g ^= 1 << pidx[nb[i]][nb[j]]
        return g

    r1 = r2 = r3 = 0
    for g in range(1 << idx):
        if done[g]:
            continue
        e0 = ecc0_adj(g_to_adj(g))
        if e0 == 99:
            done[g] = 1
            continue
        done[g] = 1
        q = deque([g])
        best = e0
        while q:
            c = q.popleft()
            for v in range(n1):
                nx = lc_g(c, v)
                if not done[nx]:
                    done[nx] = 1
                    q.append(nx)
                    en = ecc0_adj(g_to_adj(nx))
                    if en < best:
                        best = en
        if best == 1:
            r1 += 1
        elif best == 2:
            r2 += 1
        else:
            r3 += 1
    if (r1, r2, r3) != (297, 15, 0):
        fail("n=5 exhaustive LC census mismatch: %s" % ((r1, r2, r3),))

    # 2. K_{2,2,2} closed LC orbit & d=1 check
    def check_orbit(edges, n_verts, expected_size, expected_min_ecc, expected_dist, label):
        adj = [0] * n_verts
        for u, v in edges:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        adj = tuple(adj)
        seen = {adj}
        q = deque([adj])
        best = ecc0_adj(adj)
        deg_hist = Counter()
        while q:
            c = q.popleft()
            deg_hist[popcount(c[0])] += 1
            e = ecc0_adj(c)
            if e < best:
                best = e
            for v in range(n_verts):
                nx = lc_mask(c, v)
                if nx not in seen:
                    seen.add(nx)
                    q.append(nx)
        if len(seen) != expected_size or best != expected_min_ecc:
            fail("%s orbit mismatch: size=%d min_ecc=%d" % (label, len(seen), best))
        if expected_dist is not None and code_distance_graph(adj) != expected_dist:
            fail("%s distance mismatch" % label)
        return deg_hist

    k222 = [(0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (1, 3), (1, 4), (1, 5), (2, 4), (2, 5), (3, 4), (3, 5)]
    dh5 = check_orbit(k222, 6, 40, 2, 1, "K222")
    if dict(dh5) != {1: 10, 2: 8, 3: 12, 4: 10}:
        fail("K222 root degree histogram mismatch: %s" % dict(dh5))

    # 3. Q_3 [[7,1,3]] closed orbit & pure-pivot impossibility
    q3 = [(u, u ^ (1 << b)) for u in range(8) for b in range(3) if u < (u ^ (1 << b))]
    dh7 = check_orbit(q3, 8, 532, 2, 3, "Q3")
    if dict(dh7) != {3: 280, 5: 252}:
        fail("Q3 root degree histogram mismatch: %s" % dict(dh7))

    # Pure Schur-pivoting impossibility on Q_3
    adj_q3 = [0] * 8
    for u, v in q3:
        adj_q3[u] |= 1 << v
        adj_q3[v] |= 1 << u
    for U in range(0, 256, 2):
        rows_M = [adj_q3[v] if (U >> v) & 1 else (1 << v) for v in range(8)]
        rows_N = [(1 << v) if (U >> v) & 1 else adj_q3[v] for v in range(8)]
        singular = False
        for c in range(8):
            piv = None
            for r in range(c, 8):
                if (rows_M[r] >> c) & 1:
                    piv = r
                    break
            if piv is None:
                singular = True
                break
            rows_M[c], rows_M[piv] = rows_M[piv], rows_M[c]
            rows_N[c], rows_N[piv] = rows_N[piv], rows_N[c]
            for r in range(8):
                if r != c and ((rows_M[r] >> c) & 1):
                    rows_M[r] ^= rows_M[c]
                    rows_N[r] ^= rows_N[c]
        if not singular:
            g2 = tuple(rows_N[v] & ~(1 << v) for v in range(8))
            if ecc0_adj(g2) <= 2:
                fail("Q3 unexpectedly reduced by pure pivot U=%d" % U)

    # 4. K_{2,2,2,2} and K_{2,2,2,2,2} closed orbits
    k2222 = [(u, v) for i in range(4) for j in range(i + 1, 4) for u in (2 * i, 2 * i + 1) for v in (2 * j, 2 * j + 1)]
    check_orbit(k2222, 8, 149, 2, 1, "K2222")
    k22222 = [(u, v) for i in range(5) for j in range(i + 1, 5) for u in (2 * i, 2 * i + 1) for v in (2 * j, 2 * j + 1)]
    check_orbit(k22222, 10, 526, 2, 1, "K22222")


def verify_lc_reduction_cases(cases):
    for rec in cases:
        n1 = int(rec["n1"])
        adj = [0] * n1
        for u, v in rec["edges"]:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        cur = tuple(adj)
        if ecc0_adj(cur) != 3:
            fail("%s initial ecc != 3" % rec["name"])
        for mv in rec["seq"]:
            if not (0 <= mv < n1):
                fail("%s invalid vertex %s" % (rec["name"], mv))
            cur = lc_mask(cur, int(mv))
        if ecc0_adj(cur) > 2:
            fail("%s final ecc > 2 after seq" % rec["name"])


def verify_labelings_and_pivots():
    def require(cond, message):
        if not cond:
            fail(message)

    def adjacency(n, edges):
        rows = [0] * n
        for i, j in edges:
            rows[i] |= 1 << j
            rows[j] |= 1 << i
        return tuple(rows)

    def orbit(graph):
        seen = {graph}
        pending = [graph]
        while pending:
            current = pending.pop()
            for vertex in range(len(current)):
                neighbor = lc_mask(current, vertex)
                if neighbor not in seen:
                    seen.add(neighbor)
                    pending.append(neighbor)
        return seen

    def relabel(graph, labels):
        return adjacency(len(graph),
                         ((labels[i], labels[j])
                          for i, j in combinations(range(len(graph)), 2)
                          if (graph[i] >> j) & 1))

    octahedron = adjacency(6, ((i, j) for i, j in
                               combinations(range(6), 2)
                               if i // 2 != j // 2))
    seen = set()
    count = 0
    for labels in permutations(range(6)):
        graph = relabel(octahedron, labels)
        if graph not in seen:
            closed = orbit(graph)
            require(len(closed) == 40 and min(map(ecc0_adj, closed)) == 2,
                    "octahedral orbit")
            seen.update(closed)
            count += 1
    require(count == 15, "octahedral orbit count")

    cube = tuple(sum(1 << (i ^ (1 << b)) for b in range(3))
                 for i in range(8))
    cube_labels = {relabel(cube, (0,) + p)
                   for p in permutations(range(1, 8))}
    require(len(cube_labels) == 840, "root-fixed cube labelings")
    require(len(orbit(cube) & cube_labels) == 28, "cube orbit labelings")

    pairs = [(x, sum((popcount(row & x) % 2) << i
                     for i, row in enumerate(cube)))
             for x in range(256)]
    pivots = 0
    for subset in range(0, 256, 2):
        images = {}
        for x, z in pairs:
            switch = (x ^ z) & subset
            images[x ^ switch] = z ^ switch
        if len(images) == 256:
            pivots += 1
            graph = [images[1 << i] & ~(1 << i) for i in range(8)]
            reached = 1
            for step in range(1, 4):
                prior = reached
                for i, row in enumerate(graph):
                    if (prior >> i) & 1:
                        reached |= row
                if reached == 255:
                    break
            require(reached == 255 and step == 3, "cube pivot distance")
    require(pivots == 28, "nonsingular cube pivot count")

    for size in range(2, 6):
        edges = list(combinations(range(size), 2))
        seen = set()
        count = 0
        for mask in range(1 << len(edges)):
            graph = adjacency(size, (edge for i, edge in enumerate(edges)
                                     if (mask >> i) & 1))
            if graph not in seen and ecc0_adj(graph) != 99:
                closed = orbit(graph)
                require(min(map(ecc0_adj, closed)) == 1, "small orbit")
                seen.update(closed)
                count += 1
        require(count == (1, 1, 4, 27)[size - 2], "small orbit count")


def verify_full_census():
    expected = [
        (1, 2, 1, 1, 0, 0, 0, 0, 0, 0),
        (2, 8, 4, 1, 0, 0, 0, 0, 0, 0),
        (3, 64, 38, 4, 0, 0, 0, 0, 0, 0),
        (4, 1024, 728, 27, 0, 0, 0, 0, 0, 0),
        (5, 32768, 26704, 297, 15, 0, 15, 0, 0, 0),
        (6, 2097152, 1866256, 5653, 450, 0, 375, 75, 0, 0),
        (7, 268435456, 251548592, 202232, 12490, 0, 9520, 2940, 30, 0),
    ]
    keys = ("physical", "graphs", "connected", "r1", "r2", "r3plus",
            "r2_d1", "r2_d2", "r2_d3", "r2_d4plus")
    wanted = ["LC_CENSUS " + " ".join(f"{key}={value}" for key, value in zip(keys, row))
              for row in expected]
    c_path = Path(__file__).with_name("lc_census.c")
    with tempfile.TemporaryDirectory() as directory:
        executable = Path(directory) / "lc_census"
        subprocess.run(["cc", "-std=c11", "-O3", str(c_path), "-o", str(executable)], check=True)
        out = subprocess.run([str(executable)], capture_output=True, text=True, check=True)
    if out.stdout.splitlines() != wanted:
        fail(f"unexpected full census: {out.stdout}")
    print(out.stdout, end="")


def main():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(os.path.dirname(here), "witnesses", "witnesses_encoded_fusion_20261201.json")
    with open(wpath, "r") as f:
        data = json.load(f)

    verify_css_and_fixed_bases(data["r1_q_witnesses"])
    verify_exhaustive_n5_and_orbits()
    verify_lc_reduction_cases(data["lc_reduction_cases"])

    verify_labelings_and_pivots()
    verify_full_census()
    dt = time.time() - t0
    sys.stdout.write(
        "FUSION_PASS surf_d=3..11 shor_p=3..7 fixed_examples=2 n5_orbits=312(R3=0) q3_n7_d3_R2=532 lc_red=%d(max62v) full_census=1..7 steane_R2=OK q4_R2=OK time=%.2fs\n"
        % (len(data["lc_reduction_cases"]), dt)
    )


if __name__ == "__main__":
    main()
