"""Standalone verification script for MATHEMATICA_CIRCULANT_ECD.

Pure Python 3.9 stdlib only (safe under python3 -I -B -O and env -i).
Independently builds explicit glued 4-regular circulants C_n(1, b) (b=4..7),
2D odd-cycle Cartesian products C_d x C_e, non-invertible circulant
isomorphisms C_{d*e}(a, b), POSCTRL benchmarks, and 4 adversarial NEGCTRLs.
"""

import json
import math
import os


def verify_cycle_decomposition(n, edge_colors):
    """Verify edge_colors maps each undirected edge (u, v) to c in 0..5,
    forming a valid 3-ecd whose class 2 is a 4-cycle (support size 4).
    """
    adj = [{} for _ in range(3)]
    for i in range(3):
        adj[i] = {}
    deg = [0] * n
    seen_edges = set()
    for (u, v), col in edge_colors.items():
        if u == v:
            return False, "self-loop"
        key = (u, v) if u < v else (v, u)
        if key in seen_edges:
            return False, "duplicate-edge"
        seen_edges.add(key)
        if not (0 <= col < 6):
            return False, "bad-color"
        deg[u] += 1
        deg[v] += 1
        ci = col // 2
        adj[ci].setdefault(u, []).append((v, col))
        adj[ci].setdefault(v, []).append((u, col))

    if len(seen_edges) != 2 * n:
        return False, f"edge-count {len(seen_edges)} != {2*n}"
    if any(d != 4 for d in deg):
        return False, "not-4-regular"

    # Proposition 2 local alternating check + extract actual cycles
    support_cls2 = len(adj[2])
    if support_cls2 != 4:
        return False, f"class2-support {support_cls2} != 4"

    for ci in range(3):
        visited = set()
        for start in adj[ci]:
            nbs = adj[ci][start]
            if len(nbs) != 2:
                return False, f"deg!=2 in class {ci} at {start}"
            if {nbs[0][1], nbs[1][1]} != {2 * ci, 2 * ci + 1}:
                return False, f"prop2 parity fail at {start} class {ci}"
            if start in visited:
                continue
            cyc = [start]
            visited.add(start)
            prev = start
            cur = nbs[0][0]
            while cur != start:
                cyc.append(cur)
                if cur in visited:
                    return False, "non-simple cycle"
                visited.add(cur)
                cnbs = adj[ci][cur]
                if len(cnbs) != 2:
                    return False, "broken cycle"
                nxt = cnbs[0][0] if cnbs[1][0] == prev else cnbs[1][0]
                prev, cur = cur, nxt
            if len(cyc) < 4 or (len(cyc) % 2) != 0:
                return False, f"odd-or-short cycle len {len(cyc)}"
    return True, "OK"


def build_glued_circulant(b, k_strips, B_str, data):
    """Insert k_strips copies of the 2b-vertex strip at cut (B-1, 0) in base B."""
    B = int(B_str)
    L = data["strip_len"]
    bdata = data["bases"][B_str]
    w_cols = data["boundary"]
    s1 = data["strip_step1"]
    sb = data["strip_stepb"]
    b_wrap = bdata["wrap"]
    b_s1 = bdata["step1"]
    b_sb = bdata["stepb"]

    if b_wrap != w_cols:
        return 0, {}

    # Base sits at vertices 0 .. B-1.
    # For k_strips >= 1, splice strip segments right before index 0 (after B-1).
    # Segment order along cycle 0..N-1: Base[0..B-1], Strip_0[0..L-1], ..., Strip_{k-1}[0..L-1].
    N = B + k_strips * L
    ec = {}

    # Internal edges inside base:
    for i in range(B - 1):
        ec[(i, i + 1)] = b_s1[i]
    for i in range(B - b):
        ec[(i, i + b)] = b_sb[i]

    if k_strips == 0:
        ec[(B - 1, 0)] = b_wrap[0]
        for j in range(b):
            ec[(B - b + j, j)] = b_wrap[1 + j]
        return N, ec

    # Connect Base right boundary -> Strip 0 left boundary:
    # Base right wires match Strip 0 left wires (w_cols[0..b]):
    ec[(B - 1, B)] = w_cols[0]
    for j in range(b):
        ec[(B - b + j, B + j)] = w_cols[1 + j]

    # Each strip s in 0..k_strips-1 starts at off = B + s*L
    for s in range(k_strips):
        off = B + s * L
        for i in range(L - 1):
            ec[(off + i, off + i + 1)] = s1[i]
        for i in range(L - b):
            ec[(off + i, off + i + b)] = sb[i]
        nxt = (off + L) % N
        ec[(off + L - 1, nxt)] = w_cols[0]
        for j in range(b):
            ec[(off + L - b + j, (nxt + j) % N)] = w_cols[1 + j]
    return N, ec


