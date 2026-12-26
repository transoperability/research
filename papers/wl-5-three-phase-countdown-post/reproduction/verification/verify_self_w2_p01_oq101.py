"""Exact pure-integer verifier for SELF-W2-P01-OQ101 (Version 1.0.0).

Certifies two exact structural extensions on the left-only boundary w_R = 0
(S = <x - w_L, ..., x>, d = 2 + w_L * m, x = p_L * d + 2, e = x - d):
  - G1_wL5_m6_three_phase: For w_L = 5, k = 6, m_6 = 6*p_L - 3, p_L in {6,7,8,9},
    with j_max = floor((p_L-1)/2), j_b = j_max + 1, L_2 = floor(p_L/2) - 1:
      (a) Delta(S_{m_6-j}) = j * sigma(6, p_L) for j in 0..j_max,
      (b) offset Delta(S_{m_6-j_b}) - j_b*sigma(6, p_L) = (1 + 2*(p_L mod 2)) * p_L,
      (c) next L_2 backward first differences equal sigma(8, p_L) = sigma(6, p_L) + 4*p_L.
  - G2_wL3_post_drop_third_regime: For w_L = 3, k = 4, m_4 = 4*p_L - 1, p_L in 6..12,
    starting at j_drop = p_L (since j_b + L_2 + 1 = p_L identically):
      (a) diff(j_drop) = 2*p_L + 2,
      (b) diff(j_drop + 1) = -(p_L - 2),
      (c) next L_3 = floor(p_L/2) - 2 backward first differences equal +2.
  - G3_wL4_post_drop_third_regime: For w_L = 4, k = 3, m_3 = 3*p_L - 1, p_L in 6..12,
    starting at j_drop = p_L:
      (a) diff(j_drop) = p_L + 2,
      (b) next L_3 + 1 = floor(p_L/2) - 1 backward first differences equal -2*(p_L - 1).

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


def parity_factor(pL):
    return 1 + ((pL & 1) << 1)


def check_all_gates(shift=0):
    g1_pass = 0
    g1_tot = 0
    for pL in (6, 7, 8, 9):
        mk = 6 * pL - 3
        jmax = (pL - 1) >> 1
        jb = jmax + 1
        l2 = (pL >> 1) - 1
        s1 = sigma(6, pL)
        s2 = sigma(8, pL)
        for j in range(0, jmax + 1):
            g1_tot += 1
            if full_diff(5, mk - j, pL) == j * s1 + shift:
                g1_pass += 1
        d_jb = full_diff(5, mk - jb, pL)
        g1_tot += 1
        if (d_jb - jb * s1) == parity_factor(pL) * pL + shift:
            g1_pass += 1
        prev = d_jb
        for step in range(1, l2 + 1):
            cur = full_diff(5, mk - (jb + step), pL)
            g1_tot += 1
            if (cur - prev) == s2 + shift:
                g1_pass += 1
            prev = cur

    g2_pass = 0
    g2_tot = 0
    for pL in (6, 7, 8, 9, 10, 11, 12):
        mk = 4 * pL - 1
        l3 = (pL >> 1) - 2
        prev = full_diff(3, mk - (pL - 1), pL)
        cur = full_diff(3, mk - pL, pL)
        g2_tot += 1
        if (cur - prev) == (pL << 1) + 2 + shift:
            g2_pass += 1
        prev = cur
        cur = full_diff(3, mk - (pL + 1), pL)
        g2_tot += 1
        if (cur - prev) == -(pL - 2) + shift:
            g2_pass += 1
        prev = cur
        for step in range(1, l3 + 1):
            cur = full_diff(3, mk - (pL + 1 + step), pL)
            g2_tot += 1
            if (cur - prev) == 2 + shift:
                g2_pass += 1
            prev = cur

    g3_pass = 0
    g3_tot = 0
    for pL in (6, 7, 8, 9, 10, 11, 12):
        mk = 3 * pL - 1
        l2 = (pL >> 1) - 1
        prev = full_diff(4, mk - (pL - 1), pL)
        cur = full_diff(4, mk - pL, pL)
        g3_tot += 1
        if (cur - prev) == pL + 2 + shift:
            g3_pass += 1
        prev = cur
        for step in range(1, l2 + 1):
            cur = full_diff(4, mk - (pL + step), pL)
            g3_tot += 1
            if (cur - prev) == -((pL - 1) << 1) + shift:
                g3_pass += 1
            prev = cur

    tot_pass = g1_pass + g2_pass + g3_pass
    tot = g1_tot + g2_tot + g3_tot
    return (
        ("G1_wL5_m6_three_phase", g1_pass, g1_tot),
        ("G2_wL3_post_drop_third_regime", g2_pass, g2_tot),
        ("G3_wL4_post_drop_third_regime", g3_pass, g3_tot),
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
