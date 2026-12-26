"""Pure-integer verifier for SELF-W2-P01-OQ72.

Audits the frozen antipodal zero r1 = 2 at w=2 (m=1..6), the algebraic
identity r1 = (w-2)*m + 2 for even w, the w=2 pure flat-top triangle at
m=5 and apex at m=6, the w=3, m=5 unified zero 1-2m, and the full 9-point
self-similar nested standing wave at w=3, m=5 on
S_{w,2}(p, d) = <x-d, x-w, ..., x+w>, x = p*d + 2, d = 2 - w + 2*w*m.
"""

import sys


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

    def eval_abs(w, m, r):
        T = 2 * (w * m + 1)
        d = 2 - w + 2 * w * m
        rr = mod_pos(r, T)
        key = (w, m, rr)
        if key not in cache:
            cache[key] = direct_colen_and_mu(2 * T + rr, d, w)
        return cache[key]

    gates = []

    # Gate 1: Algebraic identity r1 = (1-2m) + (wm+1) = (w-2)m + 2 (so r1 == 2 at w=2)
    ok = 0
    tot = 0
    for w in [2, 4, 6, 8]:
        for m in [1, 2, 3, 4, 5, 6]:
            tot += 1
            T = 2 * (w * m + 1)
            lhs = mod_pos((1 - 2 * m) + half(T) + neg_shift, T)
            rhs = mod_pos((w - 2) * m + 2, T)
            if lhs == rhs:
                ok += 1
    gates.append(("G1 even-w identity r1 == (w-2)m+2 (mod T)", ok, tot))

    # Gate 2: Frozen antipodal zero r1 = 2 and r0 = 2m+3 at w=2, m=1..6
    ok = 0
    for m in [1, 2, 3, 4, 5, 6]:
        T = 2 * (2 * m + 1)
        r0 = 2 * m + 3
        c0, u0 = eval_abs(2, m, r0 + neg_shift)
        c1, u1 = eval_abs(2, m, 2 + neg_shift)
        if c0 == 0 and u0 == 1 and c1 == 0 and u1 == 1 and mod_pos(1 - 2 * m, T) == r0:
            ok += 1
    gates.append(("G2 w=2, m=1..6 frozen r1=2 & r0=2m+3", ok, 6))

    # Gate 3: w=2, m=5 complete flat-top triangle colen(k) = 9*min(k, 11-k)
    ok = 0
    for k in range(11):
        dist_edge = k if k < (11 - k) else (11 - k)
        if eval_cm(2, 5, k)[0] == 9 * dist_edge + neg_shift:
            ok += 1
    gates.append(("G3 w=2, m=5 full triangle (11 pts)", ok, 11))

    # Gate 4: w=2, m=6 apex colen(6) = 66, mu(6) = 5
    c_ap, u_ap = eval_cm(2, 6, 6)
    ok = 1 if (c_ap == 66 + neg_shift and u_ap == 5 + neg_shift) else 0
    gates.append(("G4 w=2, m=6 apex (colen=66, mu=5)", ok, 1))

    # Gate 5: w=3, m=5 unified zero r0 = 23 == 1 - 10 (mod 32)
    c_z, u_z = eval_abs(3, 5, 23 + neg_shift)
    ok = 1 if (c_z == 0 and u_z == 1) else 0
    gates.append(("G5 w=3, m=5 zero r0=23", ok, 1))

    # Gate 6: w=3, m=5 full 9-point nested standing wave mid + [-4..+4]
    exp_mu = [8, 14, 9, 18, 9, 18, 9, 14, 8]
    exp_col = [17, 36, 43, 62, 69, 62, 43, 36, 17]
    ok = 0
    for idx in range(9):
        off = idx - 4
        c, u = eval_cm(3, 5, 16 + off)
        if c == exp_col[idx] + neg_shift and u == exp_mu[idx] + neg_shift:
            ok += 1
    gates.append(("G6 w=3, m=5 9-pt standing wave (col,mu)", ok, 9))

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
