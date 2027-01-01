#!/usr/bin/env python3
"""Pure-stdlib -I -B -O zero-float zero-assert verifier for mfhg-dir01-oriented-collapse-1.0.3.

Verifies:
1. All 4,096 dir01 digraphs at n=4 (SP=2223): zero cross-arcs between singletons and {1, D2, K3, C3->}
   and zero C3-> outgoing arcs to non-K2 blocks.
2. All 59,049 oriented dir01 digraphs at n=5 (0 2-cycles): SP=2100 splits into 1+D2+D2 (1020 = 60*17)
   and C3+D2 (1080 = 40*27) with zero singleton arcs, zero C3 out-arcs, and zero mutual pair attacks on C3.
3. Exact n=4 D2+D2 cross-pattern census: 17/256 valid, 100% oriented (0 2-cycles), 100% sink-necessary, 0 apex collisions.
4. Exact n=5 C3+D2 oriented cross-pattern census: 27/729 = 3^3 exact characterization.
5. Minimal K2 boundary examples (bidirected-allowed vs oriented):
   - n=3 K2 + singleton: exactly 6/16 cross-arc patterns preserve SP (singleton isolation fails at K2).
   - n=5 C3 + K2 with outgoing arc 0->3 (and 0->3, 1->4): preserves SP (C3 sink condition fails at K2).
6. Witness positive checks (3/3) and boundary checks (5/5).
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIT_PATH = os.path.join(ROOT, "witnesses", "oriented_witnesses.json")


def fail(msg):
    raise RuntimeError(msg)


def check(cond, msg):
    if not cond:
        fail(msg)


def all_partitions(items):
    if len(items) == 1:
        yield (tuple(items),)
        return
    first = items[0]
    for smaller in all_partitions(items[1:]):
        for idx, subset in enumerate(smaller):
            yield smaller[:idx] + ((first,) + subset,) + smaller[idx + 1:]
        yield ((first,),) + smaller


PARTS = {n: list(all_partitions(list(range(n)))) for n in range(3, 7)}


def sgn(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)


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


def all_sp(n, W):
    parts = PARTS[n]
    utils = [part_utils(n, W, p) for p in parts]
    sps = []
    for i, up in enumerate(utils):
        ok = True
        for j, uq in enumerate(utils):
            if i != j and sum(cmp_u(up[v], uq[v]) for v in range(n)) <= 0:
                ok = False
                break
        if ok:
            sps.append(parts[i])
    return sps


def is_sp(n, W, pi):
    up = part_utils(n, W, pi)
    pc = tuple(sorted(tuple(sorted(b)) for b in pi))
    for q in PARTS[n]:
        if tuple(sorted(tuple(sorted(b)) for b in q)) == pc:
            continue
        uq = part_utils(n, W, q)
        if sum(cmp_u(up[v], uq[v]) for v in range(n)) <= 0:
            return False
    return True


def matrix_from_arcs(n, arcs):
    W = [[0] * n for _ in range(n)]
    for u, v in arcs:
        W[u][v] = 1
    return W


def main():
    overall = True

    # 1. All 4,096 dir01 digraphs at n=4
    n4_sp = 0
    for bits in range(4096):
        W = [[0] * 4 for _ in range(4)]
        idx = 0
        for i in range(4):
            for j in range(4):
                if i != j:
                    W[i][j] = (bits >> idx) & 1
                    idx += 1
        sps = all_sp(4, W)
        if not sps:
            continue
        check(len(sps) == 1, "Multiple SP partitions at n=4")
        n4_sp += 1
        pi = sps[0]
        non_k2 = [x for b in pi if not (len(b) == 2 and W[b[0]][b[1]] == 1 and W[b[1]][b[0]] == 1) for x in b]
        for b in pi:
            if len(b) == 1:
                s = b[0]
                check(all(W[s][v] == 0 and W[v][s] == 0 for v in non_k2 if v != s), "n=4 singleton cross-arc to non-K2")
            elif len(b) == 3 and sum(W[x][y] for x in b for y in b if x != y) == 3:
                check(all(W[x][v] == 0 for x in b for v in non_k2 if v not in b), "n=4 C3 out-arc to non-K2")
    check(n4_sp == 2223, f"n4_sp={n4_sp} != 2223")

    # 2. All 59,049 oriented digraphs at n=5
    pairs10 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    ori5_d2d2_1 = 0
    ori5_c3d2 = 0
    for code in range(59049):
        W = [[0] * 5 for _ in range(5)]
        c = code
        for u, v in pairs10:
            st = c % 3
            c //= 3
            if st == 1:
                W[u][v] = 1
            elif st == 2:
                W[v][u] = 1
        sps = all_sp(5, W)
        if not sps:
            continue
        check(len(sps) == 1, "Multiple SP at n=5")
        pi = sps[0]
        lens = sorted(len(b) for b in pi)
        if lens == [1, 2, 2]:
            ori5_d2d2_1 += 1
            s = [b[0] for b in pi if len(b) == 1][0]
            check(all(W[s][v] == 0 and W[v][s] == 0 for v in range(5)), "n=5 singleton not isolated")
        elif lens == [2, 3]:
            ori5_c3d2 += 1
            c3 = [b for b in pi if len(b) == 3][0]
            d2 = [b for b in pi if len(b) == 2][0]
            check(all(W[x][v] == 0 for x in c3 for v in d2), "n=5 C3 out-arc")
            check(all(not (W[d2[0]][x] and W[d2[1]][x]) for x in c3), "n=5 mutual attack on C3")
        else:
            fail(f"Unexpected oriented n=5 lens {lens}")
    check(ori5_d2d2_1 == 1020 and ori5_c3d2 == 1080, f"Unexpected ori5 counts {ori5_d2d2_1}, {ori5_c3d2}")

    # 3. Exact n=4 D2+D2 cross-pattern check (17/256)
    cross_d2 = [(i, j) for i in range(4) for j in range(4) if i != j and (i, j) not in [(0, 1), (1, 0), (2, 3), (3, 2)]]
    d2d2_cnt = 0
    for b in range(256):
        W = [[0] * 4 for _ in range(4)]
        W[0][1] = W[2][3] = 1
        for k, (u, v) in enumerate(cross_d2):
            W[u][v] = (b >> k) & 1
        if is_sp(4, W, ((0, 1), (2, 3))):
            d2d2_cnt += 1
            check(all(not (W[u][v] and W[v][u]) for u in range(4) for v in range(u + 1, 4)), "2-cycle in D2+D2")
            out1 = sum(W[1][v] for v in range(4))
            out3 = sum(W[3][v] for v in range(4))
            check(out1 == 0 or out3 == 0, "Sink necessity failed in D2+D2")
            check(not (W[0][2] and W[1][2]) and not (W[2][0] and W[3][0]), "Apex collision in D2+D2")
    check(d2d2_cnt == 17, f"d2d2_cnt={d2d2_cnt} != 17")

    # 4. Exact n=5 C3+D2 oriented cross-pattern check (27/729)
    pairs5 = [(i, j) for i in (0, 1, 2) for j in (3, 4)]
    c3d2_cnt = 0
    for code in range(729):
        W = [[0] * 5 for _ in range(5)]
        W[0][1] = W[1][2] = W[2][0] = 1
        W[3][4] = 1
        c = code
        for u, v in pairs5:
            st = c % 3
            c //= 3
            if st == 1:
                W[u][v] = 1
            elif st == 2:
                W[v][u] = 1
        if is_sp(5, W, ((0, 1, 2), (3, 4))):
            c3d2_cnt += 1
            check(all(W[x][v] == 0 for x in (0, 1, 2) for v in (3, 4)), "C3 out-arc in 729")
            check(all(not (W[3][x] and W[4][x]) for x in (0, 1, 2)), "Mutual pair attack in 729")
    check(c3d2_cnt == 27, f"c3d2_cnt={c3d2_cnt} != 27")

    # 5. Minimal K2 boundary examples (bidirected-allowed vs oriented)
    k2_1_arcs = [(0, 2), (1, 2), (2, 0), (2, 1)]
    k2_1_valid = []
    for b in range(16):
        W = [[0] * 3 for _ in range(3)]
        W[0][1] = W[1][0] = 1
        present = []
        for k, (u, v) in enumerate(k2_1_arcs):
            if (b >> k) & 1:
                W[u][v] = 1
                present.append([u, v])
        if is_sp(3, W, ((0, 1), (2,))):
            k2_1_valid.append(sorted(present))

    with open(WIT_PATH, "r", encoding="utf-8") as f:
        wit = json.load(f)
    expected_k2_1 = sorted([sorted(p) for p in wit["k2_singleton_n3_valid_patterns"]])
    check(len(k2_1_valid) == 6 and sorted(k2_1_valid) == expected_k2_1, f"K2+1 pattern mismatch: {k2_1_valid}")

    # n=5 C3 + K2 with outgoing arc 0->3 (and 0->3, 1->4)
    c3k2_ex = wit["k2_c3_exit_n5_0_to_3"]
    W_c3k2 = matrix_from_arcs(c3k2_ex["n"], c3k2_ex["arcs"])
    check(is_sp(5, W_c3k2, tuple(tuple(b) for b in c3k2_ex["pi"])), "n=5 C3+K2 with 0->3 failed")
    W_c3k2_two = matrix_from_arcs(5, c3k2_ex["arcs"] + [[1, 4]])
    check(is_sp(5, W_c3k2_two, ((0, 1, 2), (3, 4))), "n=5 C3+K2 with 0->3, 1->4 failed")

    # 6. Witnesses: positive checks (3/3) and boundary checks (5/5)
    pos_ok = 0
    for key in ("positive_n6_d2_3", "positive_n5_c3_d2", "positive_n6_c3_k3"):
        item = wit[key]
        W = matrix_from_arcs(item["n"], item["arcs"])
        pi = tuple(tuple(b) for b in item["pi"])
        check(is_sp(item["n"], W, pi), f"Positive check {key} failed")
        pos_ok += 1

    bnd_ok = 0
    base6 = wit["positive_n6_d2_3"]
    W_b1 = matrix_from_arcs(6, base6["arcs"] + [[5, 2]])
    if not is_sp(6, W_b1, ((0, 1), (2, 3), (4, 5))):
        bnd_ok += 1
    W_b2 = matrix_from_arcs(6, base6["arcs"] + [[2, 4], [4, 2]])
    if not is_sp(6, W_b2, ((0, 1), (2, 3), (4, 5))):
        bnd_ok += 1
    W_b3 = matrix_from_arcs(6, base6["arcs"] + [[5, 0]])
    if not is_sp(6, W_b3, ((0, 1), (2, 3), (4, 5))):
        bnd_ok += 1
    W_b4 = matrix_from_arcs(6, base6["arcs"] + [[0, 2]])
    if not is_sp(6, W_b4, ((0, 1), (2, 3), (4, 5))):
        bnd_ok += 1
    base_c3k3 = wit["positive_n6_c3_k3"]
    W_b5 = matrix_from_arcs(6, base_c3k3["arcs"] + [[0, 3]])
    if not is_sp(6, W_b5, ((0, 1, 2), (3, 4, 5))):
        bnd_ok += 1
    check(pos_ok == 3 and bnd_ok == 5, f"Checks failed: pos={pos_ok}, bnd={bnd_ok}")

    if not overall:
        sys.exit(1)

    print(
        f"DIR01_ORI_VERIFIED n4_sp={n4_sp}/4096 ori5_122={ori5_d2d2_1} "
        f"ori5_c32={ori5_c3d2} d2d2_n4={d2d2_cnt}/256 c3d2_n5={c3d2_cnt}/729 "
        f"k2_singleton_n3={len(k2_1_valid)}/16 k2_c3_exit_n5=2/2 "
        f"positive_checks={pos_ok}/3 boundary_checks={bnd_ok}/5"
    )


if __name__ == "__main__":
    main()