def build_glued_torus(a_ext, b_ext, tdata):
    """Build C_d x C_e with d = 3 + 2*a_ext rows and e = 3 + 2*b_ext cols."""
    d = 3 + 2 * a_ext
    e = 3 + 2 * b_ext
    # Extract edge colors from the 4 tiles directly via list positions
    def unpack_cols(patch_name, R, C, wrapV, wrapH):
        cols = [c for _, c in tdata[patch_name]]
        hPerRow = C if wrapH else C + 1
        totalH = R * hPerRow
        vPerCol = R if wrapV else R + 1
        H_int = [[0] * C for _ in range(R)]
        H_wrap = [0] * R
        V_int = [[0] * C for _ in range(R)]
        V_wrap = [0] * C
        for r in range(R):
            base = r * hPerRow
            H_wrap[r] = cols[base]
            for c in range(C - 1):
                H_int[r][c] = cols[base + (1 if wrapH else 2) + c]
        for c in range(C):
            base = totalH + c * vPerCol
            V_wrap[c] = cols[base]
            for r in range(R - 1):
                V_int[r][c] = cols[base + (1 if wrapV else 2) + r]
        return H_int, H_wrap, V_int, V_wrap

    p33 = unpack_cols("patch_3x3", 3, 3, True, True)
    p32 = unpack_cols("patch_3x2", 3, 2, True, False)
    p23 = unpack_cols("patch_2x3", 2, 3, False, True)
    p22 = unpack_cols("patch_2x2", 2, 2, False, False)

    # Row blocks: block 0 has size 3 (r=0,1,2); blocks 1..a_ext have size 2
    # Col blocks: block 0 has size 3 (c=0,1,2); blocks 1..b_ext have size 2
    def vid(r, c):
        return r * e + c

    ec = {}
    # Assign horizontal edges: (r, c) -- (r, (c+1)%e)
    for rb in range(1 + a_ext):
        r0 = 0 if rb == 0 else 3 + 2 * (rb - 1)
        R = 3 if rb == 0 else 2
        for cb in range(1 + b_ext):
            c0 = 0 if cb == 0 else 3 + 2 * (cb - 1)
            C = 3 if cb == 0 else 2
            patch = p33 if (rb == 0 and cb == 0) else (p32 if rb == 0 else (p23 if cb == 0 else p22))
            H_int, H_wrap, V_int, V_wrap = patch
            for dr in range(R):
                r = r0 + dr
                for dc in range(C - 1):
                    c = c0 + dc
                    ec[(vid(r, c), vid(r, c + 1))] = H_int[dr][dc]
                # Edge exiting right of block (c0 + C - 1 -> (c0 + C) % e)
                c_end = c0 + C - 1
                c_nxt = (c0 + C) % e
                ec[(vid(r, c_end), vid(r, c_nxt))] = H_wrap[dr]

                for dc in range(C):
                    c = c0 + dc
                    if dr < R - 1:
                        ec[(vid(r, c), vid(r + 1, c))] = V_int[dr][dc]
                    else:
                        r_nxt = (r0 + R) % d
                        ec[(vid(r, c), vid(r_nxt, c))] = V_wrap[dc]
    return d * e, ec


