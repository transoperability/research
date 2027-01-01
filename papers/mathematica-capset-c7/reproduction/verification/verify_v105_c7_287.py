import sys
from itertools import combinations, product


def build_hill_cap():
    supports = (
        (0, 1, 4), (0, 1, 5), (0, 2, 3), (0, 2, 5), (0, 3, 4),
        (1, 2, 3), (1, 2, 4), (1, 3, 5), (2, 4, 5), (3, 4, 5),
    )
    cap = []
    for sup in supports:
        for signs in product((1, 2), repeat=3):
            vec = [0, 0, 0, 0, 0, 0]
            for idx, val in zip(sup, signs):
                vec[idx] = val
            cap.append(tuple(vec))
    for signs in product((1, 2), repeat=6):
        prod = 1
        for val in signs:
            prod = (prod * val) % 3
        if prod == 2:
            cap.append(signs)
    if len(cap) != 112 or len(set(cap)) != 112:
        sys.stderr.write("Hill cap size mismatch\n")
        sys.exit(1)
    return cap


def find_d45(cap):
    d45 = []
    for vec in product((0, 1, 2), repeat=6):
        if not any(vec):
            continue
        for entry in vec:
            if entry != 0:
                if entry == 1:
                    counts = [0, 0, 0]
                    for pt in cap:
                        dot = sum(a * b for a, b in zip(vec, pt)) % 3
                        counts[dot] += 1
                    if sorted(counts) == [22, 45, 45]:
                        d45.append(vec)
                break
    if len(d45) != 56:
        sys.stderr.write("D45 count mismatch\n")
        sys.exit(1)
    return d45


def max_t_for_pattern(u_tot, v_tot, m1, m2, cap_6d):
    best = -1000000000
    for u0 in range(46):
        for u1 in range(46):
            u2 = u_tot - u0 - u1
            if u2 < 0 or u2 > 45:
                continue
            u = (u0, u1, u2)
            for v0 in range(46):
                for v1 in range(46):
                    v2 = v_tot - v0 - v1
                    if v2 < 0 or v2 > 45:
                        continue
                    v = (v0, v1, v2)
                    ok = True
                    for i in range(3):
                        for j in range(3):
                            rem = (i + j) % 3
                            if rem == 1 and u[i] + v[j] > cap_6d - m2:
                                ok = False
                                break
                            if rem == 2 and u[i] + v[j] > cap_6d - m1:
                                ok = False
                                break
                        if not ok:
                            break
                    if ok:
                        p0 = u[0] * v[0] + u[1] * v[2] + u[2] * v[1]
                        val = 3 * p0 - u_tot * v_tot
                        if val > best:
                            best = val
    return best


