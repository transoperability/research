#!/usr/bin/env python3
"""Pure-stdlib -I -B -O zero-float zero-assert verifier for mfhg-dir01-structure-1.0.2.

Verifies:
1. All 64 dir01 3-vertex digraphs: ONLY K_3 (1) and C_3^-> (2) are grand-SP (3/64).
2. All 4,096 dir01 4-vertex digraphs: exact block signatures across all 2,223 SP digraphs
   (K2+K2=675, 2(1,0)+K2=1332, 2(1,0)+2(1,0)=204, K3+1=4, C3+1=8; 0 cross-arcs to singleton
   in all 12/12 (1,3) cases; 0 2-singleton or non-(K3/C3) 3-block cases).
3. n=5 oriented census (0 2-cycles): C3 + 2(1,0) valid cross-edge count = 27/729 (0 C3->Z arcs)
   and 2(1,0)+2(1,0)+(1) valid cross-edge count = 17/6561 (0 singleton arcs).
4. Positive checks (2/2): disjoint C3+C3 at n=6; balanced bipartite A->Z unique perfect matching.
5. Boundary checks (8/8): C3+C3 cross-arc 0->3; C3+1 with 0->3; Z-cycle 1->3->5->1;
   symmetric non-equilateral 3-block (3,2,2); bipartite 2 perfect matchings;
   and 3 converse counterexamples (symmetric K3+1 with w03=w30=2; C3+D2 with 0->3; D2+D2 with Z->A cycle).
"""
import json
import os
import sys

WIT_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "witnesses", "dir01_witnesses.json")


def fail(msg):
    raise RuntimeError(msg)


def all_partitions(items):
    if len(items) == 1:
        yield (tuple(items),)
        return
    first = items[0]
    for smaller in all_partitions(items[1:]):
        for idx, subset in enumerate(smaller):
            yield smaller[:idx] + ((first,) + subset,) + smaller[idx + 1:]
        yield ((first,),) + smaller


PARTS = {n: list(all_partitions(list(range(n)))) for n in range(2, 7)}


