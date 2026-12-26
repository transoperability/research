#!/usr/bin/env python3
"""Pure-integer, read-only verifier for 1/4-ACFU resolvability across all 14 groups of order 16.

CLI:
  python3 -I -S -B -W error verification/verify_order16_acfu.py
  python3 -I -S -B -W error verification/verify_order16_acfu.py --negative 1   # corrupt one group product
  python3 -I -S -B -W error verification/verify_order16_acfu.py --negative 2   # corrupt expected Q16 count
"""

import sys
from itertools import combinations


def mod(a, m):
    return divmod(a, m)[1]


def make_groups_16():
    groups = {}
    groups["Z16"] = (
        list(range(16)),
        lambda a, b: mod(a + b, 16),
        lambda a: mod(-a, 16),
        0,
    )
    e82 = [(x, y) for x in range(8) for y in range(2)]
    groups["Z8xZ2"] = (
        e82,
        lambda a, b: (mod(a[0] + b[0], 8), mod(a[1] + b[1], 2)),
        lambda a: (mod(-a[0], 8), mod(-a[1], 2)),
        (0, 0),
    )
    e44 = [(x, y) for x in range(4) for y in range(4)]
    groups["Z4xZ4"] = (
        e44,
        lambda a, b: (mod(a[0] + b[0], 4), mod(a[1] + b[1], 4)),
        lambda a: (mod(-a[0], 4), mod(-a[1], 4)),
        (0, 0),
    )
    e422 = [(x, y, z) for x in range(4) for y in range(2) for z in range(2)]
    groups["Z4xZ2xZ2"] = (
        e422,
        lambda a, b: (mod(a[0] + b[0], 4), mod(a[1] + b[1], 2), mod(a[2] + b[2], 2)),
        lambda a: (mod(-a[0], 4), a[1], a[2]),
        (0, 0, 0),
    )
    e24 = [(x, y, z, w) for x in range(2) for y in range(2) for z in range(2) for w in range(2)]
    groups["Z2^4"] = (
        e24,
        lambda a, b: tuple(mod(a[i] + b[i], 2) for i in range(4)),
        lambda a: a,
        (0, 0, 0, 0),
    )

    def make_sd_8_2(k):
        elems = [(i, j) for i in range(8) for j in range(2)]

        def mul(a, b):
            i1, j1 = a
            i2, j2 = b
            mult = k if j1 == 1 else 1
            return (mod(i1 + mult * i2, 8), mod(j1 + j2, 2))

        def inv(a):
            i1, j1 = a
            if j1 == 0:
                return (mod(-i1, 8), 0)
            return (mod(-k * i1, 8), 1)

        return (elems, mul, inv, (0, 0))

    groups["D16"] = make_sd_8_2(7)
    groups["SD16"] = make_sd_8_2(3)
    groups["M16"] = make_sd_8_2(5)

    def mul_q16(a, b):
        i1, j1 = a
        i2, j2 = b
        if j1 == 0:
            return (mod(i1 + i2, 8), j2)
        carry = 4 if j2 == 1 else 0
        return (mod(i1 - i2 + carry, 8), 1 - j2)

    def inv_q16(a):
        i1, j1 = a
        if j1 == 0:
            return (mod(-i1, 8), 0)
        return (mod(i1 + 4, 8), 1)

    groups["Q16"] = ([(i, j) for i in range(8) for j in range(2)], mul_q16, inv_q16, (0, 0))

    d8c2 = [(i, j, c) for i in range(4) for j in range(2) for c in range(2)]

    def mul_d8c2(a, b):
        i1, j1, c1 = a
        i2, j2, c2 = b
        sign = -1 if j1 == 1 else 1
        return (mod(i1 + sign * i2, 4), mod(j1 + j2, 2), mod(c1 + c2, 2))

    def inv_d8c2(a):
        i1, j1, c1 = a
        if j1 == 0:
            return (mod(-i1, 4), 0, c1)
        return (i1, 1, c1)

    groups["D8xC2"] = (d8c2, mul_d8c2, inv_d8c2, (0, 0, 0))

    q8c2 = [(i, j, c) for i in range(4) for j in range(2) for c in range(2)]

    def mul_q8c2(a, b):
        i1, j1, c1 = a
        i2, j2, c2 = b
        if j1 == 0:
            return (mod(i1 + i2, 4), j2, mod(c1 + c2, 2))
        carry = 2 if j2 == 1 else 0
        return (mod(i1 - i2 + carry, 4), 1 - j2, mod(c1 + c2, 2))

    def inv_q8c2(a):
        i1, j1, c1 = a
        if j1 == 0:
            return (mod(-i1, 4), 0, c1)
        return (mod(i1 + 2, 4), 1, c1)

    groups["Q8xC2"] = (q8c2, mul_q8c2, inv_q8c2, (0, 0, 0))

    z4sd = [(i, j) for i in range(4) for j in range(4)]

    def mul_z4sd(a, b):
        i1, j1 = a
        i2, j2 = b
        sign = -1 if mod(j1, 2) == 1 else 1
        return (mod(i1 + sign * i2, 4), mod(j1 + j2, 4))

    def inv_z4sd(a):
        i1, j1 = a
        jinv = mod(-j1, 4)
        sign = -1 if mod(jinv, 2) == 1 else 1
        return (mod(-sign * i1, 4), jinv)

    groups["Z4rtimesZ4"] = (z4sd, mul_z4sd, inv_z4sd, (0, 0))

    g16_3 = [(i, j, k) for i in range(4) for j in range(2) for k in range(2)]

    def mul_g16_3(x, y):
        i1, j1, k1 = x
        i2, j2, k2 = y
        if k1 == 0:
            return (mod(i1 + i2, 4), mod(j1 + j2, 2), k2)
        return (mod(i1 + i2, 4), mod(j1 + j2 + i2, 2), mod(k1 + k2, 2))

    def inv_g16_3(x):
        i1, j1, k1 = x
        if k1 == 0:
            return (mod(-i1, 4), j1, 0)
        return (mod(-i1, 4), mod(j1 + i1, 2), 1)

    groups["(Z4xZ2)rtimesZ2"] = (g16_3, mul_g16_3, inv_g16_3, (0, 0, 0))

    g16_13 = [(i, j, k) for i in range(4) for j in range(2) for k in range(2)]

    def mul_g16_13(x, y):
        i1, j1, k1 = x
        i2, j2, k2 = y
        k_sum = k1 + k2
        carry = 2 if k_sum >= 2 else 0
        k_new = mod(k_sum, 2)
        sign = -1 if j1 == 1 else 1
        i_new = mod(i1 + sign * i2 + carry, 4)
        j_new = mod(j1 + j2, 2)
        return (i_new, j_new, k_new)

    def inv_g16_13(x):
        for y in g16_13:
            if mul_g16_13(x, y) == (0, 0, 0):
                return y
        return (0, 0, 0)

    groups["D8oC4"] = (g16_13, mul_g16_13, inv_g16_13, (0, 0, 0))
    return groups