def main():
    cap = build_hill_cap()
    d45 = find_d45(cap)

    # 1. Exhaustive classification of all C(112, 2) = 6216 two-point deletions
    antipodal_count = 0
    non_antipodal_count = 0
    antipodal_sig = ((44, 44, 22), 45), ((45, 45, 20), 11)
    non_antipodal_sig = (
        ((44, 44, 22), 18),
        ((45, 43, 22), 18),
        ((45, 44, 21), 18),
        ((45, 45, 20), 2),
    )

    for p1, p2 in combinations(cap, 2):
        pat_counts = {}
        for d in d45:
            d1 = sum(a * b for a, b in zip(d, p1)) % 3
            d2 = sum(a * b for a, b in zip(d, p2)) % 3
            c1 = 45 - (1 if d1 == 1 else 0) - (1 if d2 == 1 else 0)
            c2 = 45 - (1 if d1 == 2 else 0) - (1 if d2 == 2 else 0)
            c0 = 22 - (1 if d1 == 0 else 0) - (1 if d2 == 0 else 0)
            key = (max(c1, c2), min(c1, c2), c0)
            pat_counts[key] = pat_counts.get(key, 0) + 1
        sig = tuple(sorted(pat_counts.items()))
        is_anti = all((a + b) % 3 == 0 for a, b in zip(p1, p2))
        if is_anti:
            if sig != antipodal_sig:
                sys.stderr.write(f"Unexpected antipodal signature: {sig}\n")
                sys.exit(1)
            antipodal_count += 1
        else:
            if sig != non_antipodal_sig:
                sys.stderr.write(f"Unexpected non-antipodal signature: {sig}\n")
                sys.exit(1)
            non_antipodal_count += 1

    if antipodal_count != 56 or non_antipodal_count != 6160:
        sys.stderr.write("Pair counts mismatch\n")
        sys.exit(1)

    # 2. Exact slice-sum maxima for (U=67, V=111) across all patterns & orientations
    t_45_45_20 = max_t_for_pattern(67, 111, 45, 45, 112)
    t_45_44_21 = max_t_for_pattern(67, 111, 45, 44, 112)
    t_44_45_21 = max_t_for_pattern(67, 111, 44, 45, 112)
    t_44_44_22 = max_t_for_pattern(67, 111, 44, 44, 112)
    t_45_43_22 = max_t_for_pattern(67, 111, 45, 43, 112)
    t_43_45_22 = max_t_for_pattern(67, 111, 43, 45, 112)

    if (
        t_45_45_20 != 420
        or t_45_44_21 != 453
        or t_44_45_21 != 453
        or t_44_44_22 != 459
        or t_45_43_22 != 492
        or t_43_45_22 != 492
    ):
        sys.stderr.write("Slice maxima mismatch\n")
        sys.exit(1)

    sum_anti = 11 * t_45_45_20 + 45 * t_44_44_22
    sum_non_anti = 2 * t_45_45_20 + 18 * t_45_44_21 + 18 * t_44_44_22 + 18 * t_45_43_22
    rhs_num = 108 * 67 * 111 - 729 * 134
    if rhs_num % 27 != 0:
        sys.stderr.write("Divisibility check failed\n")
        sys.exit(1)
    required_sum = rhs_num // 27

    if sum_anti != 25275 or sum_non_anti != 26112 or required_sum != 26130:
        sys.stderr.write("Sum values mismatch\n")
        sys.exit(1)
    if sum_anti >= required_sum or sum_non_anti >= required_sum:
        sys.stderr.write("Exclusion inequality failed\n")
        sys.exit(1)

    # 3. Exact Fourier identity check on explicit subsets
    p1, p2 = cap[0], cap[1]
    mp = [m for m in cap if m != p1 and m != p2]
    u_test = cap[:5]
    v_test = cap[2:9]
    collinear = sum(
        1
        for m in mp
        for u in u_test
        for v in v_test
        if all((m[i] + u[i] + v[i]) % 3 == 0 for i in range(6))
    )
    k0 = sum(1 for u in u_test for v in v_test if all((u[i] + v[i]) % 3 == 0 for i in range(6)))
    k1 = sum(1 for u in u_test for v in v_test if all((p1[i] + u[i] + v[i]) % 3 == 0 for i in range(6)))
    k2 = sum(1 for u in u_test for v in v_test if all((p2[i] + u[i] + v[i]) % 3 == 0 for i in range(6)))
    sum_td = 0
    for d in d45:
        p0 = sum(1 for u in u_test for v in v_test if sum(d[i] * (u[i] + v[i]) for i in range(6)) % 3 == 0)
        sum_td += 3 * p0 - len(u_test) * len(v_test)
    if 27 * sum_td != 108 * len(u_test) * len(v_test) + 2916 * k0 - 729 * (k1 + k2) - 729 * collinear:
        sys.stderr.write("Fourier identity check failed\n")
        sys.exit(1)

    # 4. Negative controls:
    # (a) (110, 110, 68) is NOT excluded by the same uniform bound
    s_110_68 = (
        2 * max_t_for_pattern(68, 110, 45, 45, 112)
        + 18 * max_t_for_pattern(68, 110, 45, 44, 112)
        + 18 * max_t_for_pattern(68, 110, 44, 44, 112)
        + 18 * max_t_for_pattern(68, 110, 45, 43, 112)
    )
    req_110_68 = (108 * 68 * 110 - 729 * 136) // 27
    if s_110_68 < req_110_68:
        sys.stderr.write("Negative control 1 failed\n")
        sys.exit(1)

    # (b) Relaxing c_6 from 112 to 113 breaks the exclusion of (111, 110, 67)
    s_relaxed = (
        2 * max_t_for_pattern(67, 111, 45, 45, 113)
        + 18 * max_t_for_pattern(67, 111, 45, 44, 113)
        + 18 * max_t_for_pattern(67, 111, 44, 44, 113)
        + 18 * max_t_for_pattern(67, 111, 45, 43, 113)
    )
    if s_relaxed < required_sum:
        sys.stderr.write("Negative control 2 failed\n")
        sys.exit(1)

    print(
        f"V105_C7_287_VERIFIED pairs={antipodal_count + non_antipodal_count} "
        f"antipodal={sum_anti}<{required_sum} non_antipodal={sum_non_anti}<{required_sum} "
        f"negative_controls=2"
    )


if __name__ == "__main__":
    main()
