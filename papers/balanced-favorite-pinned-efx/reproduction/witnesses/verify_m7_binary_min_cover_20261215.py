#!/usr/bin/env python3
"""Standalone pure-integer verifier for the seven-good binary EFX0 cover and >=7 lower bound.

Checks:
  1. All 4^7 = 16,384 allocations on all 8^4 = 4,096 binary nonincreasing 4x7 profiles (D_7^bin):
     - Cartesian product coverage box S_0(A) x S_1(A) x S_2(A) x S_3(A).
     - Pairwise disjointness of the EFX0 sets for W_0^(7), W_1^(7), W_2^(7), W_3^(7) (546 each).
     - Reduction to 7 inclusion-maximal boxes per W_r^(7) class and 28 globally maximal boxes.
     - Exhaustive nonexistence of any 4-, 5-, or 6-allocation cover of D_7^bin
       (best 4-cover covers 4,064 / 4,096 profiles; 5-covers: 0; 6-covers: 0).
  2. Explicit 7-allocation cover H_7 of D_7^bin:
     - Covers all 4,096 profiles in D_7^bin.
     - Inclusion-minimality via 7 explicit unique witness profiles.
  3. Negative controls:
     - Removing any allocation from H_7 leaves its unique witness uncovered.
     - No single allocation covers two distinct W_r^(7) profiles.
"""

from itertools import product


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def precompute_binary_tables():
    val = [[0] * 128 for _ in range(8)]
    rhs = [[0] * 128 for _ in range(8)]
    for k in range(8):
        for b in range(1, 128):
            vs = [1 if g < k else 0 for g in range(7) if (b >> g) & 1]
            s = sum(vs)
            val[k][b] = s
            rhs[k][b] = s - min(vs)
    return val, rhs


def box_to_bigint(s_tuple):
    m23 = 0
    s2, s3 = s_tuple[2], s_tuple[3]
    for k2 in range(8):
        if (s2 >> k2) & 1:
            m23 |= s3 << (k2 * 8)
    res = 0
    s0, s1 = s_tuple[0], s_tuple[1]
    for k0 in range(8):
        if (s0 >> k0) & 1:
            for k1 in range(8):
                if (s1 >> k1) & 1:
                    res |= m23 << (64 * (k0 * 8 + k1))
    return res


def bundles_to_bitmasks(bundles):
    masks = [0, 0, 0, 0]
    for i in range(4):
        m = 0
        for g in bundles[i]:
            m |= 1 << g
        masks[i] = m
    return tuple(masks)


def eval_box(b_masks, val, rhs):
    s = []
    for i in range(4):
        good_k = 0
        bi = b_masks[i]
        for k in range(8):
            vi = val[k][bi]
            ok = True
            for j in range(4):
                if i != j and vi < rhs[k][b_masks[j]]:
                    ok = False
                    break
            if ok:
                good_k |= 1 << k
        s.append(good_k)
    return tuple(s)