def elem_order(a, mul, e):
    cur = e
    k = 0
    while True:
        cur = mul(cur, a)
        k += 1
        if cur == e:
            return k


def check_array_acfu(elems, mul, inv, blocks):
    block_of = {}
    for c_idx, blk in enumerate(blocks):
        for b in blk:
            block_of[b] = c_idx
    n = len(elems)
    arr = []
    for x in elems:
        ix = inv(x)
        arr.append([block_of[mul(s, ix)] for s in elems])
    for r in range(n):
        for c in range(4):
            if arr[r].count(c) != 4:
                return 0
    for s in range(n):
        col = [arr[r][s] for r in range(n)]
        for c in range(4):
            if col.count(c) != 4:
                return 0
    for r1 in range(n):
        for r2 in range(r1 + 1, n):
            for c in range(4):
                if sum(1 for s in range(n) if arr[r1][s] == c and arr[r2][s] == c) > 1:
                    return 0
    for s1 in range(n):
        for s2 in range(s1 + 1, n):
            for c in range(4):
                if sum(1 for r in range(n) if arr[r][s1] == c and arr[r][s2] == c) > 1:
                    return 0
    return 1


EXPECTED_INV_ABELIAN = {
    "Z2^4": (15, True),
    "D8xC2": (11, False),
    "D16": (9, False),
    "Z4xZ2xZ2": (7, True),
    "(Z4xZ2)rtimesZ2": (7, False),
    "D8oC4": (7, False),
    "SD16": (5, False),
    "Z8xZ2": (3, True),
    "Z4rtimesZ4": (3, False),
    "Z4xZ4": (3, True),
    "M16": (3, False),
    "Q8xC2": (3, False),
    "Z16": (1, True),
    "Q16": (1, False),
}

