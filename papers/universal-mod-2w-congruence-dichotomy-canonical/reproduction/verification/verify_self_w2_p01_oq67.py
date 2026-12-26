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


def expected_slope(w, d, corrupt=False):
    """Universal congruence law: slope 0 iff d == w+1 or (2w | d+w-2), else d."""
    if d == w + 1:
        val = 0
    elif is_divisible(d + w - 2, w << 1):
        val = 0
    else:
        val = d
    return val + 1 if corrupt else val


def direct_colen_and_mu(p, d, w):
    """Direct pure-integer bitmask computation for S_w(p, d), x = p*d + 2."""
    x = p * d + 2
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
    negative = "--negative" in sys.argv
    cache = {}

    def get_direct(p, d, w):
        key = (p, d, w)
        if key not in cache:
            cache[key] = direct_colen_and_mu(p, d, w)
        return cache[key]

    passed_gates = 0
    total_gates = 8

    # Gate 1: w=1 slope law (d=2..7, all r)
    g1_ok = 0
    g1_tot = 0
    for d in (2, 3, 4, 5, 6, 7):
        t = d + 1
        exp_sl = expected_slope(1, d, corrupt=negative)
        for r in range(0, t):
            p1 = 4 + t + r
            c1, _ = get_direct(p1, d, 1)
            c2, _ = get_direct(p1 + t, d, 1)
            g1_tot += 1
            if (c2 - c1) == exp_sl:
                g1_ok += 1
    g1_pass = (g1_ok == g1_tot)
    if g1_pass:
        passed_gates += 1
    print("GATE 1 w1_slope_law: " + ("PASS" if g1_pass else "FAIL") + " " + str(g1_ok) + "/" + str(g1_tot))

    # Gate 2: w=2 slope law (d=3..12, all r)
    g2_ok = 0
    g2_tot = 0
    for d in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12):
        t = d + 2
        exp_sl = expected_slope(2, d, corrupt=negative)
        for r in range(0, t):
            p1 = 4 + t + r
            c1, _ = get_direct(p1, d, 2)
            c2, _ = get_direct(p1 + t, d, 2)
            g2_tot += 1
            if (c2 - c1) == exp_sl:
                g2_ok += 1
    g2_pass = (g2_ok == g2_tot)
    if g2_pass:
        passed_gates += 1
    print("GATE 2 w2_slope_law: " + ("PASS" if g2_pass else "FAIL") + " " + str(g2_ok) + "/" + str(g2_tot))

    # Gate 3: w=3 slope law (d=4..12, representative residues r=0,1,2)
    g3_ok = 0
    g3_tot = 0
    for d in (4, 5, 6, 7, 8, 9, 10, 11, 12):
        t = d + 3
        exp_sl = expected_slope(3, d, corrupt=negative)
        for r in (0, 1, 2):
            p1 = 4 + t + r
            c1, _ = get_direct(p1, d, 3)
            c2, _ = get_direct(p1 + t, d, 3)
            g3_tot += 1
            if (c2 - c1) == exp_sl:
                g3_ok += 1
    g3_pass = (g3_ok == g3_tot)
    if g3_pass:
        passed_gates += 1
    print("GATE 3 w3_slope_law: " + ("PASS" if g3_pass else "FAIL") + " " + str(g3_ok) + "/" + str(g3_tot))

    # Gate 4: w=4 slope law (d=5..14, representative residues r=0,1)
    g4_ok = 0
    g4_tot = 0
    for d in (5, 6, 7, 8, 9, 10, 11, 12, 13, 14):
        t = d + 4
        exp_sl = expected_slope(4, d, corrupt=negative)
        for r in (0, 1):
            p1 = 4 + t + r
            c1, _ = get_direct(p1, d, 4)
            c2, _ = get_direct(p1 + t, d, 4)
            g4_tot += 1
            if (c2 - c1) == exp_sl:
                g4_ok += 1
    g4_pass = (g4_ok == g4_tot)
    if g4_pass:
        passed_gates += 1
    print("GATE 4 w4_slope_law: " + ("PASS" if g4_pass else "FAIL") + " " + str(g4_ok) + "/" + str(g4_tot))

    # Gate 5: w=2, d == 0 (mod 4) exact half-period triangle colength
    g5_ok = 0
    g5_tot = 0
    for d in (4, 8, 12, 16):
        th = half(d + 2)
        step = half(d - 2)
        cs = []
        for j in range(0, th):
            c, _ = get_direct(4 + th + j, d, 2)
            cs.append(c)
        z = cs.index(0)
        rot = cs[z:] + cs[:z]
        for k in range(0, th):
            alt = th - k
            kk = k if k <= alt else alt
            exp_c = step * kk
            if negative:
                exp_c += 1
            g5_tot += 1
            if rot[k] == exp_c:
                g5_ok += 1
    g5_pass = (g5_ok == g5_tot)
    if g5_pass:
        passed_gates += 1
    print("GATE 5 w2_mod4_triangle_colen: " + ("PASS" if g5_pass else "FAIL") + " " + str(g5_ok) + "/" + str(g5_tot))

    # Gate 6: w=2, d == 0 (mod 4) exact half-period mu in {1, 5, 6, 7}
    g6_ok = 0
    g6_tot = 0
    for d in (4, 8, 12, 16):
        th = half(d + 2)
        cs = []
        ms = []
        for j in range(0, th):
            c, mu = get_direct(4 + th + j, d, 2)
            cs.append(c)
            ms.append(mu)
        z = cs.index(0)
        mrot = ms[z:] + ms[:z]
        for k in range(0, th):
            alt = th - k
            kk = k if k <= alt else alt
            if kk == 0:
                exp_mu = 1
            elif kk == 1:
                exp_mu = 6
            elif is_even(kk):
                exp_mu = 5
            else:
                exp_mu = 7
            if negative:
                exp_mu += 1
            g6_tot += 1
            if mrot[k] == exp_mu:
                g6_ok += 1
    g6_pass = (g6_ok == g6_tot)
    if g6_pass:
        passed_gates += 1
    print("GATE 6 w2_mod4_mu_exact: " + ("PASS" if g6_pass else "FAIL") + " " + str(g6_ok) + "/" + str(g6_tot))

    # Gate 7: w=2 even d >= 4 period halving (T_h = (d+2)/2)
    g7_ok = 0
    g7_tot = 0
    for d in (4, 6, 8, 10, 12):
        th = half(d + 2)
        t_full = d + 2
        for r in range(0, th):
            p1 = 4 + t_full + r
            _, m1 = get_direct(p1, d, 2)
            _, m2 = get_direct(p1 + th, d, 2)
            g7_tot += 1
            if (not negative) and (m1 == m2):
                g7_ok += 1
    g7_pass = (g7_ok == g7_tot)
    if g7_pass:
        passed_gates += 1
    print("GATE 7 w2_even_period_halving: " + ("PASS" if g7_pass else "FAIL") + " " + str(g7_ok) + "/" + str(g7_tot))

    # Gate 8: w=2 mu invariance from q=1 to q=2 across d=3..12
    g8_ok = 0
    g8_tot = 0
    for d in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12):
        t = d + 2
        for r in range(0, t):
            p1 = 4 + t + r
            _, m1 = get_direct(p1, d, 2)
            _, m2 = get_direct(p1 + t, d, 2)
            g8_tot += 1
            if (not negative) and (m1 == m2):
                g8_ok += 1
    g8_pass = (g8_ok == g8_tot)
    if g8_pass:
        passed_gates += 1
    print("GATE 8 w2_mu_periodicity: " + ("PASS" if g8_pass else "FAIL") + " " + str(g8_ok) + "/" + str(g8_tot))

    print("SUMMARY: " + str(passed_gates) + "/" + str(total_gates) + " PASS")
    if passed_gates != total_gates:
        sys.exit(1)


if __name__ == "__main__":
    main()
