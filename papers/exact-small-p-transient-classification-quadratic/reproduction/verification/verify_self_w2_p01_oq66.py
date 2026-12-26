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


def exact_colen_asym(p, d):
    """Asymptotic (q >= 1) canonical trace colength |S(p, d) \\ tr(S(p, d))|."""
    q, r = residue_qr(p, d)
    if d == 2:
        return 0 if r == 1 else 1
    if not is_even(d):
        if r == 0:
            return 0
        alt = d + 1 - r
        k = r if r <= alt else alt
        base = half(k * (d - 1))
        return base if is_even(k) else base + 1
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
    return q * d + c0


def exact_mu_asym(p, d):
    """Asymptotic (q >= 1) minimal number of generators mu(tr(S(p, d)))."""
    _, r = residue_qr(p, d)
    if d == 2:
        return 1 if r == 1 else 4
    if not is_even(d):
        if r == 0:
            return 1
        if r == 1 or r == d:
            return 4
        return 3 if is_even(r) else 6
    if r == 0:
        return 3
    if r == 1:
        return 4 if d == 4 else 5
    if r == d:
        return 5
    if not is_even(r):
        return 9
    return 8 if r <= half(d) else 7


def delta_q0(d, r, corrupt=False):
    """Exact small-p (q = 0) colength deficit: colen_asym(3+r, d) - colen(3+r, d)."""
    if r <= 0 or r >= d - 5:
        return 1 if corrupt else 0
    if is_even(d):
        hd = half(d)
        if r <= hd:
            v = half(r * (d - 5 - r)) - 1
            res = v if v > 0 else 0
            return res + 1 if corrupt else res
        s = d - r
        res = half(s * (s - 4) - 6 + (0 if is_even(s) else 1))
        return res + 1 if corrupt else res
    if r <= half(d - 1):
        num = r * (d - 5 - r)
        res = half(num + 1) if num > 0 else 0
        return res + 1 if corrupt else res
    s = d - r
    res = half(s * (s - 4) - (2 if is_even(s) else 5))
    return res + 1 if corrupt else res


def exact_mu_q0(d, r, corrupt=False):
    """Exact small-p (q = 0, p = 3 + r, 1 <= r <= d) minimal generator count."""
    base = exact_mu_asym(3 + r, d)
    if r <= 0 or r >= d - 5:
        return base + 1 if corrupt else base
    if not is_even(d):
        if (not is_even(r)) and (3 <= r <= half(d - 1)):
            val = 5
        else:
            val = base
        return val + 1 if corrupt else val
    hd = half(d)
    if (not is_even(r)) and (3 <= r <= hd):
        val = 8
    elif is_even(r) and (4 <= r <= hd):
        val = 9
    elif is_even(r) and (hd < r <= d - 6):
        val = 8
    else:
        val = base
    return val + 1 if corrupt else val


def direct_colen_and_mu(p, d):
    """Direct pure-integer bitmask computation of colen(S) and mu(tr(S))."""
    x = p * d + 2
    m = x - d
    gens = (m, x - 1, x, x + 1)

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

    colen = bin(s_mask & (~tr_mask) & low_frob_mask).count("1")

    full_limit = frob + m
    high_mask = ((1 << (full_limit + 1)) - 1) ^ low_frob_mask
    tr_full = tr_mask | high_mask
    not_minimal = (tr_full << gens[0]) | (tr_full << gens[1]) | (tr_full << gens[2]) | (tr_full << gens[3])
    mu = bin(tr_full & (~not_minimal) & ((1 << (full_limit + 1)) - 1)).count("1")

    return colen, mu