def sgn(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def cmp_u(a, b):
    sa, da = a
    sb, db = b
    if da == 0 and db == 0:
        return 0
    if da == 0:
        return sgn(-sb)
    if db == 0:
        return sgn(sa)
    return sgn(sa * db - sb * da)


def part_utils(n, W, p):
    res = [None] * n
    for C in p:
        if len(C) == 1:
            res[C[0]] = (0, 0)
        else:
            d = len(C) - 1
            for i in C:
                res[i] = (sum(W[i][j] for j in C if j != i), d)
    return res


def margin(n, W, p, q):
    up = part_utils(n, W, p)
    uq = part_utils(n, W, q)
    return sum(cmp_u(up[v], uq[v]) for v in range(n))


def all_sp(n, W):
    parts = PARTS[n]
    utils = [part_utils(n, W, p) for p in parts]
    sps = []
    for i, up in enumerate(utils):
        ok = True
        for j, uq in enumerate(utils):
            if i == j:
                continue
            m = sum(cmp_u(up[v], uq[v]) for v in range(n))
            if m <= 0:
                ok = False
                break
        if ok:
            sps.append(parts[i])
    return sps


def main():
    overall = True

    # 1. Exhaustive n=3 (64 digraphs)
    sp3_grand = 0
    for m in range(64):
        W = [[0] * 3 for _ in range(3)]
        arcs = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]
        for k, (u, v) in enumerate(arcs):
            if (m >> k) & 1:
                W[u][v] = 1
        sps = all_sp(3, W)
        if ((0, 1, 2),) in sps:
            sp3_grand += 1
            outd = [sum(W[i]) for i in range(3)]
            has_2cyc = any(W[i][j] and W[j][i] for i in range(3) for j in range(i + 1, 3))
            if not (outd == [2, 2, 2] or (outd == [1, 1, 1] and not has_2cyc)):
                fail(f"Unexpected n=3 grand-SP: {W}")
    if sp3_grand != 3:
        fail(f"Expected 3 grand-SP at n=3, got {sp3_grand}")

    # 2. Exhaustive n=4 (4096 digraphs)
    arcs4 = [(i, j) for i in range(4) for j in range(4) if i != j]
    sigs4 = {}
    for m in range(4096):
        W = [[0] * 4 for _ in range(4)]
        for k, (u, v) in enumerate(arcs4):
            if (m >> k) & 1:
                W[u][v] = 1
        sps = all_sp(4, W)
        for p in sps:
            desc = []
            for b in p:
                if len(b) == 1:
                    desc.append("1")
                    s = b[0]
                    if any(W[s][j] or W[j][s] for j in range(4) if j != s):
                        fail("Unexpected singleton incident arc in n=4 (1,3)")
                elif len(b) == 2:
                    x, y = b
                    desc.append(f"2({max(W[x][y], W[y][x])},{min(W[x][y], W[y][x])})")
                elif len(b) == 3:
                    ar = sum(W[x][y] for x in b for y in b if x != y)
                    desc.append("3(K3)" if ar == 6 else ("3(C3)" if ar == 3 else f"3(bad={ar})"))
                else:
                    fail("Block size >= 4")
            key = tuple(sorted(desc))
            sigs4[key] = sigs4.get(key, 0) + 1
    expected4 = {
        ("1", "3(C3)"): 8,
        ("1", "3(K3)"): 4,
        ("2(1,0)", "2(1,0)"): 204,
        ("2(1,0)", "2(1,1)"): 1332,
        ("2(1,1)", "2(1,1)"): 675,
    }
    if sigs4 != expected4:
        fail(f"n=4 mismatch: {sigs4} != {expected4}")

    # 3. n=5 oriented cross-edge exact counts
    cross_c3_2 = [(i, j) for i in (0, 1) for j in (2, 3, 4)]
    c3_2_cnt = 0
    for mask in range(729):
        W = [[0] * 5 for _ in range(5)]
        W[0][1] = 1
        W[2][3] = W[3][4] = W[4][2] = 1
        tmp = mask
        for u, x in cross_c3_2:
            st = tmp % 3
            tmp //= 3
            if st == 1:
                W[u][x] = 1
            elif st == 2:
                W[x][u] = 1
        if ((0, 1), (2, 3, 4)) in all_sp(5, W):
            if any(W[x][1] for x in (2, 3, 4)):
                fail("C3->sink arc unexpectedly allowed")
            c3_2_cnt += 1
    if c3_2_cnt != 27:
        fail(f"Expected 27 valid C3+2(1,0) cross-edges, got {c3_2_cnt}")

    cross_122 = [(i, j) for i in range(5) for j in range(i + 1, 5) if not ((i == 0 and j == 1) or (i == 2 and j == 3))]
    cnt_122 = 0
    for mask in range(6561):
        W = [[0] * 5 for _ in range(5)]
        W[0][1] = 1
        W[2][3] = 1
        tmp = mask
        for u, x in cross_122:
            st = tmp % 3
            tmp //= 3
            if st == 1:
                W[u][x] = 1
            elif st == 2:
                W[x][u] = 1
        if ((0, 1), (2, 3), (4,)) in all_sp(5, W):
            if any(W[4][j] or W[j][4] for j in range(4)):
                fail("Unexpected singleton arc in n=5 1+2(1,0)+2(1,0)")
            cnt_122 += 1
    if cnt_122 != 17:
        fail(f"Expected 17 valid 1+2(1,0)+2(1,0) cross-edges, got {cnt_122}")

    # 4. Positive checks (2/2)
    pos_ok = 0
    W_c3c3 = [[0] * 6 for _ in range(6)]
    W_c3c3[0][1] = W_c3c3[1][2] = W_c3c3[2][0] = 1
    W_c3c3[3][4] = W_c3c3[4][5] = W_c3c3[5][3] = 1
    if all_sp(6, W_c3c3) != [((0, 1, 2), (3, 4, 5))]:
        fail("Positive check 1 (disjoint C3+C3) failed")
    pos_ok += 1

    W_pos2 = [[0] * 6 for _ in range(6)]
    W_pos2[0][3] = W_pos2[1][4] = W_pos2[2][5] = 1
    W_pos2[0][4] = W_pos2[1][5] = 1
    if all_sp(6, W_pos2) != [((0, 3), (1, 4), (2, 5))]:
        fail("Positive check 2 (bipartite unique PM) failed")
    pos_ok += 1

    # 5. Boundary checks & converse counterexamples (8/8)
    bnd_ok = 0

    # B1: C3+C3 cross-arc 0->3
    W_b1 = [row[:] for row in W_c3c3]
    W_b1[0][3] = 1
    if ((0, 1, 2), (3, 4, 5)) in all_sp(6, W_b1):
        fail("Boundary check 1 (C3+C3 cross-arc 0->3) unexpectedly SP")
    bnd_ok += 1

    # B2: Singleton arc with C3+1
    W_b2 = [[0] * 4 for _ in range(4)]
    W_b2[0][1] = W_b2[1][2] = W_b2[2][0] = 1
    W_b2[0][3] = 1
    if ((0, 1, 2), (3,)) in all_sp(4, W_b2):
        fail("Boundary check 2 (C3+(3) with 0->3) unexpectedly SP")
    bnd_ok += 1

    # B3: Z-cycle inside {0->1, 2->3, 4->5} (1->3->5->1)
    W_b3 = [[0] * 6 for _ in range(6)]
    W_b3[0][1] = W_b3[2][3] = W_b3[4][5] = 1
    W_b3[1][3] = W_b3[3][5] = W_b3[5][1] = 1
    if ((0, 1), (2, 3), (4, 5)) in all_sp(6, W_b3):
        fail("Boundary check 3 (Z-cycle) unexpectedly SP")
    bnd_ok += 1

    # B4: Symmetric non-equilateral 3-block (w01=3, w02=2, w12=2)
    W_b4 = [[0, 3, 2], [3, 0, 2], [2, 2, 0]]
    if ((0, 1, 2),) in all_sp(3, W_b4):
        fail("Boundary check 4 (non-equilateral symmetric 3-block) unexpectedly SP")
    bnd_ok += 1

    # B5: Bipartite with 2 perfect matchings
    W_b5 = [row[:] for row in W_pos2]
    W_b5[1][3] = 1
    if all_sp(6, W_b5):
        fail("Boundary check 5 (non-unique bipartite PM) unexpectedly SP")
    bnd_ok += 1

    # B6 (Converse counterexample 1): Symmetric equilateral K3 + singleton with w03=w30=2
    W_b6 = [[0, 1, 1, 2], [1, 0, 1, 0], [1, 1, 0, 0], [2, 0, 0, 0]]
    if margin(4, W_b6, ((0, 1, 2), (3,)), ((1, 2), (0, 3))) != -2:
        fail("Boundary check 6 (sym K3+1 converse counterexample) margin mismatch")
    if ((0, 1, 2), (3,)) in all_sp(4, W_b6):
        fail("Boundary check 6 unexpectedly SP")
    bnd_ok += 1

    # B7 (Converse counterexample 2): Directed binary C3 + 2(1,0) with 0->3 (no C3->head arc)
    W_b7 = [[0] * 5 for _ in range(5)]
    W_b7[0][1] = W_b7[1][2] = W_b7[2][0] = 1
    W_b7[3][4] = 1
    W_b7[0][3] = 1
    if margin(5, W_b7, ((0, 1, 2), (3, 4)), ((1, 2), (0, 3), (4,))) != 0:
        fail("Boundary check 7 (C3+D2 tail arc converse counterexample) margin mismatch")
    if ((0, 1, 2), (3, 4)) in all_sp(5, W_b7):
        fail("Boundary check 7 unexpectedly SP")
    bnd_ok += 1

    # B8 (Converse counterexample 3): Two 2(1,0) pairs with D[Z] acyclic (no arcs in Z), Z->A cycle 1->2, 3->0
    W_b8 = [[0] * 4 for _ in range(4)]
    W_b8[0][1] = W_b8[2][3] = 1
    W_b8[1][2] = W_b8[3][0] = 1
    if margin(4, W_b8, ((0, 1), (2, 3)), ((0, 1, 2, 3),)) != 0:
        fail("Boundary check 8 (D2+D2 acyclic heads converse counterexample) margin mismatch")
    if ((0, 1), (2, 3)) in all_sp(4, W_b8):
        fail("Boundary check 8 unexpectedly SP")
    bnd_ok += 1

    # Witness JSON check
    with open(WIT_PATH, "r", encoding="utf-8") as f:
        wdoc = json.load(f)
    if wdoc.get("n4_total_sp") != 2223 or len(wdoc.get("witnesses", [])) < 4 or len(wdoc.get("converse_counterexamples", [])) != 3:
        fail("Witness file mismatch")

    if not overall:
        sys.exit(1)

    print(
        f"MFHG_DIR01_VERIFIED n3_sp=3/64 n4_sp=2223/4096 n5_c3_2={c3_2_cnt}/729 "
        f"n5_122={cnt_122}/6561 positive_checks={pos_ok}/2 boundary_checks={bnd_ok}/8"
    )


if __name__ == "__main__":
    main()
