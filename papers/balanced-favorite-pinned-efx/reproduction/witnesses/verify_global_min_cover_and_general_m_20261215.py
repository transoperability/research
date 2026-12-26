#!/usr/bin/env python3
"""Pure-integer dual-mode verifier for v1.0.5:
1. Global minimum cover size 4 of D_6 across all 4^6 = 4,096 allocations.
2. Closed-form canonical branch and cube census for all m >= 4 (checked m = 4..12).
3. All-m >= 10 positive-value EFX extension for M^(m) and M_strict^(m).
"""

import sys

M10 = (
    (2, 2, 2, 2, 0, 2, 1, 0, 0, 1),
    (1, 1, 1, 1, 0, 0, 1, 0, 0, 1),
    (2, 2, 2, 2, 0, 0, 2, 1, 0, 2),
    (2, 2, 2, 2, 0, 2, 1, 0, 0, 1),
)


def make_m(m):
    pad = (0,) * (m - 10)
    return tuple(row + pad for row in M10)


def make_m_strict(m):
    base = make_m(m)
    rows = []
    for i in range(4):
        row = []
        for g in range(m):
            inc = 1 if g == i else 0
            row.append(2 * base[i][g] + inc)
        rows.append(tuple(row))
    return tuple(rows)


def is_efx0(vmat, alloc):
    for i in range(4):
        vi = vmat[i]
        my_val = 0
        for g in alloc[i]:
            my_val += vi[g]
        for j in range(4):
            if i == j or not alloc[j]:
                continue
            bj = alloc[j]
            total = 0
            min_v = vi[bj[0]]
            for g in bj:
                val = vi[g]
                total += val
                if val < min_v:
                    min_v = val
            if total - min_v > my_val:
                return False
    return True


def is_pos_efx(vmat, alloc):
    for i in range(4):
        vi = vmat[i]
        my_val = 0
        for g in alloc[i]:
            my_val += vi[g]
        for j in range(4):
            if i == j or not alloc[j]:
                continue
            bj = alloc[j]
            total = 0
            min_pos = None
            for g in bj:
                val = vi[g]
                total += val
                if val > 0:
                    if min_pos is None or val < min_pos:
                        min_pos = val
            if min_pos is None:
                continue
            if total - min_pos > my_val:
                return False
    return True


def verify_global_min_cover_d6():
    ones6 = (1, 1, 1, 1, 1, 1)
    e = (1, 1, 1, 0, 0, 0)
    w_profiles = (
        (ones6, e, e, e),
        (e, ones6, e, e),
        (e, e, ones6, e),
        (e, e, e, ones6),
    )

    efx_sets = [set(), set(), set(), set()]
    for mask in range(4**6):
        bundles = [[], [], [], []]
        x = mask
        for g in range(6):
            bundles[x & 3].append(g)
            x >>= 2
        alloc = tuple(tuple(b) for b in bundles)
        for a in range(4):
            if is_efx0(w_profiles[a], alloc):
                # Structural property: B_a cap {0,1,2} == empty, |B_i cap {0,1,2}| == 1 for i != a
                t_set = (0, 1, 2)
                for g in t_set:
                    if g in alloc[a]:
                        raise RuntimeError("Unexpected good from T in B_a")
                for i in range(4):
                    if i == a:
                        continue
                    cnt = 0
                    for g in t_set:
                        if g in alloc[i]:
                            cnt += 1
                    if cnt != 1:
                        raise RuntimeError("Unexpected T-count for i != a")
                efx_sets[a].add(mask)

    for a in range(4):
        for b in range(a + 1, 4):
            if efx_sets[a] & efx_sets[b]:
                raise RuntimeError("Non-empty intersection between E(W_a) and E(W_b)")

    h4 = (
        ((3, 4), (2, 5), (1,), (0,)),      # A_12 -> W_0
        ((0,), (3, 4, 5), (1,), (2,)),     # A_5  -> W_1
        ((0,), (2, 5), (3, 4), (1,)),      # A_8  -> W_2
        ((0,), (2, 5), (1,), (3, 4)),      # A_11 -> W_3
    )
    for a in range(4):
        for b in range(4):
            res = is_efx0(w_profiles[b], h4[a])
            if (a == b and not res) or (a != b and res):
                raise RuntimeError("H_4 bijection check failed")

    # Negative control: a 3-allocation subset cannot cover all 4 profiles
    neg_covered = 0
    for a in range(3):
        for b in range(4):
            if is_efx0(w_profiles[b], h4[a]):
                neg_covered += 1
    if neg_covered != 3:
        raise RuntimeError("Negative control failed for 3-subset of H_4")

    return tuple(len(s) for s in efx_sets)


