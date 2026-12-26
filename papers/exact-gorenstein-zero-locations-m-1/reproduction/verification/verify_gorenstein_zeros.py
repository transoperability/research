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


def mod_pos(a, b):
    while a < 0:
        a += b
    _, rem = divmod_pos(a, b)
    return rem


def direct_colen_and_mu(p, d, w):
    """Direct pure-integer bitmask computation for S_{w,2}(p, d), x = p*d + 2."""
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


def bounded_d(w, m_idx):
    return 2 - w + (w << 1) * m_idx


def main():
    if sys.argv[1:] not in ([], ["--negative"]):
        print("usage: verify_gorenstein_zeros.py [--negative]", file=sys.stderr)
        return 2
    negative = (sys.argv[1:] == ["--negative"])
    cache = {}

    def get_cm(w, m_idx, r):
        d = bounded_d(w, m_idx)
        period = d + w
        rr = mod_pos(r, period)
        key = (w, m_idx, rr)
        if key not in cache:
            p = (period << 1) + rr
            cache[key] = direct_colen_and_mu(p, d, w)
        return cache[key]

    passed_gates = 0
    total_gates = 10

    # Gate 1: Even-w Gorenstein zero locations r0 = (w-2)*m + 2 and r0 + T_h
    even_zero_cases = [(2, 1), (2, 2), (2, 3), (4, 1), (4, 2), (6, 1)]
    g1_ok = 0
    for w, m_idx in even_zero_cases:
        d = bounded_d(w, m_idx)
        period = d + w
        th = half(period)
        r0 = (w - 2) * m_idx + 2
        if negative:
            r0 += 1
        c1, mu1 = get_cm(w, m_idx, r0)
        c2, mu2 = get_cm(w, m_idx, r0 + th)
        if c1 == 0 and mu1 == 1 and c2 == 0 and mu2 == 1:
            g1_ok += 1
    status = "PASS" if g1_ok == len(even_zero_cases) else "FAIL"
    print("GATE 1 [even-w Gorenstein zeros r0=(w-2)m+2, r0+T_h]: " + status + " (" + str(g1_ok) + "/" + str(len(even_zero_cases)) + ")")
    if g1_ok == len(even_zero_cases):
        passed_gates += 1

    # Gate 2: Odd-w Gorenstein zero locations r0 = 2*(w-1)*m + 3
    odd_zero_cases = [(3, 1), (3, 2), (5, 1), (5, 2), (7, 1), (7, 2)]
    g2_ok = 0
    for w, m_idx in odd_zero_cases:
        r0 = ((w - 1) << 1) * m_idx + 3
        if negative:
            r0 += 1
        c0, mu0 = get_cm(w, m_idx, r0)
        if c0 == 0 and mu0 == 1:
            g2_ok += 1
    status = "PASS" if g2_ok == len(odd_zero_cases) else "FAIL"
    print("GATE 2 [odd-w Gorenstein zero r0=2(w-1)m+3]: " + status + " (" + str(g2_ok) + "/" + str(len(odd_zero_cases)) + ")")
    if g2_ok == len(odd_zero_cases):
        passed_gates += 1

    # Gate 3: Complete m=1 even-w law (w=2,4,6): colen=1, mu=2w+2 for 1<=k<T (k != T_h)
    m1_even = [2, 4, 6]
    g3_ok = 0
    for w in m1_even:
        d = bounded_d(w, 1)
        period = d + w
        th = half(period)
        r0 = w
        target_mu = (w << 1) + 2
        if negative:
            target_mu += 1
        ok = True
        for k in range(1, period):
            if k == th:
                continue  # second Gorenstein zero
            c, mu = get_cm(w, 1, r0 + k)
            if c != 1 or mu != target_mu:
                ok = False
        if ok:
            g3_ok += 1
    status = "PASS" if g3_ok == len(m1_even) else "FAIL"
    print("GATE 3 [m=1 even-w flat law w=2,4,6]: " + status + " (" + str(g3_ok) + "/" + str(len(m1_even)) + ")")
    if g3_ok == len(m1_even):
        passed_gates += 1

    # Gate 4: Complete m=1 odd-w twin-bump law (w=3,5,7): colen=2 at k in {w,w+2} else 1, mu=2w+2
    m1_odd = [3, 5, 7]
    g4_ok = 0
    for w in m1_odd:
        d = bounded_d(w, 1)
        period = d + w
        r0 = ((w - 1) << 1) + 3
        target_mu = (w << 1) + 2
        if negative:
            target_mu += 1
        ok = True
        for k in range(1, period):
            c, mu = get_cm(w, 1, r0 + k)
            exp_c = 2 if (k == w or k == w + 2) else 1
            if c != exp_c or mu != target_mu:
                ok = False
        if ok:
            g4_ok += 1
    status = "PASS" if g4_ok == len(m1_odd) else "FAIL"
    print("GATE 4 [m=1 odd-w twin-bump law w=3,5,7]: " + status + " (" + str(g4_ok) + "/" + str(len(m1_odd)) + ")")
    if g4_ok == len(m1_odd):
        passed_gates += 1

    # Gate 5: m=2 initial five-point colength stencil [0, w+1, 2w+2, w+3, 3] for w in {3,4,5,7}
    m2_stencil_ws = [3, 4, 5, 7]
    g5_ok = 0
    for w in m2_stencil_ws:
        if is_even(w):
            r0 = ((w - 2) << 1) + 2
        else:
            r0 = ((w - 1) << 2) + 3
        exp = [0, w + 1, (w << 1) + 2, w + 3, 3]
        if negative:
            exp[3] += 1
        ok = True
        for k in range(5):
            c, _ = get_cm(w, 2, r0 + k)
            if c != exp[k]:
                ok = False
        if ok:
            g5_ok += 1
    status = "PASS" if g5_ok == len(m2_stencil_ws) else "FAIL"
    print("GATE 5 [m=2 five-point colen stencil w=3,4,5,7]: " + status + " (" + str(g5_ok) + "/" + str(len(m2_stencil_ws)) + ")")
    if g5_ok == len(m2_stencil_ws):
        passed_gates += 1

    # Gate 6: m=2 initial mu stencil (mu(0)=1, mu(1)=2w+2, mu(2)=2w+1; mu(3)=mu(4)=2w+2 for w>=3)
    m2_mu_ws = [2, 3, 4, 5, 7]
    g6_ok = 0
    for w in m2_mu_ws:
        if is_even(w):
            r0 = ((w - 2) << 1) + 2
        else:
            r0 = ((w - 1) << 2) + 3
        hi = (w << 1) + 2
        mid = (w << 1) + 1
        if negative:
            mid += 1
        ok = True
        _, m0 = get_cm(w, 2, r0)
        _, m1 = get_cm(w, 2, r0 + 1)
        _, m2 = get_cm(w, 2, r0 + 2)
        if m0 != 1 or m1 != hi or m2 != mid:
            ok = False
        if w >= 3:
            _, m3 = get_cm(w, 2, r0 + 3)
            _, m4 = get_cm(w, 2, r0 + 4)
            if m3 != hi or m4 != hi:
                ok = False
        if ok:
            g6_ok += 1
    status = "PASS" if g6_ok == len(m2_mu_ws) else "FAIL"
    print("GATE 6 [m=2 initial mu stencil w=2,3,4,5,7]: " + status + " (" + str(g6_ok) + "/" + str(len(m2_mu_ws)) + ")")
    if g6_ok == len(m2_mu_ws):
        passed_gates += 1

    # Gate 7: m=2 odd-w midpoint spike law (colen(T/2) = 4w+3, mu(T/2) = 4w+2) for w in {3,5,7}
    g7_ok = 0
    for w in m1_odd:
        d = bounded_d(w, 2)
        period = d + w
        th = half(period)
        r0 = ((w - 1) << 2) + 3
        exp_c = (w << 2) + 3
        exp_mu = (w << 2) + 2
        if negative:
            exp_mu += 1
        c, mu = get_cm(w, 2, r0 + th)
        if c == exp_c and mu == exp_mu:
            g7_ok += 1
    status = "PASS" if g7_ok == len(m1_odd) else "FAIL"
    print("GATE 7 [m=2 odd-w midpoint spike (4w+3, 4w+2) w=3,5,7]: " + status + " (" + str(g7_ok) + "/" + str(len(m1_odd)) + ")")
    if g7_ok == len(m1_odd):
        passed_gates += 1

    # Gate 8: m=2 odd-w midpoint neighbors (colen(T/2 +- 1) = w+2, mu = 2w+2) for w in {3,5,7}
    g8_ok = 0
    for w in m1_odd:
        d = bounded_d(w, 2)
        period = d + w
        th = half(period)
        r0 = ((w - 1) << 2) + 3
        exp_c = w + 2
        exp_mu = (w << 1) + 2
        if negative:
            exp_c += 1
        c1, mu1 = get_cm(w, 2, r0 + th - 1)
        c2, mu2 = get_cm(w, 2, r0 + th + 1)
        if c1 == exp_c and c2 == exp_c and mu1 == exp_mu and mu2 == exp_mu:
            g8_ok += 1
    status = "PASS" if g8_ok == len(m1_odd) else "FAIL"
    print("GATE 8 [m=2 odd-w midpoint neighbors (w+2, 2w+2) w=3,5,7]: " + status + " (" + str(g8_ok) + "/" + str(len(m1_odd)) + ")")
    if g8_ok == len(m1_odd):
        passed_gates += 1

    # Gate 9: Full-period Gorenstein zero uniqueness across all 12 cases from Gates 1-2
    all_zero_cases = even_zero_cases + odd_zero_cases
    g9_ok = 0
    for w, m_idx in all_zero_cases:
        d = bounded_d(w, m_idx)
        period = d + w
        th = half(period)
        if is_even(w):
            r0 = mod_pos((w - 2) * m_idx + 2, period)
            exp_set = {r0, mod_pos(r0 + th, period)}
        else:
            r0 = mod_pos(((w - 1) << 1) * m_idx + 3, period)
            exp_set = {r0}
        if negative:
            exp_set = {mod_pos(val + 1, period) for val in exp_set}
        found = set()
        for r in range(period):
            c, mu = get_cm(w, m_idx, r)
            if c == 0 and mu == 1:
                found.add(r)
        if found == exp_set:
            g9_ok += 1
    status = "PASS" if g9_ok == len(all_zero_cases) else "FAIL"
    print("GATE 9 [full-period Gorenstein zero uniqueness 12 cases]: " + status + " (" + str(g9_ok) + "/" + str(len(all_zero_cases)) + ")")
    if g9_ok == len(all_zero_cases):
        passed_gates += 1

    # Gate 10: m=3 remark consistency for (3,3) and (4,3)
    m3_cases = [(3, 3, 15, 20), (4, 3, 8, 26)]
    g10_ok = 0
    for w, m_idx, exp_r0, exp_t in m3_cases:
        d = bounded_d(w, m_idx)
        period = d + w
        th = half(period)
        r0 = exp_r0 + (1 if negative else 0)
        exp_mu = (1, (w << 1) + 2, (w << 1) + 1)
        ok = (period == exp_t)
        if is_even(w):
            exp_set = {mod_pos(r0, period), mod_pos(r0 + th, period)}
        else:
            exp_set = {mod_pos(r0, period)}
        found = set()
        for r in range(period):
            c, mu = get_cm(w, m_idx, r)
            if c == 0 and mu == 1:
                found.add(r)
        if found != exp_set:
            ok = False
        for k in range(3):
            _, mu = get_cm(w, m_idx, exp_r0 + k)
            if mu != exp_mu[k]:
                ok = False
        if ok:
            g10_ok += 1
    status = "PASS" if g10_ok == len(m3_cases) else "FAIL"
    print("GATE 10 [m=3 remark zero uniqueness & mu(0,1,2)]: " + status + " (" + str(g10_ok) + "/" + str(len(m3_cases)) + ")")
    if g10_ok == len(m3_cases):
        passed_gates += 1

    print("SUMMARY: " + str(passed_gates) + "/" + str(total_gates) + " PASS")
    return 0 if passed_gates == total_gates else 1


if __name__ == "__main__":
    sys.exit(main())