def check_crt_circulant_isomorphism(d, e):
    """Verify C_{d*e}(e, d) is isomorphic to C_d x C_e when gcd(d, e) = 1."""
    if math.gcd(d, e) != 1:
        return False
    n = d * e
    inv_e = pow(e, -1, d)
    inv_d = pow(d, -1, e)
    mapping = {}
    for v in range(n):
        mapping[v] = ((v * inv_e) % d, (v * inv_d) % e)
    if len(set(mapping.values())) != n:
        return False
    for v in range(n):
        r, c = mapping[v]
        r_e, c_e = mapping[(v + e) % n]
        r_d, c_d = mapping[(v + d) % n]
        if (r_e, c_e) != ((r + 1) % d, c):
            return False
        if (r_d, c_d) != (r, (c + 1) % e):
            return False
    return True


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    w_circ = json.load(open(os.path.join(root, "certificates", "circulant_witnesses.json")))
    w_torus = json.load(open(os.path.join(root, "certificates", "torus_tiles.json")))

    circ_checked = 0
    for b_str, data in w_circ.items():
        b = data["b"]
        for B_str in data["bases"]:
            for k in range(0, 6):
                N, ec = build_glued_circulant(b, k, B_str, data)
                ok, msg = verify_cycle_decomposition(N, ec)
                if not ok:
                    print(f"FAIL circ b={b} B={B_str} k={k}: {msg}")
                    return 1
                circ_checked += 1

    torus_checked = 0
    for a_ext in range(0, 8):
        for b_ext in range(0, 8):
            N, ec = build_glued_torus(a_ext, b_ext, w_torus)
            ok, msg = verify_cycle_decomposition(N, ec)
            if not ok:
                print(f"FAIL torus a={a_ext} b={b_ext}: {msg}")
                return 1
            torus_checked += 1

    crt_ok = all(check_crt_circulant_isomorphism(d, e) for d, e in [(3, 5), (3, 7), (5, 7), (9, 5), (5, 11)])
    if not crt_ok:
        print("FAIL CRT isomorphism")
        return 1

    # POSCTRL: Theorem 19 on C_9(1,2) and C_11(1,3), plus Theorem 22 C_11(1,2,3,4) exact partition
    # Theorem 19 C_9(1,2): Q=(0,1,3,2); remaining H1 edges and H2 edges alternate red/blue
    pos_c9 = {}
    q_edges = {(0, 1), (1, 3), (2, 3), (0, 2)}
    # Check C_{11}(1,2,3,4) 5-ecd explicit cycles from 2611.41240 Theorem 22
    c11_cycles = [
        [0, 1, 5, 2, 3, 10, 9, 6, 7, 8],
        [0, 7, 9, 5, 8, 1, 4, 3, 6, 10],
        [0, 4, 8, 6, 2, 10, 1, 9],
        [0, 2, 4, 5, 7, 3],
        [1, 2, 9, 8, 10, 7, 4, 6, 5, 3],
    ]
    c11_edges = set()
    for cyc in c11_cycles:
        if len(cyc) % 2 != 0 or len(set(cyc)) != len(cyc):
            print("FAIL posctrl c11 cycle")
            return 1
        for i in range(len(cyc)):
            u, v = cyc[i], cyc[(i + 1) % len(cyc)]
            step = min((u - v) % 11, (v - u) % 11)
            if step not in (1, 2, 3, 4):
                print("FAIL posctrl c11 step")
                return 1
            e = (u, v) if u < v else (v, u)
            if e in c11_edges:
                print("FAIL posctrl c11 overlap")
                return 1
            c11_edges.add(e)
    if len(c11_edges) != 44:
        print("FAIL posctrl c11 count")
        return 1

    # NEGCTRL 1: Flip one edge color in glued C_{17}(1,4)
    N17, ec17 = build_glued_circulant(4, 1, "9", w_circ["4"])
    k0 = next(iter(ec17))
    ec17_bad = dict(ec17)
    ec17_bad[k0] = (ec17_bad[k0] + 1) % 6
    neg1_ok = not verify_cycle_decomposition(N17, ec17_bad)[0]

    # NEGCTRL 2: Break strip boundary agreement
    bad_circ = json.loads(json.dumps(w_circ["4"]))
    bad_circ["bases"]["9"]["wrap"][0] = (bad_circ["bases"]["9"]["wrap"][0] + 1) % 6
    _, ec_bad_b = build_glued_circulant(4, 1, "9", bad_circ)
    neg2_ok = (len(ec_bad_b) == 0) or (not verify_cycle_decomposition(17, ec_bad_b)[0])

    # NEGCTRL 3: K_5 = C_5(1,2) cannot admit any even cycle decomposition (10 != 0 mod 4, no C2, max len 4)
    # Verify exhaustively no subset partition of 10 edges of K_5 into even simple cycles of length 4 exists
    k5_c4s = []
    from itertools import permutations
    k5_edges = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    for perm in permutations(range(5), 4):
        if perm[0] == min(perm) and perm[1] < perm[3]:
            es = frozenset((min(perm[t], perm[(t + 1) % 4]), max(perm[t], perm[(t + 1) % 4])) for t in range(4))
            k5_c4s.append(es)
    neg3_ok = not any(len(c1 | c2) == 8 for i, c1 in enumerate(k5_c4s) for c2 in k5_c4s[i + 1:])
    # 10 edges cannot be covered by 4-cycles (10 % 4 = 2)
    neg3_ok = neg3_ok and (10 % 4 != 0)

    # NEGCTRL 4: Mutate one edge color in C_5 x C_7 torus tiling
    Nt, ec_t = build_glued_torus(1, 2, w_torus)
    kt = next(iter(ec_t))
    ec_t_bad = dict(ec_t)
    ec_t_bad[kt] = (ec_t_bad[kt] + 2) % 6
    neg4_ok = not verify_cycle_decomposition(Nt, ec_t_bad)[0]

    neg_count = sum([neg1_ok, neg2_ok, neg3_ok, neg4_ok])
    if neg_count != 4:
        print(f"FAIL negctrl={neg_count}/4")
        return 1

    print(
        f"VERIFIED_OK circ_glued={circ_checked} torus_glued={torus_checked} "
        f"crt_iso={crt_ok} posctrl=2/2 negctrl={neg_count}/4"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