EXPECTED_Q16_OMITTED = {
    (False, ((1, 0), (4, 0), (7, 0))): 128,
    (False, ((3, 0), (4, 0), (5, 0))): 128,
    (True, ((0, 1), (4, 0), (4, 1))): 64,
    (True, ((1, 1), (4, 0), (5, 1))): 64,
    (True, ((2, 1), (4, 0), (6, 1))): 64,
    (True, ((3, 1), (4, 0), (7, 1))): 64,
}


def verify_all(neg_mode=0):
    groups = make_groups_16()
    if neg_mode == 1:
        elems, mul, inv, e = groups["Z16"]
        groups["Z16"] = (elems, lambda a, b: 1 if (a == 1 and b == 1) else mul(a, b), inv, e)

    signatures = set()
    results = {}
    all_ok = 1
    q16_omitted_counts = {}
    q16_primal_dual_mismatch = 0

    for name, (elems, mul, inv, e) in groups.items():
        # Verify group axioms
        axioms_ok = 1
        if len(elems) != 16 or len(set(elems)) != 16:
            axioms_ok = 0
        for a in elems:
            if mul(a, e) != a or mul(e, a) != a or mul(a, inv(a)) != e or mul(inv(a), a) != e:
                axioms_ok = 0
            for b in elems:
                if mul(a, b) not in elems:
                    axioms_ok = 0
                for c in elems:
                    if mul(mul(a, b), c) != mul(a, mul(b, c)):
                        axioms_ok = 0
        if axioms_ok == 0:
            all_ok = 0

        is_abelian = all(mul(a, b) == mul(b, a) for a in elems for b in elems)
        center = [a for a in elems if all(mul(a, b) == mul(b, a) for b in elems)]
        orders = {}
        for a in elems:
            k = elem_order(a, mul, e)
            orders[k] = orders.get(k, 0) + 1
        max_center_order = max(elem_order(a, mul, e) for a in center)
        squares = set(mul(a, a) for a in elems)
        sig = (len(center), max_center_order, len(squares), tuple(sorted(orders.items())))
        signatures.add(sig)

        invs = [x for x in elems if x != e and mul(x, x) == e]
        exp_inv, exp_ab = EXPECTED_INV_ABELIAN[name]
        if len(invs) != exp_inv or is_abelian != exp_ab:
            all_ok = 0

        sidon = []
        block_miss_l = {}
        block_miss_r = {}
        left_right_eq = 1
        for comb in combinations(elems, 4):
            ldiffs = set()
            rdiffs = set()
            for a in comb:
                ia = inv(a)
                for b in comb:
                    if a != b:
                        ldiffs.add(mul(ia, b))
                        rdiffs.add(mul(a, inv(b)))
            if len(ldiffs) == 12:
                if len(rdiffs) != 12:
                    left_right_eq = 0
                fs = frozenset(comb)
                sidon.append(fs)
                block_miss_l[fs] = frozenset(elems) - {e} - ldiffs
                block_miss_r[fs] = frozenset(elems) - {e} - rdiffs
            elif len(rdiffs) == 12:
                left_right_eq = 0

        if left_right_eq == 0:
            all_ok = 0

        miss_k4 = {}
        miss_sub = {}
        for ms in set(block_miss_l.values()) | set(block_miss_r.values()):
            sub = ms | {e}
            miss_sub[ms] = 1 if all(mul(a, b) in sub for a in sub for b in sub) else 0
            m_list = list(ms)
            miss_k4[ms] = 1 if all(mul(y1, inv(y2)) in ms for y1 in m_list for y2 in m_list if y1 != y2) else 0
            if miss_k4[ms] != miss_sub[ms]:
                all_ok = 0

        if name == "Q16":
            for fs in sidon:
                ms_l = block_miss_l[fs]
                ms_r = block_miss_r[fs]
                if miss_sub[ms_l] != miss_sub[ms_r]:
                    q16_primal_dual_mismatch += 1
                key = (bool(miss_sub[ms_l]), tuple(sorted(ms_l)))
                q16_omitted_counts[key] = q16_omitted_counts.get(key, 0) + 1

        total_parts = 0
        k4_layer_counts = {}
        witness_4k4 = None
        witness_hybrid = None
        if sidon:
            b0_list = [b for b in sidon if e in b]
            by_min = {x: [b for b in sidon if min(b) == x] for x in elems}
            all_set = set(sidon)
            for b0 in b0_list:
                rem1 = set(elems) - b0
                m1 = min(rem1)
                for b1 in by_min[m1]:
                    if b1 & b0:
                        continue
                    rem2 = rem1 - b1
                    m2 = min(rem2)
                    for b2 in by_min[m2]:
                        if not (b2 <= rem2):
                            continue
                        b3 = frozenset(rem2 - b2)
                        if b3 in all_set:
                            total_parts += 24
                            k4_cnt = sum(miss_k4[block_miss_l[b]] for b in (b0, b1, b2, b3))
                            k4_layer_counts[k4_cnt] = k4_layer_counts.get(k4_cnt, 0) + 24
                            if witness_4k4 is None and k4_cnt == 4:
                                witness_4k4 = [sorted(b) for b in (b0, b1, b2, b3)]
                            if witness_hybrid is None and k4_cnt == 2:
                                witness_hybrid = [sorted(b) for b in (b0, b1, b2, b3)]

        w_ok = 1
        if witness_4k4 is not None and check_array_acfu(elems, mul, inv, witness_4k4) == 0:
            w_ok = 0
        if witness_hybrid is not None and check_array_acfu(elems, mul, inv, witness_hybrid) == 0:
            w_ok = 0
        if w_ok == 0:
            all_ok = 0

        results[name] = {
            "axioms_ok": axioms_ok,
            "abelian": is_abelian,
            "involutions": len(invs),
            "center_size": len(center),
            "sidon4_blocks": len(sidon),
            "missing_sets": len(set(block_miss_l.values())),
            "ordered_partitions": total_parts,
            "k4_layer_distribution": k4_layer_counts,
            "left_right_equiv": left_right_eq,
            "witness_ok": w_ok,
        }

    exp_q16_parts = 657409 if neg_mode == 2 else 657408
    expected_ok = (
        len(signatures) == 14
        and q16_primal_dual_mismatch == 0
        and q16_omitted_counts == EXPECTED_Q16_OMITTED
        and results["Z16"]["sidon4_blocks"] == 192
        and results["Z16"]["ordered_partitions"] == 9216
        and results["Z16"]["k4_layer_distribution"] == {0: 9216}
        and results["Z4xZ4"]["sidon4_blocks"] == 64
        and results["Z4xZ4"]["ordered_partitions"] == 6144
        and results["Z4xZ4"]["k4_layer_distribution"] == {4: 6144}
        and results["M16"]["sidon4_blocks"] == 64
        and results["M16"]["ordered_partitions"] == 3072
        and results["M16"]["k4_layer_distribution"] == {4: 3072}
        and results["Q8xC2"]["sidon4_blocks"] == 128
        and results["Q8xC2"]["ordered_partitions"] == 43008
        and results["Q8xC2"]["k4_layer_distribution"] == {4: 43008}
        and results["Q16"]["sidon4_blocks"] == 512
        and results["Q16"]["ordered_partitions"] == exp_q16_parts
        and results["Q16"]["k4_layer_distribution"] == {0: 208896, 2: 393216, 4: 55296}
        and sum(results[g]["sidon4_blocks"] for g in (
            "Z8xZ2", "Z4xZ2xZ2", "Z2^4", "D16", "SD16",
            "D8xC2", "Z4rtimesZ4", "(Z4xZ2)rtimesZ2", "D8oC4"
        )) == 0
    )

    final_ok = 1 if (all_ok == 1 and expected_ok) else 0
    if final_ok == 1:
        print(
            "ORDER16_ACFU_PASS unique_sigs=14 inv_abelian=14/14 "
            "q16_omitted=128+128+64x4 q16_primal_dual_mismatch=0 "
            "z16_parts=9216 z4x4_parts=6144 m16_parts=3072 q8c2_parts=43008 "
            "q16_parts=657408 hybrid=393216"
        )
    else:
        print("ORDER16_ACFU_FAIL")
        raise SystemExit(1)


def main():
    if len(sys.argv) == 1:
        verify_all(0)
    elif len(sys.argv) == 3 and sys.argv[1] == "--negative" and sys.argv[2] in ("1", "2"):
        verify_all(int(sys.argv[2]))
    else:
        sys.stderr.write("usage: verify_order16_acfu.py [--negative 1|2]\n")
        raise SystemExit(2)


if __name__ == "__main__":
    main()
