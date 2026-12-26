"""Exact pure-integer verifier for SELF-W2-P01-OQ99 (Version 1.0.0).

Certifies three exact laws on the left-only boundary w_R = 0
(S = <x - w_L, ..., x>, d = 2 + w_L * m, x = p_L * d + 2, e = x - d):
  - G1_plateau_exact: Delta(S_m) = 0 for floor(p_L/2)+1 <= m <= p_L, and
    Delta(S_{floor(p_L/2)}) = 1 + 2*(p_L mod 2), across w_L in {3,4,5}, p_L in {6,7,8,9,10}.
  - G2_right_cliff_exact: Delta(S_{p_L+1}) = w_L * (p_L^2 - 1) - p_L
    across w_L in {3,4,5}, p_L in {6,7,8,9,10}.
  - G3_wL3_two_regime_slope: For w_L = 3, m_4 = 4*p_L - 1, p_L in {6,7,8,9},
    with j_max = floor((p_L-1)/2):
      Delta(S_{m_4-j}) = j * sigma(4, p_L) for j in 0..j_max, and
      first differences past j_max equal sigma(6, p_L) = sigma(4, p_L) + 4*p_L.
  - G4_wL4_two_regime_slope: For w_L = 4, m_3 = 3*p_L - 1, p_L in {6,7,8,9},
    with j_max = floor((p_L-1)/2):
      Delta(S_{m_3-j}) = j * sigma(3, p_L) for j in 0..j_max, and
      first differences past j_max equal sigma(5, p_L) = sigma(3, p_L) + 4*p_L.

Imports only sys. Uses zero floating-point arithmetic, zero division or modulo
operators, zero assert statements, and initializes need = -inf.
"""
import sys


def red(a, m):
    """Return a mod m for integers a (possibly negative) and m > 0 via bit shifts."""
    if a < 0:
        shift = m
        while a + shift < 0:
            shift <<= 1
        a = a + shift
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


def sigma(k, pL):
    """Universal bilinear countdown slope 2*(k - 2)*pL + 2."""
    return 2 * (k - 2) * pL + 2


def full_diff(wL, m, pL):
    """Return Delta(S) = sum_r floor((c_r - t_r) / e) for S = <x - wL, ..., x>."""
    d = 2 + wL * m
    x = pL * d + 2
    e = x - d
    steps = [x - wL + j for j in range(wL + 1)]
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
        need = -inf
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
    total = 0
    for r in range(e):
        if tp[r] < cp[r]:
            total += quot(cp[r] - tp[r], e)
    return total


def sigma(k, pL):
    return ((k - 2) * pL << 1) + 2


def check_all_gates(shift=0):
    g1_pass = 0
    g1_tot = 0
    for pL in (6, 7, 8, 9, 10):
        lo = (pL >> 1) + 1
        for wL in (3, 4, 5):
            for m in range(lo, pL + 1):
                g1_tot += 1
                if full_diff(wL, m, pL) == shift:
                    g1_pass += 1
            g1_tot += 1
            if full_diff(wL, lo - 1, pL) == 1 + ((pL & 1) << 1) + shift:
                g1_pass += 1

    g2_pass = 0
    g2_tot = 0
    for pL in (6, 7, 8, 9, 10):
        for wL in (3, 4, 5):
            expected = wL * (pL * pL - 1) - pL + shift
            g2_tot += 1
            if full_diff(wL, pL + 1, pL) == expected:
                g2_pass += 1

    g3_pass = 0
    g3_tot = 0
    j_tail_map = {6: (3, 4, 5), 7: (4, 5, 6), 8: (4, 5, 6), 9: (5, 6)}
    for pL in (6, 7, 8, 9):
        m4 = 4 * pL - 1
        jmax = (pL - 1) >> 1
        s1 = sigma(4, pL)
        s2 = sigma(6, pL)
        for j in range(0, jmax + 1):
            g3_tot += 1
            if full_diff(3, m4 - j, pL) == j * s1 + shift:
                g3_pass += 1
        js = j_tail_map[pL]
        vals = [full_diff(3, m4 - j, pL) for j in js]
        for idx in range(len(vals) - 1):
            g3_tot += 1
            if (vals[idx + 1] - vals[idx]) == s2 + shift:
                g3_pass += 1

    g4_pass = 0
    g4_tot = 0
    for pL in (6, 7, 8, 9):
        m3 = 3 * pL - 1
        jmax = (pL - 1) >> 1
        s1 = sigma(3, pL)
        s2 = sigma(5, pL)
        for j in range(0, jmax + 1):
            g4_tot += 1
            if full_diff(4, m3 - j, pL) == j * s1 + shift:
                g4_pass += 1
        js = j_tail_map[pL]
        vals = [full_diff(4, m3 - j, pL) for j in js]
        for idx in range(len(vals) - 1):
            g4_tot += 1
            if (vals[idx + 1] - vals[idx]) == s2 + shift:
                g4_pass += 1

    tot_pass = g1_pass + g2_pass + g3_pass + g4_pass
    tot = g1_tot + g2_tot + g3_tot + g4_tot
    return (
        ("G1_plateau_exact", g1_pass, g1_tot),
        ("G2_right_cliff_exact", g2_pass, g2_tot),
        ("G3_wL3_two_regime_slope", g3_pass, g3_tot),
        ("G4_wL4_two_regime_slope", g4_pass, g4_tot),
    ), tot_pass, tot


def main():
    neg = ("--negative" in sys.argv[1:])
    shift = 1 if neg else 0
    gates, tot_pass, tot = check_all_gates(shift)
    for name, p, t in gates:
        sys.stdout.write(name + ": " + str(p) + "/" + str(t) + "\n")
    sys.stdout.write("TOTAL: " + str(tot_pass) + "/" + str(tot) + "\n")
    if neg:
        if tot_pass == 0:
            sys.stdout.write("NEGATIVE_CONTROL: REJECTED_AS_EXPECTED\n")
            return 1
        sys.stdout.write("NEGATIVE_CONTROL: UNEXPECTED_PASS\n")
        return 2
    if tot_pass == tot:
        sys.stdout.write("VERIFICATION: PASS\n")
        return 0
    sys.stdout.write("VERIFICATION: FAIL\n")
    return 1


if __name__ == "__main__":
    sys.exit(main())