def main():
    negative = "--negative" in sys.argv
    cache = {}

    def get_direct(p, d):
        key = (p, d)
        if key not in cache:
            cache[key] = direct_colen_and_mu(p, d)
        return cache[key]

    passed_gates = 0
    total_gates = 8

    # Gate 1: exact q = 0 colength for odd d = 3..25
    g1_ok = 0
    g1_tot = 0
    for d in range(3, 26, 2):
        for r in range(1, d + 1):
            c_dir, _ = get_direct(3 + r, d)
            c_th = exact_colen_asym(3 + r, d) - delta_q0(d, r, corrupt=negative)
            g1_tot += 1
            if c_dir == c_th:
                g1_ok += 1
    g1_pass = (g1_ok == g1_tot)
    if g1_pass:
        passed_gates += 1
    print("GATE 1 colen_q0_odd_exact: " + ("PASS" if g1_pass else "FAIL") + " " + str(g1_ok) + "/" + str(g1_tot))

    # Gate 2: exact q = 0 colength for even d = 2..24
    g2_ok = 0
    g2_tot = 0
    for d in range(2, 25, 2):
        for r in range(1, d + 1):
            c_dir, _ = get_direct(3 + r, d)
            c_th = exact_colen_asym(3 + r, d) - delta_q0(d, r, corrupt=negative)
            g2_tot += 1
            if c_dir == c_th:
                g2_ok += 1
    g2_pass = (g2_ok == g2_tot)
    if g2_pass:
        passed_gates += 1
    print("GATE 2 colen_q0_even_exact: " + ("PASS" if g2_pass else "FAIL") + " " + str(g2_ok) + "/" + str(g2_tot))

    # Gate 3: exact q = 0 mu for odd d = 3..25
    g3_ok = 0
    g3_tot = 0
    for d in range(3, 26, 2):
        for r in range(1, d + 1):
            _, m_dir = get_direct(3 + r, d)
            m_th = exact_mu_q0(d, r, corrupt=negative)
            g3_tot += 1
            if m_dir == m_th:
                g3_ok += 1
    g3_pass = (g3_ok == g3_tot)
    if g3_pass:
        passed_gates += 1
    print("GATE 3 mu_q0_odd_exact: " + ("PASS" if g3_pass else "FAIL") + " " + str(g3_ok) + "/" + str(g3_tot))

    # Gate 4: exact q = 0 mu for even d = 2..24
    g4_ok = 0
    g4_tot = 0
    for d in range(2, 25, 2):
        for r in range(1, d + 1):
            _, m_dir = get_direct(3 + r, d)
            m_th = exact_mu_q0(d, r, corrupt=negative)
            g4_tot += 1
            if m_dir == m_th:
                g4_ok += 1
    g4_pass = (g4_ok == g4_tot)
    if g4_pass:
        passed_gates += 1
    print("GATE 4 mu_q0_even_exact: " + ("PASS" if g4_pass else "FAIL") + " " + str(g4_ok) + "/" + str(g4_tot))

    # Gate 5: sharp vanishing threshold r >= d - 5 implies Delta = 0 and mu_0 = mu_asym
    g5_ok = 0
    g5_tot = 0
    for d in range(2, 26):
        start_r = d - 5 if d >= 6 else 1
        for r in range(start_r, d + 1):
            c_dir, m_dir = get_direct(3 + r, d)
            g5_tot += 1
            if (not negative) and (c_dir == exact_colen_asym(3 + r, d)) and (m_dir == exact_mu_asym(3 + r, d)):
                g5_ok += 1
    g5_pass = (g5_ok == g5_tot)
    if g5_pass:
        passed_gates += 1
    print("GATE 5 vanishing_threshold: " + ("PASS" if g5_pass else "FAIL") + " " + str(g5_ok) + "/" + str(g5_tot))

    # Gate 6: nonnegativity of deficit Delta(d, r) >= 0 for all q = 0
    g6_ok = 0
    g6_tot = 0
    max_delta = 0
    for d in range(2, 26):
        for r in range(1, d + 1):
            c_dir, _ = get_direct(3 + r, d)
            dl = exact_colen_asym(3 + r, d) - c_dir
            if dl > max_delta:
                max_delta = dl
            g6_tot += 1
            if (not negative) and (dl >= 0):
                g6_ok += 1
    g6_pass = (g6_ok == g6_tot)
    if g6_pass:
        passed_gates += 1
    print("GATE 6 deficit_nonnegative: " + ("PASS" if g6_pass else "FAIL") + " " + str(g6_ok) + "/" + str(g6_tot) + " max_delta=" + str(max_delta))

    # Gate 7: odd/even right-tail coincidence for odd s >= 6
    g7_ok = 0
    g7_tot = 0
    for s in (7, 9, 11):
        d_even = 24
        d_odd = 25
        c_e, _ = get_direct(3 + (d_even - s), d_even)
        c_o, _ = get_direct(3 + (d_odd - s), d_odd)
        dl_e = exact_colen_asym(3 + (d_even - s), d_even) - c_e
        dl_o = exact_colen_asym(3 + (d_odd - s), d_odd) - c_o
        expected = half(s * (s - 4) - 5)
        if negative:
            expected += 1
        g7_tot += 1
        if (dl_e == expected) and (dl_o == expected):
            g7_ok += 1
    g7_pass = (g7_ok == g7_tot)
    if g7_pass:
        passed_gates += 1
    print("GATE 7 odd_s_tail_coincidence: " + ("PASS" if g7_pass else "FAIL") + " " + str(g7_ok) + "/" + str(g7_tot))

    # Gate 8: unconditional mu bound <= 9 (all d) and <= 6 (odd d) across q = 0
    g8_ok = 0
    g8_tot = 0
    max_all = 0
    max_odd = 0
    for d in range(2, 26):
        bound = 6 if (not is_even(d)) else 9
        if negative:
            bound = 4
        for r in range(1, d + 1):
            _, mu = get_direct(3 + r, d)
            if mu > max_all:
                max_all = mu
            if (not is_even(d)) and (mu > max_odd):
                max_odd = mu
            g8_tot += 1
            if 1 <= mu <= bound:
                g8_ok += 1
    g8_pass = (g8_ok == g8_tot) and (max_all == 9) and (max_odd == 6)
    if g8_pass:
        passed_gates += 1
    print("GATE 8 unconditional_mu_bound: " + ("PASS" if g8_pass else "FAIL") + " " + str(g8_ok) + "/" + str(g8_tot) + " max_all=" + str(max_all) + " max_odd=" + str(max_odd))

    print("SUMMARY: " + str(passed_gates) + "/" + str(total_gates) + " PASS")
    if passed_gates != total_gates:
        sys.exit(1)


if __name__ == "__main__":
    main()