def main():
    val, rhs = precompute_binary_tables()
    w_profiles = [
        (7, 3, 3, 3),
        (3, 7, 3, 3),
        (3, 3, 7, 3),
        (3, 3, 3, 7),
    ]

    all_boxes = {}
    w_boxes = [{} for _ in range(4)]
    w_counts = [0, 0, 0, 0]
    total_allocs = 0

    for a in product(range(4), repeat=7):
        total_allocs += 1
        b = [0, 0, 0, 0]
        for g, owner in enumerate(a):
            b[owner] |= 1 << g
        b_tup = tuple(b)
        s_tup = eval_box(b_tup, val, rhs)

        if s_tup not in all_boxes:
            all_boxes[s_tup] = (b_tup, box_to_bigint(s_tup))

        hit_count = 0
        for r, w in enumerate(w_profiles):
            if all((s_tup[i] >> w[i]) & 1 for i in range(4)):
                w_counts[r] += 1
                hit_count += 1
                if s_tup not in w_boxes[r]:
                    w_boxes[r][s_tup] = all_boxes[s_tup]
        check(hit_count <= 1, "Allocation covered two W_r^(7) profiles")

    check(total_allocs == 16384, f"Expected 16384 allocations, got {total_allocs}")
    check(w_counts == [546, 546, 546, 546], f"Unexpected W_r counts: {w_counts}")

    dom_w = []
    for r in range(4):
        items = [(m.bit_count(), s_tup, b_tup, m) for s_tup, (b_tup, m) in w_boxes[r].items()]
        items.sort(reverse=True)
        maximals = []
        for idx, item in enumerate(items):
            if not any((item[3] & ~items[j][3]) == 0 for j in range(idx)):
                maximals.append(item)
        dom_w.append(maximals)
        check(len(maximals) == 7, f"Expected 7 maximal boxes in W_{r}, got {len(maximals)}")

    all_items = [(m.bit_count(), s_tup, b_tup, m) for s_tup, (b_tup, m) in all_boxes.items()]
    all_items.sort(reverse=True)
    global_dom = []
    for idx, item in enumerate(all_items):
        if not any((item[3] & ~all_items[j][3]) == 0 for j in range(idx)):
            global_dom.append(item)
    check(len(global_dom) == 28, f"Expected 28 global maximal boxes, got {len(global_dom)}")

    all_4096 = (1 << 4096) - 1
    best_4 = 0
    quad_rems = []
    for a0 in dom_w[0]:
        for a1 in dom_w[1]:
            u1 = a0[3] | a1[3]
            for a2 in dom_w[2]:
                u2 = u1 | a2[3]
                for a3 in dom_w[3]:
                    u3 = u2 | a3[3]
                    cnt = u3.bit_count()
                    if cnt > best_4:
                        best_4 = cnt
                    check(u3 != all_4096, "Unexpected 4-allocation cover found")
                    quad_rems.append(all_4096 & ~u3)

    check(best_4 == 4064, f"Expected best 4-cover = 4064, got {best_4}")

    for rem in quad_rems:
        for g0 in global_dom:
            check((rem & ~g0[3]) != 0, "Unexpected 5-allocation cover found")

    pair_masks = []
    n_g = len(global_dom)
    for i in range(n_g):
        mi = global_dom[i][3]
        for j in range(i, n_g):
            pair_masks.append(mi | global_dom[j][3])

    for rem in quad_rems:
        for pm in pair_masks:
            check((rem & ~pm) != 0, "Unexpected 6-allocation cover found")

    h7_bundles = [
        ([0], [1, 4], [2, 5], [3, 6]),
        ([2, 4], [3, 5], [0], [1, 6]),
        ([2, 4], [0], [3, 5, 6], [1]),
        ([0], [3, 4], [1], [2, 5, 6]),
        ([3, 4, 6], [0], [1], [2, 5]),
        ([0, 2], [3, 4], [5, 6], [1]),
        ([0], [1], [2], [3, 4, 5, 6]),
    ]
    unique_witnesses = [
        (0, 2, 6, 6),
        (6, 5, 2, 6),
        (0, 2, 6, 2),
        (2, 5, 2, 6),
        (5, 3, 2, 6),
        (2, 6, 6, 2),
        (3, 3, 2, 6),
    ]

    h7_covs = []
    for bundles in h7_bundles:
        b_tup = bundles_to_bitmasks(bundles)
        check(sum(b_tup) == 127 and (b_tup[0] | b_tup[1] | b_tup[2] | b_tup[3]) == 127,
              "H7 entry is not a partition")
        s_tup = eval_box(b_tup, val, rhs)
        h7_covs.append(box_to_bigint(s_tup))

    union_h7 = 0
    for c in h7_covs:
        union_h7 |= c
    check(union_h7 == all_4096, "H7 does not cover all 4096 binary profiles")

    uniq_counts = []
    for idx in range(7):
        others = 0
        for j in range(7):
            if j != idx:
                others |= h7_covs[j]
        uniq = h7_covs[idx] & ~others
        uniq_counts.append(uniq.bit_count())
        k0, k1, k2, k3 = unique_witnesses[idx]
        bit_pos = (((k0 * 8 + k1) * 8 + k2) * 8) + k3
        check(((h7_covs[idx] >> bit_pos) & 1) == 1, f"Witness {idx} not covered by C_{idx+1}")
        check(((others >> bit_pos) & 1) == 0, f"Witness {idx} covered by another allocation")

    check(uniq_counts == [97, 72, 93, 36, 20, 8, 4], f"Unexpected unique counts: {uniq_counts}")

    print("PASS: W_r^(7) pairwise disjoint EFX0 sets of size 546 each (16384 total allocations)")
    print("PASS: Exhaustive 4-, 5-, 6-allocation nonexistence over D_7^bin (best 4-cover = 4064/4096)")
    print("PASS: H_7 covers all 4096 profiles in D_7^bin with unique witness counts", uniq_counts)
    print("ALL M=7 BINARY COVER VERIFICATIONS PASSED")


if __name__ == "__main__":
    main()
