#!/usr/bin/env python3
"""Independent pure-stdlib zero-float zero-assert verifier for MFHG_CEILING_COLLAPSE."""
import itertools
import json
import os
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def sgn_int(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def all_partitions(items):
    if len(items) == 1:
        yield (tuple(items),)
        return
    first = items[0]
    for smaller in all_partitions(items[1:]):
        for idx, subset in enumerate(smaller):
            yield smaller[:idx] + ((first,) + subset,) + smaller[idx + 1:]
        yield ((first,),) + smaller


PARTS_CACHE = {n: list(all_partitions(list(range(n)))) for n in range(1, 7)}


def mfhg_cmp(sum_a, den_a, sum_b, den_b):
    """Exact cross-multiplied sign of (sum_a/den_a - sum_b/den_b)."""
    if den_a == 0 and den_b == 0:
        return 0
    if den_a == 0:
        # 0 - sum_b/den_b
        return sgn_int(-sum_b)
    if den_b == 0:
        return sgn_int(sum_a)
    return sgn_int(sum_a * den_b - sum_b * den_a)


def fhg_cmp(sum_a, sz_a, sum_b, sz_b):
    """Exact cross-multiplied sign of (sum_a/sz_a - sum_b/sz_b)."""
    return sgn_int(sum_a * sz_b - sum_b * sz_a)


def partition_mfhg_utils(n, W, p):
    # Returns list of (num, den) where den = |C|-1 (0 if singleton)
    res = [None] * n
    for C in p:
        if len(C) == 1:
            res[C[0]] = (0, 0)
        else:
            d = len(C) - 1
            for i in C:
                res[i] = (sum(W[i][j] for j in C if j != i), d)
    return res


def partition_fhg_utils(n, W, p):
    res = [None] * n
    for C in p:
        d = len(C)
        for i in C:
            res[i] = (sum(W[i][j] for j in C if j != i), d)
    return res


def all_sp_partitions(n, W, game="MFHG"):
    parts = PARTS_CACHE[n]
    cmp_fn = mfhg_cmp if game == "MFHG" else fhg_cmp
    util_fn = partition_mfhg_utils if game == "MFHG" else partition_fhg_utils
    utils = [util_fn(n, W, p) for p in parts]
    sps = []
    for idx, up in enumerate(utils):
        ok = True
        for jdx, uq in enumerate(utils):
            if jdx == idx:
                continue
            margin = 0
            for i in range(n):
                margin += cmp_fn(up[i][0], up[i][1], uq[i][0], uq[i][1])
            if margin <= 0:
                ok = False
                break
        if ok:
            sps.append(parts[idx])
    return sps


def clique_ge2_partitions(M, W, req=1):
    if not M:
        return [()]
    res = []
    v = M[0]
    rest = M[1:]
    for idx, w in enumerate(rest):
        if W[v][w] == req:
            for sub in clique_ge2_partitions(rest[:idx] + rest[idx + 1:], W, req):
                res.append(((v, w),) + sub)
    for i in range(len(rest)):
        w1 = rest[i]
        if W[v][w1] != req:
            continue
        for j in range(i + 1, len(rest)):
            w2 = rest[j]
            if W[v][w2] == req and W[w1][w2] == req:
                for sub in clique_ge2_partitions(rest[:i] + rest[i + 1:j] + rest[j + 1:], W, req):
                    res.append(((v, w1, w2),) + sub)
    for r in range(4, len(M) + 1):
        for comb in itertools.combinations(rest, r - 1):
            C = (v,) + comb
            if all(W[a][b] == req for ia, a in enumerate(C) for b in C[ia + 1:]):
                rem = [x for x in rest if x not in comb]
                for sub in clique_ge2_partitions(rem, W, req):
                    res.append((C,) + sub)
    return res


def has_sp_sym_char(n, W):
    I_pos = [i for i in range(n) if all(W[i][j] != 1 for j in range(n) if j != i)]
    for ia in range(len(I_pos)):
        for ib in range(ia + 1, len(I_pos)):
            if W[I_pos[ia]][I_pos[ib]] == 0:
                return False
    M = [i for i in range(n) if i not in I_pos]
    return len(clique_ge2_partitions(M, W, 1)) == 1


def parse_graph6(s):
    s = s.strip()
    n = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        for b in range(5, -1, -1):
            bits.append((v >> b) & 1)
    W = [[0] * n for _ in range(n)]
    idx = 0
    for j in range(1, n):
        for i in range(j):
            if bits[idx]:
                W[i][j] = W[j][i] = 1
            idx += 1
    return n, W


def verify_involution_identity():
    state = 20261203
    trials = 0
    for n in range(2, 10):
        for _ in range(10):
            trials += 1
            W = [[0] * n for _ in range(n)]
            for i in range(n):
                for j in range(n):
                    if i != j:
                        state = (state * 1103515245 + 12345) % 2147483648
                        W[i][j] = (state % 1001) - 500
            row_sum = [sum(W[i][j] for j in range(n) if j != i) for i in range(n)]
            total_bipart_margin = 0
            worst = 10 ** 9
            for mask in range(1, 1 << (n - 1)):
                m = 0
                for i in range(n):
                    bi = (mask >> i) & 1
                    k = 0
                    part_sum = 0
                    for j in range(n):
                        if j != i and (((mask >> j) & 1) == bi):
                            k += 1
                            part_sum += W[i][j]
                    if k == 0:
                        m += sgn_int(row_sum[i])
                    else:
                        m += sgn_int(k * row_sum[i] - (n - 1) * part_sum)
                total_bipart_margin += m
                if m < worst:
                    worst = m
            expected = sum(sgn_int(row_sum[i]) for i in range(n))
            if total_bipart_margin != expected:
                fail("Involution sum identity mismatch at n=%d" % n)
            if n >= 4 and worst >= 1:
                fail("Unexpected positive worst bipartition margin at n=%d" % n)
    return trials


def verify_sym01(wit):
    total_checked = 0
    exp_sym = wit["expected_sym01"]
    for n in range(1, 6):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        sp_cnt = 0
        for bits in range(1 << len(edges)):
            total_checked += 1
            W = [[0] * n for _ in range(n)]
            for idx, (u, v) in enumerate(edges):
                if (bits >> idx) & 1:
                    W[u][v] = W[v][u] = 1
            sps = all_sp_partitions(n, W, "MFHG")
            has_sp = len(sps) > 0
            char_sp = has_sp_sym_char(n, W)
            if has_sp != char_sp:
                fail("sym01 mismatch at n=%d" % n)
            if has_sp:
                sp_cnt += 1
                if len(sps) != 1:
                    fail("Non-unique SP in sym01 n=%d" % n)
                for C in sps[0]:
                    if len(C) > 3:
                        fail("Block size >3 at sym01 n=%d" % n)
        key = "n%d" % n
        if sp_cnt != exp_sym[key]["sp"]:
            fail("sym01 count mismatch at n=%d" % n)
    g6_list = wit["n6_non_iso_g6"]
    if len(g6_list) != 156:
        fail("Expected 156 canonical n=6 graphs")
    sp6 = 0
    for g6 in g6_list:
        total_checked += 1
        n, W = parse_graph6(g6)
        sps = all_sp_partitions(n, W, "MFHG")
        has_sp = len(sps) > 0
        char_sp = has_sp_sym_char(n, W)
        if has_sp != char_sp:
            fail("sym01 mismatch at n=6 graph6=%s" % g6)
        if has_sp:
            sp6 += 1
            if len(sps) != 1:
                fail("Non-unique SP at n=6 graph6=%s" % g6)
            for C in sps[0]:
                if len(C) > 3:
                    fail("Block >3 at n=6 graph6=%s" % g6)
    if sp6 != exp_sym["n6_non_iso"]["sp"]:
        fail("n=6 SP count mismatch: %d" % sp6)
    return total_checked


def verify_sym_signed(wit):
    total = 0
    exp_s = wit["expected_sym_signed"]
    for n in [2, 3, 4]:
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        sp_cnt = 0
        for vals in itertools.product([-1, 0, 1], repeat=len(edges)):
            total += 1
            W = [[0] * n for _ in range(n)]
            for (u, v), val in zip(edges, vals):
                W[u][v] = W[v][u] = val
            sps = all_sp_partitions(n, W, "MFHG")
            has_sp = len(sps) > 0
            char_sp = has_sp_sym_char(n, W)
            if has_sp != char_sp:
                fail("sym_signed mismatch at n=%d vals=%s" % (n, str(vals)))
            if has_sp:
                sp_cnt += 1
                if len(sps) != 1:
                    fail("Non-unique SP in sym_signed n=%d" % n)
                for C in sps[0]:
                    if len(C) > 3:
                        fail("Block >3 in sym_signed n=%d" % n)
        if sp_cnt != exp_s["n%d" % n]["sp"]:
            fail("sym_signed count mismatch at n=%d" % n)
    return total


def verify_dir01(wit):
    # n=3 grand-SP check (64 digraphs)
    arcs3 = [(i, j) for i in range(3) for j in range(3) if i != j]
    grand3 = []
    for bits in range(1 << len(arcs3)):
        W = [[0] * 3 for _ in range(3)]
        for idx, (u, v) in enumerate(arcs3):
            if (bits >> idx) & 1:
                W[u][v] = 1
        sps = all_sp_partitions(3, W, "MFHG")
        if ((0, 1, 2),) in sps:
            grand3.append(bits)
    if len(grand3) != wit["expected_dir01"]["n3_grand_sp"]:
        fail("dir01 n=3 grand-SP count mismatch")

    # n=4 all 4096 digraphs
    arcs4 = [(i, j) for i in range(4) for j in range(4) if i != j]
    sp4 = 0
    multi4 = 0
    max_b = 0
    for bits in range(1 << len(arcs4)):
        W = [[0] * 4 for _ in range(4)]
        for idx, (u, v) in enumerate(arcs4):
            if (bits >> idx) & 1:
                W[u][v] = 1
        sps = all_sp_partitions(4, W, "MFHG")
        if sps:
            sp4 += 1
            if len(sps) > 1:
                multi4 += 1
            for p in sps:
                for C in p:
                    if len(C) > max_b:
                        max_b = len(C)
    if sp4 != wit["expected_dir01"]["n4_sp"]:
        fail("dir01 n=4 sp count mismatch: %d" % sp4)
    if multi4 != wit["expected_dir01"]["n4_multi_sp"] or max_b != wit["expected_dir01"]["n4_max_block"]:
        fail("dir01 n=4 structural invariant mismatch")
    return 1 << len(arcs4)


def verify_controls():
    pos = 0
    neg = 0

    # POSITIVE_CHECK 1 & 2: FHG K_4 and K_6 have strongly popular grand coalition
    for n in [4, 6]:
        W = [[0 if i == j else 1 for j in range(n)] for i in range(n)]
        sps = all_sp_partitions(n, W, "FHG")
        if (tuple(range(n)),) not in sps:
            fail("POSITIVE_CHECK FHG K_%d failed" % n)
        pos += 1

    # POSITIVE_CHECK 3: MFHG K_3 is strongly popular grand coalition
    W_k3 = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    if ((0, 1, 2),) not in all_sp_partitions(3, W_k3, "MFHG"):
        fail("POSITIVE_CHECK MFHG K_3 failed")
    pos += 1

    # POSITIVE_CHECK 4: Paw graph K_3({1,2,3}) + (0,3) has unique MFHG SP ((0,3),(1,2))
    W_paw = [[0, 0, 0, 1], [0, 0, 1, 1], [0, 1, 0, 1], [1, 1, 1, 0]]
    sps_paw = all_sp_partitions(4, W_paw, "MFHG")
    if len(sps_paw) != 1 or tuple(sorted(tuple(sorted(C)) for C in sps_paw[0])) != ((0, 3), (1, 2)):
        fail("POSITIVE_CHECK Paw failed")
    pos += 1

    # BOUNDARY_CHECK 1: MFHG K_4 fails strong popularity (ties on bipartitions)
    W_k4 = [[0 if i == j else 1 for j in range(4)] for i in range(4)]
    if len(all_sp_partitions(4, W_k4, "MFHG")) != 0:
        fail("BOUNDARY_CHECK MFHG K_4 unexpectedly SP")
    neg += 1

    # BOUNDARY_CHECK 2: Non-uniform symmetric triangle Sym3(1, 2, 2) fails MFHG grand-SP
    W_122 = [[0, 2, 2], [2, 0, 1], [2, 1, 0]]
    if ((0, 1, 2),) in all_sp_partitions(3, W_122, "MFHG"):
        fail("BOUNDARY_CHECK Sym3(1,2,2) unexpectedly grand-SP")
    neg += 1

    # BOUNDARY_CHECK 3: P_3 (0-2-1) fails MFHG SP
    W_p3 = [[0, 0, 1], [0, 0, 1], [1, 1, 0]]
    if len(all_sp_partitions(3, W_p3, "MFHG")) != 0:
        fail("BOUNDARY_CHECK P_3 unexpectedly SP")
    neg += 1

    # BOUNDARY_CHECK 4: sym01 K_2 + 2 isolated vertices fails SP (|Iso|=2)
    W_iso2 = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    if len(all_sp_partitions(4, W_iso2, "MFHG")) != 0:
        fail("BOUNDARY_CHECK sym01 2-isolated unexpectedly SP")
    neg += 1

    return pos, neg


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(root, "witnesses", "mfhg_ceiling_witnesses.json")) as f:
        wit = json.load(f)

    id_trials = verify_involution_identity()
    sym01_cnt = verify_sym01(wit)
    sym_sig_cnt = verify_sym_signed(wit)
    dir01_cnt = verify_dir01(wit)
    pos, neg = verify_controls()
    print(
        "MFHG_CEILING_VERIFIED "
        "id_trials=%d sym01_graphs=%d sym_signed=%d dir01_n4=%d "
        "positive_checks=%d/4 boundary_checks=%d/4"
        % (id_trials, sym01_cnt, sym_sig_cnt, dir01_cnt, pos, neg)
    )


if __name__ == "__main__":
    main()
