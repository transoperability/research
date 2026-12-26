"""Pure-integer verifier for SELF-W2-P01-OQ70.

Audits the unified w-independent Gorenstein zero law r0 == 1 - 2m (mod T),
the m=3 six-point colength and generator stencils, and the m=3 odd-w
twin-peak midpoint crater on S_{w,2}(p, d) = <x-d, x-w, ..., x+w> with
x = p*d + 2, d = 2 - w + 2*w*m, and T = 2*(w*m + 1).
"""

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


def run_all(neg_shift):
    cache = {}

    def eval_cm(p, d, w):
        key = (p, d, w)
        if key not in cache:
            cache[key] = direct_colen_and_mu(p, d, w)
        return cache[key]

    gates = []

    # Gate 1: Unified w-independent zero r0 == 1 - 2m (mod T) and r0 + T/2 for even w
    even_pairs = [(2, 1), (2, 2), (2, 3), (4, 1), (4, 2), (4, 3), (6, 1)]
    ok = 0
    for w, m in even_pairs:
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m + neg_shift, T)
        r1 = mod_pos(r0 + half(T), T)
        c0, u0 = eval_cm(2 * T + r0, d, w)
        c1, u1 = eval_cm(2 * T + r1, d, w)
        if c0 == 0 and u0 == 1 and c1 == 0 and u1 == 1:
            ok += 1
    gates.append(("G1 even-w unified zero 1-2m & +T/2", ok, len(even_pairs)))

    # Gate 2: Unified w-independent zero r0 == 1 - 2m (mod T) for odd w
    odd_pairs = [(3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (5, 3)]
    ok = 0
    for w, m in odd_pairs:
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m + neg_shift, T)
        c0, u0 = eval_cm(2 * T + r0, d, w)
        if c0 == 0 and u0 == 1:
            ok += 1
    gates.append(("G2 odd-w unified zero 1-2m", ok, len(odd_pairs)))

    # Gate 3: Equivalence of prior formulas with 1 - 2m (mod T) across w=2..7, m=1..3
    ok = 0
    tot = 0
    for w in [2, 3, 4, 5, 6, 7]:
        for m in [1, 2, 3]:
            tot += 1
            T = 2 * (w * m + 1)
            r_new = mod_pos(1 - 2 * m + neg_shift, T)
            if is_even(w):
                r_old = mod_pos((w - 2) * m + 2, T)
                if r_new == mod_pos(r_old + half(T), T):
                    ok += 1
            else:
                r_old = mod_pos(2 * (w - 1) * m + 3, T)
                if r_new == r_old:
                    ok += 1
    gates.append(("G3 algebraic identity old == 1-2m (mod T)", ok, tot))

    # Gate 4: m=3 six-point colength stencil [0, 2w+1, 4w+2, 6w+3, 4w+7, 2w+5] for w in {3,4,5}
    w_list = [3, 4, 5]
    ok = 0
    for w in w_list:
        m = 3
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m, T)
        expected = [
            0 + neg_shift,
            2 * w + 1 + neg_shift,
            4 * w + 2 + neg_shift,
            6 * w + 3 + neg_shift,
            4 * w + 7 + neg_shift,
            2 * w + 5 + neg_shift,
        ]
        got = [eval_cm(2 * T + mod_pos(r0 + k, T), d, w)[0] for k in range(6)]
        if got == expected:
            ok += 1
    gates.append(("G4 m=3 six-point colen stencil (w=3,4,5)", ok, len(w_list)))

    # Gate 5: m=3 six-point mu stencil [1, 2w+2, 2w+1, 3w+1, 4w-1, 2w+2] for w in {3,4,5}
    ok = 0
    for w in w_list:
        m = 3
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m, T)
        expected = [
            1 + neg_shift,
            2 * w + 2 + neg_shift,
            2 * w + 1 + neg_shift,
            3 * w + 1 + neg_shift,
            4 * w - 1 + neg_shift,
            2 * w + 2 + neg_shift,
        ]
        got = [eval_cm(2 * T + mod_pos(r0 + k, T), d, w)[1] for k in range(6)]
        if got == expected:
            ok += 1
    gates.append(("G5 m=3 six-point mu stencil (w=3,4,5)", ok, len(w_list)))

    # Gate 6: m=3 odd-w midpoint crater (colen, mu) = (6w+5, 3w) at k=T/2 for w in {3,5}
    odd_m3 = [3, 5]
    ok = 0
    for w in odd_m3:
        m = 3
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m, T)
        mid = half(T)
        c, u = eval_cm(2 * T + mod_pos(r0 + mid, T), d, w)
        if c == 6 * w + 5 + neg_shift and u == 3 * w + neg_shift:
            ok += 1
    gates.append(("G6 m=3 odd-w midpoint crater (6w+5, 3w)", ok, len(odd_m3)))

    # Gate 7: m=3 odd-w twin peaks (colen, mu) = (6w+4, 4w+2) at k=T/2 +/- 1 for w in {3,5}
    ok = 0
    for w in odd_m3:
        m = 3
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m, T)
        mid = half(T)
        cm, um = eval_cm(2 * T + mod_pos(r0 + mid - 1, T), d, w)
        cp, up = eval_cm(2 * T + mod_pos(r0 + mid + 1, T), d, w)
        tc = 6 * w + 4 + neg_shift
        tu = 4 * w + 2 + neg_shift
        if cm == tc and um == tu and cp == tc and up == tu:
            ok += 1
    gates.append(("G7 m=3 odd-w twin peaks (6w+4, 4w+2)", ok, len(odd_m3)))

    passed = 0
    for name, g_ok, g_tot in gates:
        tag = "PASS" if g_ok == g_tot else "FAIL"
        if g_ok == g_tot:
            passed += 1
        sys.stdout.write(f"[{tag}] {name}: {g_ok}/{g_tot}\n")
    sys.stdout.write(f"SUMMARY: {passed}/{len(gates)} PASS\n")
    return 0 if passed == len(gates) else 1


def main():
    neg = "--negative" in sys.argv[1:]
    rc = run_all(1 if neg else 0)
    sys.exit(rc)


if __name__ == "__main__":
    main()
