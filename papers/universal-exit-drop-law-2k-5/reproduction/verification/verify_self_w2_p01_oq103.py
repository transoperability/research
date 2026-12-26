"""Exact pure-integer verifier for SELF-W2-P01-OQ103 (Version 1.0.0).

Certifies the universal exit-drop law bdiff(p_L) = (2*k - 5)*p_L + 2 and the
post-drop recovery slope sigma(k - 2, p_L) across three higher-width families
on the left-only boundary w_R = 0 (S = <x - w_L, ..., x>, d = 2 + w_L * m,
x = p_L * d + 2, e = x - d, sigma(k, p_L) = 2*(k-2)*p_L + 2):
  - G1_wL6_lattice_scaling: w_L = 6, r in {1,2,3,4,5}, k = 3*r + 1,
    m_k = k*p_L - 2*r, p_L in {6,7,8}.
  - G2_wL7_m8_universal_law: w_L = 7, k = 8, m_8 = 8*p_L - 5,
    p_L in {6,7,8,9,10}.
  - G3_wL8_m5_m9_universal_law: w_L = 8, (k, m_k) in {(5, 5*p_L - 3),
    (9, 9*p_L - 6)}, p_L in {6,7,8,9}.

For each (w_L, k, m_k, p_L), verifies:
  (a) Delta(S_{m_k}) = 0,
  (b) bdiff(1) = sigma(k, p_L) and bdiff(j_max) = sigma(k, p_L),
  (c) parity breakpoint offset Delta(m_k - j_b) - j_b*sigma(k, p_L) = (1 + 2*(p_L mod 2))*p_L,
  (d) bdiff(j_b + 1) = sigma(k + 2, p_L) and bdiff(p_L - 1) = sigma(k + 2, p_L),
  (e) universal exit drop bdiff(p_L) = (2*k - 5)*p_L + 2,
  (f) post-drop recovery bdiff(p_L + 1) = bdiff(p_L + 2) = sigma(k - 2, p_L).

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
    return ((k - 2) << 1) * pL + 2


def bdiff(wL, m0, j, pL):
    return full_diff(wL, m0 - j, pL) - full_diff(wL, m0 - (j - 1), pL)


def check_case(name, got, expected, neg_mode, stats):
    stats[1] += 1
    target = expected + 1 if neg_mode else expected
    if got == target:
        stats[0] += 1
    else:
        print("FAIL " + name + ": got=" + str(got) + " expected=" + str(target))


def verify_locus(tag, wL, k, m0, pL, neg_mode, stats):
    jmax = (pL - 1) >> 1
    jb = jmax + 1
    sk = sigma(k, pL)
    skp2 = sigma(k + 2, pL)
    skm2 = sigma(k - 2, pL)
    pi = 1 + ((pL & 1) << 1)
    exit_drop = ((k << 1) - 5) * pL + 2
    check_case(tag + "_zero", full_diff(wL, m0, pL), 0, neg_mode, stats)
    check_case(tag + "_p1_start", bdiff(wL, m0, 1, pL), sk, neg_mode, stats)
    check_case(tag + "_p1_end", bdiff(wL, m0, jmax, pL), sk, neg_mode, stats)
    off = full_diff(wL, m0 - jb, pL) - jb * sk
    check_case(tag + "_off", off, pi * pL, neg_mode, stats)
    check_case(tag + "_p2_start", bdiff(wL, m0, jb + 1, pL), skp2, neg_mode, stats)
    check_case(tag + "_p2_end", bdiff(wL, m0, pL - 1, pL), skp2, neg_mode, stats)
    check_case(tag + "_exit", bdiff(wL, m0, pL, pL), exit_drop, neg_mode, stats)
    check_case(tag + "_rec1", bdiff(wL, m0, pL + 1, pL), skm2, neg_mode, stats)
    check_case(tag + "_rec2", bdiff(wL, m0, pL + 2, pL), skm2, neg_mode, stats)


def main():
    neg_mode = ("--negative" in sys.argv[1:])
    need = -10**9  # -inf sentinel (pure integer, zero float)
    stats = [0, 0]

    # G1: w_L = 6, lattice r in 1..5, k = 3*r + 1, m_k = k*p_L - 2*r
    g1_stats = [0, 0]
    for r in [1, 2, 3, 4, 5]:
        k = 3 * r + 1
        for pL in [6, 7, 8]:
            m0 = k * pL - (r << 1)
            verify_locus("G1_r" + str(r) + "_p" + str(pL), 6, k, m0, pL, neg_mode, g1_stats)
    stats[0] += g1_stats[0]
    stats[1] += g1_stats[1]

    # G2: w_L = 7, k = 8, m_8 = 8*p_L - 5
    g2_stats = [0, 0]
    for pL in [6, 7, 8, 9, 10]:
        m0 = 8 * pL - 5
        verify_locus("G2_p" + str(pL), 7, 8, m0, pL, neg_mode, g2_stats)
    stats[0] += g2_stats[0]
    stats[1] += g2_stats[1]

    # G3: w_L = 8, (k, m_k) in {(5, 5*p_L - 3), (9, 9*p_L - 6)}
    g3_stats = [0, 0]
    for k, c in [(5, 3), (9, 6)]:
        for pL in [6, 7, 8, 9]:
            m0 = k * pL - c
            verify_locus("G3_k" + str(k) + "_p" + str(pL), 8, k, m0, pL, neg_mode, g3_stats)
    stats[0] += g3_stats[0]
    stats[1] += g3_stats[1]

    print("G1_wL6_lattice_scaling: " + str(g1_stats[0]) + "/" + str(g1_stats[1]))
    print("G2_wL7_m8_universal_law: " + str(g2_stats[0]) + "/" + str(g2_stats[1]))
    print("G3_wL8_m5_m9_universal_law: " + str(g3_stats[0]) + "/" + str(g3_stats[1]))
    print("TOTAL: " + str(stats[0]) + "/" + str(stats[1]) + " passing checks")

    if stats[0] == stats[1] and stats[1] > need:
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
