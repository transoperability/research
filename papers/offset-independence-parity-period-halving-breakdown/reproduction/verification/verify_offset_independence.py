import sys


def is_even(n):
    return (n & 1) == 0


def half(n):
    return n >> 1


def divmod_pos(a, b):
    """Exact integer quotient and remainder for a >= 0, b > 0 using bit shifts."""
    q = 0
    r = a
    while r >= b:
        shift = 0
        scaled = b
        while (scaled << 1) <= r:
            scaled = scaled << 1
            shift += 1
        r -= scaled
        q += (1 << shift)
    return q, r


def is_divisible(a, b):
    if a < 0:
        a = -a
    _, rem = divmod_pos(a, b)
    return rem == 0


def expected_zero_slope(w, d):
    """Congruence locus for x = pd + 2: d == w+1 or 2w | (d + w - 2)."""
    if d == w + 1:
        return True
    return is_divisible(d + w - 2, w << 1)


def direct_colen_and_mu_a(p, d, w, a):
    """Direct pure-integer bitmask computation for S_{w,a}(p, d), x = p*d + a."""
    x = p * d + a
    m = x - d
    gens = [m]
    for j in range(-w, w + 1):
        gens.append(x + j)

    inf_val = 1000000000000
    dist = [inf_val] * m
    dist[0] = 0
    heap = [(0, 0)]

    def heap_push(item):
        heap.append(item)
        idx = len(heap) - 1
        while idx > 0:
            parent = (idx - 1) >> 1
            if heap[idx][0] < heap[parent][0]:
                heap[idx], heap[parent] = heap[parent], heap[idx]
                idx = parent
            else:
                break

    def heap_pop():
        top = heap[0]
        last = heap.pop()
        if heap:
            heap[0] = last
            idx = 0
            n = len(heap)
            while True:
                left = (idx << 1) + 1
                right = left + 1
                smallest = idx
                if left < n and heap[left][0] < heap[smallest][0]:
                    smallest = left
                if right < n and heap[right][0] < heap[smallest][0]:
                    smallest = right
                if smallest != idx:
                    heap[idx], heap[smallest] = heap[smallest], heap[idx]
                    idx = smallest
                else:
                    break
        return top

    while heap:
        val, rem = heap_pop()
        if val != dist[rem]:
            continue
        for g in gens:
            nv = val + g
            nr = rem + g
            while nr >= m:
                nr -= m
            if nv < dist[nr]:
                dist[nr] = nv
                heap_push((nv, nr))

    frob = 0
    for val in dist:
        if val - m > frob:
            frob = val - m

    s_mask = 0
    gaps_rev_mask = 0
    rem = 0
    for n in range(0, frob + 1):
        if n >= dist[rem]:
            s_mask |= (1 << n)
        else:
            gaps_rev_mask |= (1 << (frob - n))
        rem += 1
        if rem == m:
            rem = 0

    low_frob_mask = (1 << (frob + 1)) - 1
    s_colon_k_mask = 0
    y = 0
    shifted_k = gaps_rev_mask
    while y <= frob:
        if ((s_mask >> y) & 1) == 1:
            req = shifted_k & low_frob_mask
            if (req & s_mask) == req:
                s_colon_k_mask |= (1 << y)
        y += 1
        shifted_k <<= 1

    tr_mask = 0
    tmp = s_colon_k_mask
    while tmp != 0:
        lsb = tmp & -tmp
        shift_y = lsb.bit_length() - 1
        tr_mask |= (gaps_rev_mask << shift_y) & low_frob_mask
        tmp ^= lsb

    colen = (s_mask & (~tr_mask) & low_frob_mask).bit_count()

    full_limit = frob + m
    high_mask = ((1 << (full_limit + 1)) - 1) ^ low_frob_mask
    tr_full = tr_mask | high_mask
    not_minimal = 0
    full_mask = (1 << (full_limit + 1)) - 1
    for g in gens:
        not_minimal |= (tr_full << g)
    mu = (tr_full & (~not_minimal) & full_mask).bit_count()

    return colen, mu


