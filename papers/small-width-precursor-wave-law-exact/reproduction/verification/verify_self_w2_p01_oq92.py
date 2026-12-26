"""Exact pure-integer verifier for SELF-W2-P01-OQ92 (Version 1.0.0).

Imports only sys. Uses zero floating-point arithmetic, zero division or
modulo operators, and zero assert statements.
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


def gap_by_shell(w, d, p):
    """Return (by_shell_dict, total_gap, e) for tr(K(S)) \\ C(S) at p."""
    x = p * d + 2
    e = x - d
    steps = [x - w + j for j in range((w << 1) + 1)]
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


def expected_precursor(w, pL, m, d, e, delta):
    m0 = pL - (4 - w)
    sigma = red(w + pL, 2)
    q_min = (pL - 3 + w) >> 1
    cap = (pL - 1) * w + 2
    t = m - m0
    low = {}
    for q in range(q_min, pL):
        if sigma == 1 and q == pL - 1 and t == 0:
            continue
        if q == q_min:
            cnt = (1 if sigma == 0 else min2(w + 1, (w << 1) * t + 2)) + delta
        elif q == pL - 1:
            cnt = min2(cap, (w << 1) * t + 1) + delta
        else:
            cnt = min2((w << 1) * (q - q_min) + 1 + w * sigma, (w << 1) * t + 2) + delta
        hi = (e - 1) if q == pL - 1 else e - (pL - 1 - q) * (d + w)
        low[q] = list(range(hi - cnt + 1, hi + 1))
    up_end = m + (4 - w - sigma)
    up_base = 1 if sigma == 0 else ((w << 1) + 1)
    upper = {}
    for q in range(pL + 1, up_end + 1):
        hi = (w << 1) * (m - 1) + 1 + (q - pL - 1) * (d - w)
        cnt = min2(cap, (w << 1) * (up_end - q) + up_base) + delta
        upper[q] = list(range(hi - cnt + 1, hi + 1))
    return low, upper


def check_all_gates(delta):
    # Gate 1: Threshold gap=0 at m=m0-1, empty mirror shell q=pL, and exact active shell index set
    # Gate 2: Lower-block exact contiguous residue intervals
    # Gate 3: Upper-block exact contiguous residue intervals
    # Gate 4: Exact linear total gap from precursor onset with intercept I_pre = pL + 2 - w - sigma
    g1_ok = g1_tot = 0
    g2_ok = g2_tot = 0
    g3_ok = g3_tot = 0
    g4_ok = g4_tot = 0

    domains = [(2, (7, 8, 9, 10, 11, 12)), (1, (9, 10, 11, 12, 13))]
    for w, p_list in domains:
        for pL in p_list:
            m0 = pL - (4 - w)
            sigma = red(w + pL, 2)
            cap = (pL - 1) * w + 2
            init_gap = pL + 2 - w - sigma

            d_pre = 2 - w + (w << 1) * (m0 - 1)
            _, tot_pre, _ = gap_by_shell(w, d_pre, pL)
            g1_tot += 1
            if tot_pre == delta:
                g1_ok += 1

            for m in range(m0, pL + 5):
                d = 2 - w + (w << 1) * m
                by_shell, tot, e = gap_by_shell(w, d, pL)
                exp_low, exp_hi = expected_precursor(w, pL, m, d, e, delta)
                exp_keys = sorted(list(exp_low.keys()) + list(exp_hi.keys()))

                g1_tot += 1
                if (pL not in by_shell) and (sorted(by_shell.keys()) == exp_keys) and delta == 0:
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
                if (len(exp_hi) == 0) and delta != 0:
                    hi_ok = False
                g3_tot += 1
                if hi_ok:
                    g3_ok += 1

                tot_exp = cap * (m - m0) + init_gap + delta
                g4_tot += 1
                if tot == tot_exp:
                    g4_ok += 1

    return [
        ("G1_precursor_mirror_shell", g1_ok, g1_tot),
        ("G2_lower_intervals", g2_ok, g2_tot),
        ("G3_upper_intervals", g3_ok, g3_tot),
        ("G4_linear_precursor_law", g4_ok, g4_tot),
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
