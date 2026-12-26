"""Exact pure-integer verifier for SELF-25469537-WR0 (Version 1.0.5).

Certifies exact periodic and resonant closed-form laws for the
Apery-representative anti-canonical-gap slice
    G_I(S) = { r in {0, ..., e - 1} : t_r <= a_r < i_r }
on the left-only boundary line w_R = 0:
    S = <e, x - w_L, ..., x>,  d = 2 + w_L * m,  x = p_L * d + 2,  e = x - d,
where I(S) = (S : K(S)) is the anti-canonical ideal (distinct from the
conductor D(S) = (S : N) = F(S) + 1 + N) and tr(K(S)) = K(S) + I(S).

Gates:
  - G1_wL2_exact_period_pL: w_L = 2, p_L in {5,...,12}, m in {1,...,4*p_L}.
    Checks |G_I(S)| = max(0, 2*p_L - 4 - 4*((m - 1) mod p_L)).
  - G2_wL1_resonant_spike: w_L = 1, p_L in {5,...,10}, k in {1,...,8}, m = k*(p_L+1).
    Checks |G_I(S)| = k*(p_L - 1) - 2 and max_q |G_{I,q}(S)| = 1.
  - G3_wL1_off_resonance: w_L = 1, p_L in {5,...,10}, k in {1,...,6}, r in {1,...,p_L},
    m = k*(p_L+1) + r. Checks |G_I(S)| = max(0, 2*p_L - 2 - 4*r).

Imports only sys. Uses zero floating-point arithmetic, zero division or modulo
operators, and zero assert statements.
"""
import sys


def red(a, m):
    """Return a mod m for integers a >= 0, m > 0 using only bit shifts and subtraction."""
    if a < m:
        return a
    shift = m
    while (shift << 1) <= a:
        shift <<= 1
    rem = a
    while shift >= m:
        if rem >= shift:
            rem -= shift
        shift >>= 1
    return rem


def quot(a, m):
    """Return floor(a / m) for integers a >= 0, m > 0 using only bit shifts and subtraction."""
    if a < m:
        return 0
    shift = m
    bit = 1
    while (shift << 1) <= a:
        shift <<= 1
        bit <<= 1
    rem = a
    q = 0
    while bit > 0:
        if rem >= shift:
            rem -= shift
            q += bit
        shift >>= 1
        bit >>= 1
    return q


def max2(a, b):
    return a if a >= b else b


def heap_push(h, item):
    h.append(item)
    i = len(h) - 1
    while i > 0:
        p = (i - 1) >> 1
        if h[p] <= h[i]:
            break
        h[p], h[i] = h[i], h[p]
        i = p


def heap_pop(h):
    top = h[0]
    last = h.pop()
    n = len(h)
    if n > 0:
        h[0] = last
        i = 0
        while True:
            l = (i << 1) + 1
            r = l + 1
            sm = i
            if l < n and h[l] < h[sm]:
                sm = l
            if r < n and h[r] < h[sm]:
                sm = r
            if sm == i:
                break
            h[i], h[sm] = h[sm], h[i]
            i = sm
    return top