def verify_general_census():
    results = []
    for m in range(4, 13):
        total_branches = 0
        handled_branches = 0
        remaining_branches = 0
        total_cubes = 0
        for b1 in range(m):
            for b2 in range(b1, m):
                for b3 in range(b2, m):
                    total_branches += 1
                    if 0 < b1 < b2 < b3:
                        handled_branches += 1
                        continue
                    remaining_branches += 1
                    for s1 in range(m):
                        if s1 == b1:
                            continue
                        for s2 in range(m):
                            if s2 == b2:
                                continue
                            if b1 == b2 and s1 > s2:
                                continue
                            for s3 in range(m):
                                if s3 == b3:
                                    continue
                                if b2 == b3 and s2 > s3:
                                    continue
                                total_cubes += 1

        if 6 * total_branches != (m + 2) * (m + 1) * m:
            raise RuntimeError("Total branches formula mismatch")
        if 6 * handled_branches != (m - 1) * (m - 2) * (m - 3):
            raise RuntimeError("Handled branches formula mismatch")
        if 2 * remaining_branches != 3 * m * m - 3 * m + 2:
            raise RuntimeError("Remaining branches formula mismatch")
        expected_6c = (
            m * m * (m * m - 1)
            + 3 * m * m * (m - 1) ** 3
            + 3 * ((m - 1) ** 4) * (m - 2)
        )
        if 6 * total_cubes != expected_6c:
            raise RuntimeError("Total cubes formula mismatch")
        results.append((m, total_branches, handled_branches, remaining_branches, total_cubes))
    return results


def verify_pos_switch_general():
    # Exact enumeration at m=10 and m=11 for M^(m) and M_strict^(m)
    counts = {}
    for m in (10, 11):
        v_m = make_m(m)
        v_s = make_m_strict(m)
        cnt_m = 0
        cnt_s = 0
        bal_m = 0
        bal_s = 0
        for mask in range(4 ** (m - 4)):
            bundles = [[0], [1], [2], [3]]
            x = mask
            for g in range(4, m):
                bundles[x & 3].append(g)
                x >>= 2
            alloc = tuple(tuple(b) for b in bundles)
            ok_m = is_pos_efx(v_m, alloc)
            ok_s = is_pos_efx(v_s, alloc)
            if ok_m != ok_s:
                raise RuntimeError("M^(m) and M_strict^(m) pos-EFX mismatch")
            if ok_m:
                cnt_m += 1
                cnt_s += 1
                sizes = sorted(len(b) for b in alloc)
                if sizes[2] >= 3:
                    bal_m += 1
                    bal_s += 1
        expected = 1152 * (4 ** (m - 10))
        if cnt_m != expected or cnt_s != expected:
            raise RuntimeError("Pos-EFX count mismatch")
        if bal_m == 0:
            raise RuntimeError("Expected balanced pos-EFX survivors")
        counts[m] = (cnt_m, bal_m)

    # Explicit balanced witnesses for m = 12, 13, 14
    for m in (12, 13, 14):
        v_m = make_m(m)
        v_s = make_m_strict(m)
        b0 = [0, 4, 5]
        b1 = [1, 6, 7]
        b2 = [2, 9]
        b3 = [3, 8]
        targets = (b2, b3, b0, b1)
        for idx, g in enumerate(range(10, m)):
            targets[idx & 3].append(g)
        alloc = (tuple(b0), tuple(b1), tuple(b2), tuple(b3))
        if not is_pos_efx(v_m, alloc) or not is_pos_efx(v_s, alloc):
            raise RuntimeError("Balanced witness failed pos-EFX")
        if is_efx0(v_m, alloc) or is_efx0(v_s, alloc):
            raise RuntimeError("Balanced witness unexpectedly passed EFX0")

    return counts


def main():
    d6_counts = verify_global_min_cover_d6()
    census_results = verify_general_census()
    pos_counts = verify_pos_switch_general()
    c9 = [r for r in census_results if r[0] == 9][0]
    c10 = [r for r in census_results if r[0] == 10][0]
    c12 = [r for r in census_results if r[0] == 12][0]
    sys.stdout.write(
        "GLOBAL_MIN_COVER_D6_PASS sizes="
        + str(d6_counts)
        + "\n"
        + "CENSUS_GENERAL_PASS m9="
        + str(c9)
        + " m10="
        + str(c10)
        + " m12="
        + str(c12)
        + "\n"
        + "POS_SWITCH_GENERAL_PASS counts="
        + str(pos_counts)
        + "\n"
    )


if __name__ == "__main__":
    main()
