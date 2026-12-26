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


def residue_qr(p, d):
    return divmod_pos(p - 3, d + 1)


def exact_colen(p, d, corrupt=False):
    """Closed-form canonical trace colength |S(p, d) \\ tr(S(p, d))| for p >= d + 4."""
    q, r = residue_qr(p, d)
    if d == 2:
        if r == 1:
            return 1 if corrupt else 0
        return 1
    if not is_even(d):
        if r == 0:
            return 1 if corrupt else 0
        alt = d + 1 - r
        k = r if r <= alt else alt
        base = half(k * (d - 1))
        val = base if is_even(k) else base + 1
        return val + 1 if corrupt else val
    # Even d >= 4
    hd = half(d)
    if r <= hd:
        if is_even(r):
            c0 = r * hd + 3 + half(r)
        else:
            c0 = r * hd + 1 + half(r - 1)
    else:
        s = d - r
        if s == 0:
            off = 1
        elif is_even(s):
            off = 2 - 3 * half(s)
        else:
            off = -3 * half(s - 1)
        c0 = (s + 3) * hd + off
    val = q * d + c0
    return val + 1 if corrupt else val


def exact_mu(p, d, corrupt=False):
    """Closed-form minimal number of generators mu(tr(S(p, d))) for p >= d + 4."""
    _, r = residue_qr(p, d)
    if d == 2:
        val = 1 if r == 1 else 4
        return val + 1 if corrupt else val
    if not is_even(d):
        if r == 0:
            val = 1
        elif r == 1 or r == d:
            val = 4
        elif is_even(r):
            val = 3
        else:
            val = 6
        return val + 1 if corrupt else val
    # Even d >= 4
    if r == 0:
        val = 3
    elif r == 1:
        val = 4 if d == 4 else 5
    elif r == d:
        val = 5
    elif not is_even(r):
        val = 9
    elif r <= half(d):
        val = 8
    else:
        val = 7
    return val + 1 if corrupt else val


def direct_colen_and_mu(p, d):
    """Direct exact computation of Apery set, canonical trace, colength, and mu(tr(S))."""
    x = p * d + 2
    m = x - d
    gens = (m, x - 1, x, x + 1)

    # Shortest-path Apery set modulo m using pure-integer binary min-heap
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
    for w in dist:
        if w - m > frob:
            frob = w - m

    # Build membership bitmask of S in [0, frob] and complement bitmask in one O(frob) pass
    s_mask = 0
    gaps_rev_mask = 0
    k_small = []
    rem = 0
    for n in range(0, frob + 1):
        if n >= dist[rem]:
            s_mask |= (1 << n)
        else:
            gaps_rev_mask |= (1 << (frob - n))
        rem += 1
        if rem == m:
            rem = 0

    # K_S in [0, frob] corresponds exactly to bits set in gaps_rev_mask
    # Because for k in [0, frob], k in K_S <=> frob - k not in S
    # Every k >= frob + 1 is in K_S, and for y >= 0, y + k >= frob + 1 is always in S.
    # For y in [0, frob], y in (S : K_S) <=> y in S and ((gaps_rev_mask << y) & low_frob_mask) is subset of s_mask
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

    # tr(S) in [0, frob] = (K_S + (S : K_S)) intersect [0, frob]
    tr_mask = 0
    tmp = s_colon_k_mask
    y = 0
    while tmp != 0:
        lsb = tmp & -tmp
        shift_y = lsb.bit_length() - 1
        tr_mask |= (gaps_rev_mask << shift_y) & low_frob_mask
        tmp ^= lsb

    # Colength = |S \ tr(S)| in [0, frob]
    colen = (s_mask & (~tr_mask) & low_frob_mask).bit_count()

    # Minimal generators of tr(S) as an S-module:
    # n in tr(S) is minimal iff n - g not in tr(S) for all g in gens.
    # Note: for n >= frob + 1 + m, n - m >= frob + 1 is in tr(S), so none are minimal.
    # In [0, frob + m], every element > frob is in tr(S).
    full_limit = frob + m
    high_mask = ((1 << (full_limit + 1)) - 1) ^ low_frob_mask
    tr_full = tr_mask | high_mask
    not_minimal = (tr_full << gens[0]) | (tr_full << gens[1]) | (tr_full << gens[2]) | (tr_full << gens[3])
    min_gens_mask = tr_full & (~not_minimal) & ((1 << (full_limit + 1)) - 1)
    mu = min_gens_mask.bit_count()

    return colen, mu