def slice_stats_wR0(wL, pL, m):
    """Return (total_gap, max_shell_count, e) for G_I(S) on <e, x-wL, ..., x>."""
    d = 2 + wL * m
    x = pL * d + 2
    e = x - d
    steps = [e] + [x - wL + j for j in range(wL + 1)]
    inf = 1000000000000000000
    ap = [inf] * e
    ap[0] = 0
    pq = [(0, 0)]
    while pq:
        val, r = heap_pop(pq)
        if val != ap[r]:
            continue
        for g in steps:
            nv = val + g
            nr = red(nv, e)
            if nv < ap[nr]:
                ap[nr] = nv
                heap_push(pq, (nv, nr))
    frob = 0
    for a in ap:
        if a > frob:
            frob = a
    frob = frob - e
    pf = []
    for r in range(e):
        a = ap[r]
        is_max = True
        for g in steps:
            if a + g == ap[red(r + g, e)]:
                is_max = False
                break
        if is_max:
            pf.append(a - e)
    k_gens = sorted(frob - q for q in pf)
    # Anti-canonical ideal I(S) = (S : K(S)), distinct from conductor D(S) = F(S) + 1 + N.
    ip = [0] * e
    for r in range(e):
        need = 0
        for k in k_gens:
            cand = ap[red(r + k, e)] - k
            if cand > need:
                need = cand
        rem = red(need, e)
        if rem <= r:
            ip[r] = need + (r - rem)
        else:
            ip[r] = need + (e - rem + r)
    # Trace ideal tr(K(S)) = K(S) + I(S).
    tp = [inf] * e
    for r in range(e):
        yr = ip[r]
        for k in k_gens:
            v = yr + k
            t = red(r + k, e)
            if v < tp[t]:
                tp[t] = v
    counts = {}
    total_gap = 0
    max_shell = 0
    for r in range(e):
        if ip[r] > ap[r] and tp[r] == ap[r]:
            q = quot(ap[r], e)
            c = counts.get(q, 0) + 1
            counts[q] = c
            if c > max_shell:
                max_shell = c
            total_gap += 1
    return total_gap, max_shell, e


def check_all_gates(delta):
    g1_ok = g1_tot = 0
    g2_ok = g2_tot = 0
    g3_ok = g3_tot = 0

    # Gate 1: w_L = 2, exact period p_L
    for pL in (5, 6, 7, 8, 9, 10, 11, 12):
        limit = pL << 2
        for m in range(1, limit + 1):
            tot, mx, e = slice_stats_wR0(2, pL, m)
            r = red(m - 1, pL)
            pred = max2(0, (pL << 1) - 4 - (r << 2)) + delta
            g1_tot += 1
            if tot == pred:
                g1_ok += 1

    # Gate 2: w_L = 1, resonant singleton spike at m = k * (p_L + 1)
    for pL in (5, 6, 7, 8, 9, 10):
        T = pL + 1
        for k in (1, 2, 3, 4, 5, 6, 7, 8):
            m = k * T
            tot, mx, e = slice_stats_wR0(1, pL, m)
            pred_tot = k * (pL - 1) - 2 + delta
            pred_mx = 1 + delta
            g2_tot += 1
            if tot == pred_tot and mx == pred_mx:
                g2_ok += 1

    # Gate 3: w_L = 1, off-resonance k-independent decay m = k * (p_L + 1) + r
    for pL in (5, 6, 7, 8, 9, 10):
        T = pL + 1
        for k in (1, 2, 3, 4, 5, 6):
            for r in range(1, pL + 1):
                m = k * T + r
                tot, mx, e = slice_stats_wR0(1, pL, m)
                pred = max2(0, (pL << 1) - 2 - (r << 2)) + delta
                g3_tot += 1
                if tot == pred:
                    g3_ok += 1

    return [
        ("G1_wL2_exact_period_pL", g1_ok, g1_tot),
        ("G2_wL1_resonant_spike", g2_ok, g2_tot),
        ("G3_wL1_off_resonance", g3_ok, g3_tot),
    ]


def main():
    args = sys.argv[1:]
    if args not in ([], ["--negative"]):
        print("usage: verify_self_25469537_wr0.py [--negative]")
        return 2
    neg = bool(args)
    delta = 1 if neg else 0
    results = check_all_gates(delta)
    tot_ok = 0
    tot_all = 0
    for name, ok, total in results:
        print(name + ": " + str(ok) + "/" + str(total))
        tot_ok += ok
        tot_all += total
    print("TOTAL: " + str(tot_ok) + "/" + str(tot_all))
    if neg:
        if tot_ok == 0:
            print("NEGATIVE_CONTROL: REJECTED_AS_EXPECTED")
            return 1
        print("NEGATIVE_CONTROL: UNEXPECTED_PASS")
        return 0
    if tot_ok == tot_all:
        print("STATUS: PASS")
        return 0
    print("STATUS: FAIL")
    return 1


if __name__ == "__main__":
    sys.exit(main())
