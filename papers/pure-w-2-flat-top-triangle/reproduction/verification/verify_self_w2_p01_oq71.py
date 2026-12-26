"""Pure-integer verifier for SELF-W2-P01-OQ71.

Audits the m=1..4 extension of the unified 1-2m Gorenstein zero law,
the complete w=2 pure flat-top triangle law colen(k) = (2m-1)*min(k, Th-k),
the nested w=3 midpoint wave across m=2,3,4, and the w=3 initial ramp law
on S_{w,2}(p, d) = <x-d, x-w, ..., x+w> with x = p*d + 2, d = 2 - w + 2*w*m.
"""

import sys


def is_even(n):
    return (n & 1) == 0


def half(n):
    return n >> 1


def divmod_pos(a, b):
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

    def eval_cm(w, m, k_off):
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        r0 = mod_pos(1 - 2 * m, T)
        r = mod_pos(r0 + k_off, T)
        key = (w, m, r)
        if key not in cache:
            cache[key] = direct_colen_and_mu(2 * T + r, d, w)
        return cache[key]

    gates = []

    # Gate 1: Unified 1-2m zero law for w=2, m=1..4 (both antipodal zeros)
    ok = 0
    for m in [1, 2, 3, 4]:
        Th = 2 * m + 1
        c0, u0 = eval_cm(2, m, neg_shift)
        c1, u1 = eval_cm(2, m, Th + neg_shift)
        if c0 == 0 and u0 == 1 and c1 == 0 and u1 == 1:
            ok += 1
    gates.append(("G1 w=2, m=1..4 unified zero 1-2m & +T/2", ok, 4))

    # Gate 2: Unified 1-2m zero law for w=3, m=1..4
    ok = 0
    for m in [1, 2, 3, 4]:
        c0, u0 = eval_cm(3, m, neg_shift)
        if c0 == 0 and u0 == 1:
            ok += 1
    gates.append(("G2 w=3, m=1..4 unified zero 1-2m", ok, 4))

    # Gate 3: Complete w=2 pure flat-top triangle law colen(k) = (2m-1)*min(k, Th-k), m=1..4
    ok = 0
    for m in [1, 2, 3, 4]:
        Th = 2 * m + 1
        slope = 2 * m - 1
        good = True
        for k in range(Th):
            dist_edge = k if k < (Th - k) else (Th - k)
            exp = slope * dist_edge + neg_shift
            if eval_cm(2, m, k)[0] != exp:
                good = False
                break
        if good:
            ok += 1
    gates.append(("G3 w=2 pure flat-top triangle (m=1..4)", ok, 4))

    # Gate 4: w=3 nested midpoint mu waves at m=2, 3, 4
    waves = [
        (2, 7, [-1, 0, 1], [8, 14, 8]),
        (3, 10, [-2, -1, 0, 1, 2], [8, 14, 9, 14, 8]),
        (4, 13, [-3, -2, -1, 0, 1, 2, 3], [8, 14, 9, 18, 9, 14, 8]),
    ]
    ok = 0
    for m, mid, offs, exp_mu in waves:
        got = [eval_cm(3, m, mid + off)[1] for off in offs]
        exp = [val + neg_shift for val in exp_mu]
        if got == exp:
            ok += 1
    gates.append(("G4 w=3 nested midpoint mu waves (m=2,3,4)", ok, len(waves)))

    # Gate 5: w=3 midpoint colength triple at m=4: (33, 49, 33) and m=3: (22, 23, 22) and m=2: (5, 15, 5)
    col_checks = [
        (2, 7, [-1, 0, 1], [5, 15, 5]),
        (3, 10, [-1, 0, 1], [22, 23, 22]),
        (4, 13, [-1, 0, 1], [33, 49, 33]),
    ]
    ok = 0
    for m, mid, offs, exp_c in col_checks:
        got = [eval_cm(3, m, mid + off)[0] for off in offs]
        exp = [val + neg_shift for val in exp_c]
        if got == exp:
            ok += 1
    gates.append(("G5 w=3 midpoint colen triples (m=2,3,4)", ok, len(col_checks)))

    # Gate 6: w=3 initial ramp colen(k) = (3m-2)*k (0<=k<=m) and post-peak values (m=2,3,4)
    post_exp = [
        (2, 6),
        (3, 19),
        (4, 36),
    ]
    ok = 0
    for m, post_c in post_exp:
        slope = 3 * m - 2
        good = True
        for k in range(m + 1):
            if eval_cm(3, m, k)[0] != slope * k + neg_shift:
                good = False
                break
        if eval_cm(3, m, m + 1)[0] != post_c + neg_shift:
            good = False
        if good:
            ok += 1
    gates.append(("G6 w=3 ramp & post-peak colen (m=2,3,4)", ok, len(post_exp)))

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
    sys.exit(run_all(1 if neg else 0))


if __name__ == "__main__":
    main()
