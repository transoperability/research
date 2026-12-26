"""Exact pure-integer verifier for SELF-25469537-WR0-WL34 (Version 1.0.0).

Certifies exact periodic and resonant singleton-spike laws for the
Apery-representative anti-canonical-gap slice
    G_I(S) = { r in {0, ..., e - 1} : t_r <= a_r < i_r }
on the left-only boundary line w_R = 0 at w_L = 3 and w_L = 4:
    S = <e, x - w_L, ..., x>,  d = 2 + w_L * m,  x = p_L * d + 2,  e = x - d,
where I(S) = (S : K(S)) is the anti-canonical ideal (distinct from the
conductor D(S) = (S : N) = F(S) + 1 + N) and tr(K(S)) = K(S) + I(S).

Gates (tested grid p_L in {5, 6, 7, 8, 9}):
  - G1_wL4_exact_period_2pL_minus_1: w_L = 4, 1 <= m <= 2*(2*p_L - 1) + p_L.
    Checks the transient formula for 1 <= m <= p_L and the exact period
    T_4 = 2*p_L - 1 formula for m >= p_L + 1.
  - G2_wL3_resonant_spike: w_L = 3, k in {0, 1, 2}, m = 2*p_L + k*(3*p_L - 1).
    Checks |G_I(S)| = 2*p_L - 4 + k*(3*p_L - 3) and max_q |G_{I,q}(S)| = 1.
  - G3_wL3_off_resonance_period_3pL_minus_1: w_L = 3, 1 <= m <= 3*(3*p_L - 1)
    excluding resonant slots. Checks the exact k-independent quasi-period
    T_3 = 3*p_L - 1 piecewise law.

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


def pred_wL4(pL, m):
    if m <= pL:
        return max2(0, (pL << 1) - 3 - ((m - 1) << 2))
    T = (pL << 1) - 1
    r = red(m - (pL + 1), T)
    if r <= pL - 2:
        return max2((pL << 2) - 6 - (r << 2), (pL << 1) - 1)
    s = r - (pL - 1)
    return max2(0, (pL << 1) - 3 - (s << 2))


def pred_wL3(pL, m):
    T = pL + pL + pL - 1
    r = red(m - 1, T)
    k = quot(m - 1, T)
    two_p = pL << 1
    if r == two_p - 1:
        return (two_p - 4 + k * (pL + pL + pL - 3), 1)
    if r < pL:
        return (max2(0, two_p - 3 - (r << 2)), -1)
    if r < two_p - 1:
        j = r - pL
        return (max2(pL + pL + pL - 5 - (j << 2), pL), -1)
    j = r - two_p
    if j < pL - 2:
        return (max2((pL << 2) - 9 - (j << 2), two_p - 3), -1)
    return (two_p - 2, -1)


def check_all_gates(delta):
    g1_ok = g1_tot = 0
    g2_ok = g2_tot = 0
    g3_ok = g3_tot = 0

    for pL in (5, 6, 7, 8, 9):
        T4 = (pL << 1) - 1
        limit4 = (T4 << 1) + pL
        for m in range(1, limit4 + 1):
            tot, mx, e = slice_stats_wR0(4, pL, m)
            pred = pred_wL4(pL, m) + delta
            g1_tot += 1
            if tot == pred:
                g1_ok += 1

    for pL in (5, 6, 7, 8, 9):
        T3 = pL + pL + pL - 1
        limit3 = T3 + T3 + T3
        for m in range(1, limit3 + 1):
            tot, mx, e = slice_stats_wR0(3, pL, m)
            pred_tot, pred_mx = pred_wL3(pL, m)
            if pred_mx > 0:
                g2_tot += 1
                if tot == pred_tot + delta and mx == pred_mx + delta:
                    g2_ok += 1
            else:
                g3_tot += 1
                if tot == pred_tot + delta:
                    g3_ok += 1

    return [
        ("G1_wL4_exact_period_2pL_minus_1", g1_ok, g1_tot),
        ("G2_wL3_resonant_spike", g2_ok, g2_tot),
        ("G3_wL3_off_resonance_period_3pL_minus_1", g3_ok, g3_tot),
    ]


def main():
    neg = "--negative" in sys.argv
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
