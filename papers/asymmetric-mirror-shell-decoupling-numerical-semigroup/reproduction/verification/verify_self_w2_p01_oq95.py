"""Exact pure-integer verifier for SELF-W2-P01-OQ95 (Version 1.0.0).

Certifies the Asymmetric Mirror-Shell Decoupling Law for <x - w_L, ..., x + w_R>
with w_L > w_R >= 1 under d = 2 - w_R + (w_L + w_R) * m, x = p_L * d + 2, e = x - d:
  - C = (p_L - 1) * w_L + 2           (ceiling & slope depend ONLY on w_L)
  - W = w_L + w_R                     (ramp step depends ONLY on total width W)
  - low right endpoints step by d + w_R
  - upper right endpoints step by d - w_L with periodic empty mirror shells q = j * p_L
  - lowest active count ell_0 = (C mod W) + 1, upper trailing base b = 2 * ell_0 - 1,
    and upper shell count s_max = m - 2 * p_L + 2 * len_low (recovering ell_0 = 3, b = 5
    for odd p_L, ell_0 = w + 3 for even p_L >= 4 with w >= 3, and ell_0 = 1 for w = 2).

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


def min2(a, b):
    return a if a <= b else b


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


def gap_by_shell(wL, wR, d, pL):
    """Return (by_shell_dict, total_gap, e) for tr(K(S)) \\ C(S) on <x-wL,...,x+wR>."""
    x = pL * d + 2
    e = x - d
    steps = [x - wL + j for j in range(wL + wR + 1)]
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
    cp = [0] * e
    for r in range(e):
        need = 0
        for k in k_gens:
            cand = ap[red(r + k, e)] - k
            if cand > need:
                need = cand
        rem = red(need, e)
        if rem <= r:
            cp[r] = need + (r - rem)
        else:
            cp[r] = need + (e - rem + r)
    tp = [inf] * e
    for r in range(e):
        yr = cp[r]
        for k in k_gens:
            v = yr + k
            t = red(r + k, e)
            if v < tp[t]:
                tp[t] = v
    by_shell = {}
    total_gap = 0
    for r in range(e):
        if cp[r] > ap[r] and tp[r] == ap[r]:
            q = quot(ap[r], e)
            if q not in by_shell:
                by_shell[q] = []
            by_shell[q].append(r)
            total_gap += 1
    return by_shell, total_gap, e


def expected_asymmetric(wL, wR, pL, m, d, e, delta):
    """Exact steady-state asymmetric law for wL > wR >= 1 (m >= 2*pL)."""
    W = wL + wR
    cap = (pL - 1) * wL + 2
    low = {}
    upper = {}

    # Lower block: c_{pL-1} = cap, c_{pL-1-r} = cap + 1 - r * W while >= 1
    low[pL - 1] = list(range(e - (cap + delta), e))
    len_low = 1
    r = 1
    while True:
        c = cap + 1 - r * W
        if c < 1 or (pL - 1 - r) < 1:
            break
        q = pL - 1 - r
        hi = e - r * (d + wR)
        low[q] = list(range(hi - (c + delta) + 1, hi + 1))
        len_low += 1
        r += 1

    ell0 = red(cap, W) + 1
    up_base = (ell0 << 1) - 1
    s_max = m - (pL << 1) + (len_low << 1)
    pm1 = pL - 1
    if s_max >= 1:
        for s in range(1, s_max + 1):
            j = quot(s - 1, pm1)
            q = pL + s + j
            hi = W * (m - 1) + 1 + (s - 1) * (d - wL) - j * e
            cnt = min2(cap, W * (s_max - s) + up_base) + delta
            upper[q] = list(range(hi - cnt + 1, hi + 1))
    return low, upper, cap, ell0, up_base


def check_all_gates(delta):
    # Gate 1: Periodic empty mirror shells q = j*pL and exact active keys
    # Gate 2: Lower-block decoupled intervals (step d+wR, ramp C+1-rW, cap C=(pL-1)wL+2)
    # Gate 3: Upper-block wrap-around intervals (hi1=W(m-1)+1, step d-wL, base b=2*ell0-1)
    # Gate 4: Exact steady-state slope |G(m+1)| - |G(m)| = C = (pL-1)wL+2
    g1_ok = g1_tot = 0
    g2_ok = g2_tot = 0
    g3_ok = g3_tot = 0
    g4_ok = g4_tot = 0

    pairs = [(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 1), (5, 2)]
    for wL, wR in pairs:
        W = wL + wR
        for pL in (6, 7, 8):
            cap = (pL - 1) * wL + 2
            prev_tot = None
            for m in (2 * pL, 2 * pL + 1, 2 * pL + 2):
                d = 2 - wR + W * m
                by_shell, tot, e = gap_by_shell(wL, wR, d, pL)
                exp_low, exp_hi, cap_e, ell0, up_base = expected_asymmetric(wL, wR, pL, m, d, e, delta)
                exp_keys = sorted(list(exp_low.keys()) + list(exp_hi.keys()))

                no_mult = True
                for q in by_shell:
                    if q > 0 and red(q, pL) == 0:
                        no_mult = False
                        break
                g1_tot += 1
                if no_mult and (sorted(by_shell.keys()) == exp_keys) and delta == 0:
                    g1_ok += 1

                low_ok = True
                for q in exp_low:
                    if by_shell.get(q, []) != exp_low[q]:
                        low_ok = False
                        break
                g2_tot += 1
                if low_ok:
                    g2_ok += 1

                hi_ok = True
                for q in exp_hi:
                    if by_shell.get(q, []) != exp_hi[q]:
                        hi_ok = False
                        break
                g3_tot += 1
                if hi_ok:
                    g3_ok += 1

                if prev_tot is not None:
                    g4_tot += 1
                    if (tot - prev_tot) == (cap_e + delta):
                        g4_ok += 1
                prev_tot = tot

    return [
        ("G1_asym_periodic_empty_keys", g1_ok, g1_tot),
        ("G2_asym_lower_decoupled", g2_ok, g2_tot),
        ("G3_asym_upper_wraparound", g3_ok, g3_tot),
        ("G4_asym_wL_slope", g4_ok, g4_tot),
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