def main():
    negative = "--negative" in sys.argv
    corrupt_colen = negative
    corrupt_mu = negative

    cache = {}

    def get_direct(p, d):
        key = (p, d)
        if key not in cache:
            cache[key] = direct_colen_and_mu(p, d)
        return cache[key]

    odd_ds = (3, 5, 7, 9, 11)
    even_ds = (2, 4, 6, 8, 10)
    passed_gates = 0
    total_gates = 8

    # Gate 1: odd d colength exact
    g1_ok = 0
    g1_tot = 0
    for d in odd_ds:
        for q in (1, 2):
            for r in range(0, d + 1):
                p = 3 + q * (d + 1) + r
                c_dir, _ = get_direct(p, d)
                c_th = exact_colen(p, d, corrupt=corrupt_colen)
                g1_tot += 1
                if c_dir == c_th:
                    g1_ok += 1
    g1_pass = (g1_ok == g1_tot)
    if g1_pass:
        passed_gates += 1
    print("GATE 1 colen_odd_exact: " + ("PASS" if g1_pass else "FAIL") + " " + str(g1_ok) + "/" + str(g1_tot))

    # Gate 2: even d colength exact
    g2_ok = 0
    g2_tot = 0
    for d in even_ds:
        for q in (1, 2):
            for r in range(0, d + 1):
                p = 3 + q * (d + 1) + r
                c_dir, _ = get_direct(p, d)
                c_th = exact_colen(p, d, corrupt=corrupt_colen)
                g2_tot += 1
                if c_dir == c_th:
                    g2_ok += 1
    g2_pass = (g2_ok == g2_tot)
    if g2_pass:
        passed_gates += 1
    print("GATE 2 colen_even_exact: " + ("PASS" if g2_pass else "FAIL") + " " + str(g2_ok) + "/" + str(g2_tot))

    # Gate 3: odd d mu exact
    g3_ok = 0
    g3_tot = 0
    for d in odd_ds:
        for q in (1, 2):
            for r in range(0, d + 1):
                p = 3 + q * (d + 1) + r
                _, m_dir = get_direct(p, d)
                m_th = exact_mu(p, d, corrupt=corrupt_mu)
                g3_tot += 1
                if m_dir == m_th:
                    g3_ok += 1
    g3_pass = (g3_ok == g3_tot)
    if g3_pass:
        passed_gates += 1
    print("GATE 3 mu_odd_exact: " + ("PASS" if g3_pass else "FAIL") + " " + str(g3_ok) + "/" + str(g3_tot))

    # Gate 4: even d mu exact
    g4_ok = 0
    g4_tot = 0
    for d in even_ds:
        for q in (1, 2):
            for r in range(0, d + 1):
                p = 3 + q * (d + 1) + r
                _, m_dir = get_direct(p, d)
                m_th = exact_mu(p, d, corrupt=corrupt_mu)
                g4_tot += 1
                if m_dir == m_th:
                    g4_ok += 1
    g4_pass = (g4_ok == g4_tot)
    if g4_pass:
        passed_gates += 1
    print("GATE 4 mu_even_exact: " + ("PASS" if g4_pass else "FAIL") + " " + str(g4_ok) + "/" + str(g4_tot))

    # Gate 5: slope dichotomy across q = 1 -> 2
    g5_ok = 0
    g5_tot = 0
    for d in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11):
        target_slope = d if (is_even(d) and d >= 4) else 0
        if negative:
            target_slope = d + 1
        for r in range(0, d + 1):
            p1 = 3 + (d + 1) + r
            p2 = p1 + (d + 1)
            c1, _ = get_direct(p1, d)
            c2, _ = get_direct(p2, d)
            g5_tot += 1
            if (c2 - c1) == target_slope:
                g5_ok += 1
    g5_pass = (g5_ok == g5_tot)
    if g5_pass:
        passed_gates += 1
    print("GATE 5 slope_dichotomy: " + ("PASS" if g5_pass else "FAIL") + " " + str(g5_ok) + "/" + str(g5_tot))

    # Gate 6: odd d reflection symmetry r <-> d + 1 - r
    g6_ok = 0
    g6_tot = 0
    for d in odd_ds:
        for r in range(1, d + 1):
            p_a = 3 + (d + 1) + r
            p_b = 3 + (d + 1) + (d + 1 - r)
            c_a, m_a = get_direct(p_a, d)
            c_b, m_b = get_direct(p_b, d)
            g6_tot += 1
            if (not negative) and (c_a == c_b) and (m_a == m_b):
                g6_ok += 1
    g6_pass = (g6_ok == g6_tot)
    if g6_pass:
        passed_gates += 1
    print("GATE 6 odd_reflection_symmetry: " + ("PASS" if g6_pass else "FAIL") + " " + str(g6_ok) + "/" + str(g6_tot))

    # Gate 7: uniform mu bound <= 9 and odd bound <= 6
    g7_ok = 0
    g7_tot = 0
    max_all = 0
    max_odd = 0
    for d in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11):
        for q in (1, 2):
            for r in range(0, d + 1):
                p = 3 + q * (d + 1) + r
                _, mu = get_direct(p, d)
                if mu > max_all:
                    max_all = mu
                if (not is_even(d)) and (mu > max_odd):
                    max_odd = mu
                g7_tot += 1
                bound = 6 if (not is_even(d)) else 9
                if negative:
                    bound = 5
                if 1 <= mu <= bound:
                    g7_ok += 1
    g7_pass = (g7_ok == g7_tot) and (max_all == 9) and (max_odd == 6)
    if g7_pass:
        passed_gates += 1
    print("GATE 7 uniform_mu_bound: " + ("PASS" if g7_pass else "FAIL") + " " + str(g7_ok) + "/" + str(g7_tot) + " max_all=" + str(max_all) + " max_odd=" + str(max_odd))

    # Gate 8: q = 3 spot check for d = 2..8
    g8_ok = 0
    g8_tot = 0
    for d in (2, 3, 4, 5, 6, 7, 8):
        for r in range(0, d + 1):
            p = 3 + 3 * (d + 1) + r
            c_dir, m_dir = get_direct(p, d)
            c_th = exact_colen(p, d, corrupt=corrupt_colen)
            m_th = exact_mu(p, d, corrupt=corrupt_mu)
            g8_tot += 1
            if (c_dir == c_th) and (m_dir == m_th):
                g8_ok += 1
    g8_pass = (g8_ok == g8_tot)
    if g8_pass:
        passed_gates += 1
    print("GATE 8 period3_spot_check: " + ("PASS" if g8_pass else "FAIL") + " " + str(g8_ok) + "/" + str(g8_tot))

    print("SUMMARY: " + str(passed_gates) + "/" + str(total_gates) + " PASS")
    if passed_gates != total_gates:
        sys.exit(1)


if __name__ == "__main__":
    main()