def main():
    if sys.argv[1:] not in ([], ["--negative"]):
        print("usage: verify_offset_independence.py [--negative]", file=sys.stderr)
        sys.exit(2)
    negative = sys.argv[1:] == ["--negative"]
    cache = {}

    def get_direct(p, d, w, a):
        key = (p, d, w, a)
        if key not in cache:
            cache[key] = direct_colen_and_mu_a(p, d, w, a)
        return cache[key]

    def get_profile(w, d):
        period = d + w
        q = 2
        cols = []
        mus = []
        for r in range(period):
            c, mu = get_direct(q * period + r, d, w, 2)
            cols.append(c)
            mus.append(mu)
        zeros = []
        for i in range(period):
            if cols[i] == 0:
                zeros.append(i)
        if zeros:
            z0 = zeros[0]
            rot_c = cols[z0:] + cols[:z0]
            rot_m = mus[z0:] + mus[:z0]
        else:
            rot_c = cols
            rot_m = mus
        return period, zeros, rot_c, rot_m

    passed_gates = 0
    total_gates = 11

    # Gate 1: Offset independence for w=1, a in {1,2,3,4}, d=2..9
    g1_ok = 0
    g1_tot = 0
    for a in range(1, 5):
        for d in range(2, 10):
            period = d + 1
            c1, _ = get_direct(period, d, 1, a)
            c2, _ = get_direct(period + period, d, 1, a)
            slope = c2 - c1
            exp_zero = expected_zero_slope(1, d)
            if negative:
                exp_zero = not exp_zero
            g1_tot += 1
            if (slope == 0) == exp_zero:
                g1_ok += 1
    status = "PASS" if g1_ok == g1_tot else "FAIL"
    print("GATE 1 [w=1 offset independence a=1..4, d=2..9]: " + status + " (" + str(g1_ok) + "/" + str(g1_tot) + ")")
    if g1_ok == g1_tot:
        passed_gates += 1

    # Gate 2: Offset independence for w=2, a in {0,1,2,3,4}, d=3..10
    g2_ok = 0
    g2_tot = 0
    for a in range(0, 5):
        for d in range(3, 11):
            period = d + 2
            c1, _ = get_direct(period, d, 2, a)
            c2, _ = get_direct(period + period, d, 2, a)
            slope = c2 - c1
            exp_zero = expected_zero_slope(2, d)
            if negative:
                exp_zero = not exp_zero
            g2_tot += 1
            if (slope == 0) == exp_zero:
                g2_ok += 1
    status = "PASS" if g2_ok == g2_tot else "FAIL"
    print("GATE 2 [w=2 offset independence a=0..4, d=3..10]: " + status + " (" + str(g2_ok) + "/" + str(g2_tot) + ")")
    if g2_ok == g2_tot:
        passed_gates += 1

    # Gate 3: Offset independence for w=3, a in {0,1,2,3,4}, d=4..11
    g3_ok = 0
    g3_tot = 0
    for a in range(0, 5):
        for d in range(4, 12):
            period = d + 3
            c1, _ = get_direct(period, d, 3, a)
            c2, _ = get_direct(period + period, d, 3, a)
            slope = c2 - c1
            exp_zero = expected_zero_slope(3, d)
            if negative:
                exp_zero = not exp_zero
            g3_tot += 1
            if (slope == 0) == exp_zero:
                g3_ok += 1
    status = "PASS" if g3_ok == g3_tot else "FAIL"
    print("GATE 3 [w=3 offset independence a=0..4, d=4..11]: " + status + " (" + str(g3_ok) + "/" + str(g3_tot) + ")")
    if g3_ok == g3_tot:
        passed_gates += 1

    # Gate 4: Exceptional w=1, a=0 slope drop (slope=0 at d=2; slope=1 at odd d=3,5,7,9; slope=d at even d=4,6,8)
    g4_ok = 0
    g4_tot = 0
    for d in range(2, 10):
        period = d + 1
        c1, _ = get_direct(period, d, 1, 0)
        c2, _ = get_direct(period + period, d, 1, 0)
        slope = c2 - c1
        if d == 2:
            exp_s = 0
        elif is_even(d):
            exp_s = d
        else:
            exp_s = 1
        if negative:
            exp_s += 1
        g4_tot += 1
        if slope == exp_s:
            g4_ok += 1
    status = "PASS" if g4_ok == g4_tot else "FAIL"
    print("GATE 4 [w=1, a=0 exceptional slope law d=2..9]: " + status + " (" + str(g4_ok) + "/" + str(g4_tot) + ")")
    if g4_ok == g4_tot:
        passed_gates += 1

    # Gate 5: Even-w bounded branch period halving (T_h = T/2, 2 Gorenstein zeros)
    even_cases = [(2, 4), (2, 8), (4, 6), (4, 14)]
    g5_ok = 0
    g5_tot = len(even_cases)
    for w, d in even_cases:
        period, zeros, rot_c, rot_m = get_profile(w, d)
        th = half(period)
        halved = True
        for k in range(th):
            if rot_c[k] != rot_c[k + th] or rot_m[k] != rot_m[k + th]:
                halved = False
        ok = (len(zeros) == 2) and halved
        if negative:
            ok = not ok
        if ok:
            g5_ok += 1
    status = "PASS" if g5_ok == g5_tot else "FAIL"
    print("GATE 5 [even-w bounded branch period halving]: " + status + " (" + str(g5_ok) + "/" + str(g5_tot) + ")")
    if g5_ok == g5_tot:
        passed_gates += 1

    # Gate 6: Odd-w bounded branch full-period palindrome (1 Gorenstein zero, symmetric)
    odd_cases = [(3, 5), (3, 11), (5, 7)]
    g6_ok = 0
    g6_tot = len(odd_cases)
    for w, d in odd_cases:
        period, zeros, rot_c, rot_m = get_profile(w, d)
        pal = True
        for k in range(1, period):
            if rot_c[k] != rot_c[period - k] or rot_m[k] != rot_m[period - k]:
                pal = False
        ok = (len(zeros) == 1) and pal
        if negative:
            ok = not ok
        if ok:
            g6_ok += 1
    status = "PASS" if g6_ok == g6_tot else "FAIL"
    print("GATE 6 [odd-w bounded branch full-period palindrome]: " + status + " (" + str(g6_ok) + "/" + str(g6_tot) + ")")
    if g6_ok == g6_tot:
        passed_gates += 1

    # Gate 7: Initial linear slope colen(k) = ((d - w)/2) * k for 0 <= k <= m
    slope_cases = [(2, 4, 1), (2, 8, 2), (3, 5, 1), (3, 11, 2), (4, 6, 1), (4, 14, 2), (5, 7, 1)]
    g7_ok = 0
    g7_tot = len(slope_cases)
    for w, d, m_idx in slope_cases:
        _, _, rot_c, _ = get_profile(w, d)
        step = half(d - w)
        if negative:
            step += 1
        ok = True
        for k in range(m_idx + 1):
            if rot_c[k] != step * k:
                ok = False
        if ok:
            g7_ok += 1
    status = "PASS" if g7_ok == g7_tot else "FAIL"
    print("GATE 7 [initial linear slope (d-w)/2 * k for 0<=k<=m]: " + status + " (" + str(g7_ok) + "/" + str(g7_tot) + ")")
    if g7_ok == g7_tot:
        passed_gates += 1

    # Gate 8: m=1 flat mu = 2w+2 and refutation of mu <= 2w+3 at (w=3, d=11)
    m1_cases = [(2, 4), (3, 5), (4, 6), (5, 7)]
    g8_ok = 0
    g8_tot = len(m1_cases) + 1
    for w, d in m1_cases:
        period, _, _, rot_m = get_profile(w, d)
        target = (w << 1) + 2
        if negative:
            target += 1
        ok = True
        for k in range(period):
            if rot_m[k] != 1 and rot_m[k] != target:
                ok = False
        if ok:
            g8_ok += 1
    _, _, _, rot_m_3_11 = get_profile(3, 11)
    max_mu_3_11 = 0
    for val in rot_m_3_11:
        if val > max_mu_3_11:
            max_mu_3_11 = val
    refute_ok = (max_mu_3_11 == 14) and (max_mu_3_11 > 9)
    if negative:
        refute_ok = not refute_ok
    if refute_ok:
        g8_ok += 1
    status = "PASS" if g8_ok == g8_tot else "FAIL"
    print("GATE 8 [m=1 mu=2w+2 and mu=14>9 refutation at w=3,d=11]: " + status + " (" + str(g8_ok) + "/" + str(g8_tot) + ")")
    if g8_ok == g8_tot:
        passed_gates += 1


    # Gate 9: Extended bounded-branch cases (3,17), (4,22), (5,17)
    g9_ok = 0
    g9_tot = 3

    # (3, 17): T=20, 1 zero, palindrome, ramp 7k (0<=k<=3), max mu=14>9 at k=9,11, midpoint k=10 (colen=23, mu=9)
    p317, z317, rc317, rm317 = get_profile(3, 17)
    pal317 = True
    for k in range(1, p317):
        if rc317[k] != rc317[p317 - k] or rm317[k] != rm317[p317 - k]:
            pal317 = False
    ok317 = (
        p317 == 20
        and len(z317) == 1
        and pal317
        and rc317[:11] == [0, 7, 14, 21, 19, 11, 5, 4, 9, 22, 23]
        and rm317[9] == 14
        and rm317[11] == 14
        and rm317[10] == 9
    )
    if negative:
        ok317 = not ok317
    if ok317:
        g9_ok += 1

    # (4, 22): T=26, 2 zeros, half-period T_h=13, ramp 9k (0<=k<=3), max mu=15>11 at k=4,9
    p422, z422, rc422, rm422 = get_profile(4, 22)
    th422 = half(p422)
    halved422 = True
    for k in range(th422):
        if rc422[k] != rc422[k + th422] or rm422[k] != rm422[k + th422]:
            halved422 = False
    ok422 = (
        p422 == 26
        and len(z422) == 2
        and halved422
        and rc422[:13] == [0, 9, 18, 27, 23, 13, 5, 5, 13, 23, 27, 18, 9]
        and rm422[4] == 15
        and rm422[9] == 15
    )
    if negative:
        ok422 = not ok422
    if ok422:
        g9_ok += 1

    # (5, 17): T=22, 1 zero, palindrome, ramp 6k (0<=k<=2), midpoint k=11 has mu=22>13 and colen=23
    p517, z517, rc517, rm517 = get_profile(5, 17)
    pal517 = True
    for k in range(1, p517):
        if rc517[k] != rc517[p517 - k] or rm517[k] != rm517[p517 - k]:
            pal517 = False
    ok517 = (
        p517 == 22
        and len(z517) == 1
        and pal517
        and rc517[:3] == [0, 6, 12]
        and rc517[11] == 23
        and rm517[11] == 22
    )
    if negative:
        ok517 = not ok517
    if ok517:
        g9_ok += 1

    status = "PASS" if g9_ok == g9_tot else "FAIL"
    print("GATE 9 [extended bounded branches (3,17), (4,22), (5,17)]: " + status + " (" + str(g9_ok) + "/" + str(g9_tot) + ")")
    if g9_ok == g9_tot:
        passed_gates += 1


    # Gate 10: Exact Table 1 profiles, max(mu) bounds, (3,11) midpoint, and m=1 flat universal check
    exact_profiles = {
        (2, 4): ([0, 1, 1], [1, 6, 6], True),
        (2, 8): ([0, 3, 6, 6, 3], [1, 6, 5, 5, 6], True),
        (3, 5): ([0, 1, 1, 2, 1, 2, 1, 1], [1, 8, 8, 8, 8, 8, 8, 8], False),
        (3, 11): (
            [0, 4, 8, 6, 3, 3, 5, 15, 5, 3, 3, 6, 8, 4],
            [1, 8, 7, 8, 8, 8, 8, 14, 8, 8, 8, 8, 7, 8],
            False,
        ),
        (4, 6): ([0, 1, 1, 1, 1], [1, 10, 10, 10, 10], True),
        (4, 14): (
            [0, 5, 10, 7, 3, 3, 7, 10, 5],
            [1, 10, 9, 10, 10, 10, 10, 9, 10],
            True,
        ),
        (5, 7): (
            [0, 1, 1, 1, 1, 2, 1, 2, 1, 1, 1, 1],
            [1, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12],
            False,
        ),
    }
    g10_ok = 0
    g10_tot = len(exact_profiles) + 4 + 1 + len(m1_cases)

    # 10a: exact Table 1 profiles (7)
    for (w, d), (exp_c, exp_m, is_half) in exact_profiles.items():
        period, _, rc, rm = get_profile(w, d)
        if is_half:
            th = half(period)
            ok = (rc[:th] == exp_c and rc[th:] == exp_c and rm[:th] == exp_m and rm[th:] == exp_m)
        else:
            ok = (rc == exp_c and rm == exp_m)
        if negative:
            ok = not ok
        if ok:
            g10_ok += 1

    # 10b: exact max(mu) claims (4)
    max_mu_targets = [(4, 14, 10), (3, 17, 14), (4, 22, 15), (5, 17, 22)]
    for w, d, exp_max in max_mu_targets:
        _, _, _, rm = get_profile(w, d)
        mx = 0
        for val in rm:
            if val > mx:
                mx = val
        ok = (mx == exp_max)
        if negative:
            ok = not ok
        if ok:
            g10_ok += 1

    # 10c: (3,11) midpoint k=7 has colen=15 and mu=14 (1)
    _, _, rc311, rm311 = get_profile(3, 11)
    ok_mid = (rc311[7] == 15 and rm311[7] == 14)
    if negative:
        ok_mid = not ok_mid
    if ok_mid:
        g10_ok += 1

    # 10d: m=1 flat universal mu(k) == 2w+2 iff colen(k) > 0, and mu(k) == 1 iff colen(k) == 0 (4)
    for w, d in m1_cases:
        period, _, rc, rm = get_profile(w, d)
        target = (w << 1) + 2
        ok = True
        for k in range(period):
            if rc[k] == 0:
                if rm[k] != 1:
                    ok = False
            else:
                if rm[k] != target:
                    ok = False
        if negative:
            ok = not ok
        if ok:
            g10_ok += 1

    status = "PASS" if g10_ok == g10_tot else "FAIL"
    print("GATE 10 [exact Table 1 profiles, max(mu), (3,11) midpoint, m=1 universal]: " + status + " (" + str(g10_ok) + "/" + str(g10_tot) + ")")
    if g10_ok == g10_tot:
        passed_gates += 1

    # Gate 11: OQ3 (5,17) drop 12->8, Remark 1 max(mu) location exclusivity, and intro example (1,3,2,p=1,5)
    g11_ok = 0
    g11_tot = 4

    # 11a: (5,17) drop from colen(2)=12 to colen(3)=8
    ok_drop517 = (rc517[2] == 12 and rc517[3] == 8)
    if negative:
        ok_drop517 = not ok_drop517
    if ok_drop517:
        g11_ok += 1

    # 11b: (3,17) max(mu)=14 exclusively at k=9,11
    locs317 = []
    for k in range(len(rm317)):
        if rm317[k] == 14:
            locs317.append(k)
    ok_loc317 = (locs317 == [9, 11])
    if negative:
        ok_loc317 = not ok_loc317
    if ok_loc317:
        g11_ok += 1

    # 11c: (4,22) half-period max(mu)=15 exclusively at k=4,9
    locs422 = []
    for k in range(13):
        if rm422[k] == 15:
            locs422.append(k)
    ok_loc422 = (locs422 == [4, 9])
    if negative:
        ok_loc422 = not ok_loc422
    if ok_loc422:
        g11_ok += 1

    # 11d: intro example (w,d,a)=(1,3,2): colen(p=1)=0 and colen(p=5)=2 (sigma=2)
    c_intro_1, _ = get_direct(1, 3, 1, 2)
    c_intro_5, _ = get_direct(5, 3, 1, 2)
    ok_intro = (c_intro_1 == 0 and c_intro_5 == 2)
    if negative:
        ok_intro = not ok_intro
    if ok_intro:
        g11_ok += 1

    status = "PASS" if g11_ok == g11_tot else "FAIL"
    print("GATE 11 [OQ3 (5,17) drop, max(mu) argmax locations, intro example]: " + status + " (" + str(g11_ok) + "/" + str(g11_tot) + ")")
    if g11_ok == g11_tot:
        passed_gates += 1

    print("SUMMARY: " + str(passed_gates) + "/" + str(total_gates) + " PASS")
    if passed_gates != total_gates:
        sys.exit(1)


if __name__ == "__main__":
    main()
