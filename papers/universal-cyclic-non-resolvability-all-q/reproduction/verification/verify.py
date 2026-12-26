from itertools import combinations


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def verify_cyclic_non_resolvability():
    # Verify for q = 3..25 that q + q^2 * (q - 1) // 2 is never 0 mod q^2:
    # Write 2 * (q + q^2*(q-1)/2) = 2q + q^2*(q-1) != 0 mod 2*q^2 (no division needed!)
    checked = 0
    for q in range(3, 26):
        q2 = q * q
        rhs_doubled = 2 * q + q2 * (q - 1)
        require(rhs_doubled % (2 * q2) != 0, f"Cyclic telescoping check failed at q={q}")
        checked += 1
    return checked


def verify_z25():
    sub5 = {5, 10, 15, 20}
    all_blocks_0 = []
    seen = set()
    masks = []
    resolvable_count = 0

    for b1, b2, b3, b4 in combinations(range(1, 25), 4):
        B = (0, b1, b2, b3, b4)
        diffs = set()
        ok = True
        for i in range(5):
            for j in range(i + 1, 5):
                d1 = (B[i] - B[j]) % 25
                d2 = (B[j] - B[i]) % 25
                if d1 in diffs or d2 in diffs:
                    ok = False
                    break
                diffs.add(d1)
                diffs.add(d2)
            if not ok:
                break
        if ok:
            M_B = set(range(1, 25)) - diffs
            if M_B == sub5:
                resolvable_count += 1
            m0 = 0
            for x in B:
                m0 |= (1 << x)
            all_blocks_0.append(m0)
            for shift in range(25):
                Bs = frozenset((x + shift) % 25 for x in B)
                if Bs not in seen:
                    seen.add(Bs)
                    m = 0
                    for x in Bs:
                        m |= (1 << x)
                    masks.append(m)

    require(len(all_blocks_0) == 300, f"Expected 300 Z/25Z blocks with 0, got {len(all_blocks_0)}")
    require(len(masks) == 1500, f"Expected 1500 total Z/25Z blocks, got {len(masks)}")
    require(resolvable_count == 0, f"Expected 0 resolvable Z/25Z blocks, got {resolvable_count}")

    by_lsb = [[] for _ in range(25)]
    for m in masks:
        lsb = (m & -m).bit_length() - 1
        by_lsb[lsb].append(m)

    full = (1 << 25) - 1
    parts = 0
    for m0 in all_blocks_0:
        rem1 = full ^ m0
        l1 = (rem1 & -rem1).bit_length() - 1
        for m1 in by_lsb[l1]:
            if m1 & m0:
                continue
            rem2 = rem1 ^ m1
            l2 = (rem2 & -rem2).bit_length() - 1
            for m2 in by_lsb[l2]:
                if m2 & (m0 | m1):
                    continue
                rem3 = rem2 ^ m2
                l3 = (rem3 & -rem3).bit_length() - 1
                for m3 in by_lsb[l3]:
                    if m3 & (m0 | m1 | m2):
                        continue
                    rem4 = rem3 ^ m3
                    l4 = (rem4 & -rem4).bit_length() - 1
                    if rem4 in by_lsb[l4]:
                        parts += 1

    ordered_partitions = parts * 120
    require(ordered_partitions == 8640000, f"Expected 8640000 Z/25Z partitions, got {ordered_partitions}")
    return {
        "blocks_with_0": len(all_blocks_0),
        "total_blocks": len(masks),
        "resolvable_blocks": resolvable_count,
        "unordered_0_in_B0": parts,
        "ordered_partitions": ordered_partitions,
    }


def verify_z5_sq():
    pts = [(x, y) for x in range(5) for y in range(5)]
    pt_idx = {p: i for i, p in enumerate(pts)}

    all_blocks_0 = []
    seen = set()
    masks = []
    non_sub_M = 0

    for b1, b2, b3, b4 in combinations(pts[1:], 4):
        B = ((0, 0), b1, b2, b3, b4)
        diffs = set()
        ok = True
        for i in range(5):
            for j in range(i + 1, 5):
                d1 = ((B[i][0] - B[j][0]) % 5, (B[i][1] - B[j][1]) % 5)
                d2 = ((B[j][0] - B[i][0]) % 5, (B[j][1] - B[i][1]) % 5)
                if d1 in diffs or d2 in diffs:
                    ok = False
                    break
                diffs.add(d1)
                diffs.add(d2)
            if not ok:
                break
        if ok:
            M_B = frozenset(pts[1:]) - diffs
            sub = M_B | {(0, 0)}
            is_sub = all(((a[0] + b[0]) % 5, (a[1] + b[1]) % 5) in sub for a in sub for b in sub)
            if not is_sub:
                non_sub_M += 1
            m0 = 0
            for p in B:
                m0 |= (1 << pt_idx[p])
            all_blocks_0.append(m0)
            for sx in range(5):
                for sy in range(5):
                    Bs = frozenset(((p[0] + sx) % 5, (p[1] + sy) % 5) for p in B)
                    if Bs not in seen:
                        seen.add(Bs)
                        m = 0
                        for p in Bs:
                            m |= (1 << pt_idx[p])
                        masks.append(m)

    require(len(all_blocks_0) == 120, f"Expected 120 (Z/5Z)^2 blocks with 0, got {len(all_blocks_0)}")
    require(len(masks) == 600, f"Expected 600 total (Z/5Z)^2 blocks, got {len(masks)}")
    require(non_sub_M == 0, f"Expected 0 non-subgroup M_B in (Z/5Z)^2, got {non_sub_M}")

    by_lsb = [[] for _ in range(25)]
    for m in masks:
        lsb = (m & -m).bit_length() - 1
        by_lsb[lsb].append(m)

    full = (1 << 25) - 1
    parts = 0
    for m0 in all_blocks_0:
        rem1 = full ^ m0
        l1 = (rem1 & -rem1).bit_length() - 1
        for m1 in by_lsb[l1]:
            if m1 & m0:
                continue
            rem2 = rem1 ^ m1
            l2 = (rem2 & -rem2).bit_length() - 1
            for m2 in by_lsb[l2]:
                if m2 & (m0 | m1):
                    continue
                rem3 = rem2 ^ m2
                l3 = (rem3 & -rem3).bit_length() - 1
                for m3 in by_lsb[l3]:
                    if m3 & (m0 | m1 | m2):
                        continue
                    rem4 = rem3 ^ m3
                    l4 = (rem4 & -rem4).bit_length() - 1
                    if rem4 in by_lsb[l4]:
                        parts += 1

    ordered_partitions = parts * 120
    require(ordered_partitions == 1454400, f"Expected 1454400 (Z/5Z)^2 partitions, got {ordered_partitions}")
    return {
        "blocks_with_0": len(all_blocks_0),
        "total_blocks": len(masks),
        "non_subgroup_M_B": non_sub_M,
        "unordered_0_in_B0": parts,
        "ordered_partitions": ordered_partitions,
    }


def main():
    cyc_checked = verify_cyclic_non_resolvability()
    z25 = verify_z25()
    z5sq = verify_z5_sq()

    print(
        f"ORDER25_ACFU_PASS cyc={cyc_checked} z25_blk={z25['total_blocks']} "
        f"z25_res={z25['resolvable_blocks']} z25_part={z25['ordered_partitions']} "
        f"z5sq_blk={z5sq['total_blocks']} z5sq_nonsub={z5sq['non_subgroup_M_B']} "
        f"z5sq_part={z5sq['ordered_partitions']}"
    )


if __name__ == "__main__":
    main()
