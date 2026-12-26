"""Exact pure-integer verifier for SELF-W2-P01-OQ106 (Version 1.0.0).

Certifies the factorized universal right-cliff law across both even and odd
widths w_L in {5, 6, 7, 8, 9, 10, 11, 12} and all r in {0, 1, 2}, plus the
w_L = 8 fourth-cycle collision onto m^(8,2) = 9*p_L - 6:
  Delta(S_{w_L, m_k, p_L})     = 0
  Delta(S_{w_L, m_k + 1, p_L}) = w_L * (p_L - 1) * (k * p_L + 1) - p_L
where for r = 0 we set k = 1, m_1 = p_L (recovering w_L*(p_L^2 - 1) - p_L),
and for r >= 1 we set s(w_L) = 2 if even else 1, k = (w_L/s)*r + 1,
m_k = k*p_L - ((w_L-2)/s)*r.

  - G1_even_wL_factorized_cliff: w_L in {6,8,10,12}, r in {0,1,2}, p_L in {6..9}.
  - G2_odd_wL_factorized_cliff: w_L in {5,7,9,11}, r in {0,1,2}, p_L in {6..8}.
  - G3_wL8_fourth_cycle_collision: w_L = 8, m_3 = 13*p_L - 9 -> m_2 = 9*p_L - 6,
    p_L in {6..10}: checks bdiff(3*p_L-2) = sigma(8,p_L), next L_2 steps equal
    sigma(7,p_L), complementary parity offset sigma(7,p_L) + (3 - 2*(p_L mod 2))*p_L,
    next L_2 - (1 - (p_L mod 2)) steps equal sigma(9,p_L), and collision bdiff(4*p_L-3) = -Delta(m_2+1).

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


def check_cliff(tag, wL, r, pL, neg_mode, stats):
    if r == 0:
        k = 1
        m0 = pL
    else:
        if (wL & 1) == 0:
            a = wL >> 1
            b = (wL - 2) >> 1
        else:
            a = wL
            b = wL - 2
        k = a * r + 1
        m0 = k * pL - b * r
    expected_cliff = wL * (pL - 1) * (k * pL + 1) - pL
    check_case(tag + "_zero", full_diff(wL, m0, pL), 0, neg_mode, stats)
    check_case(tag + "_cliff", full_diff(wL, m0 + 1, pL), expected_cliff, neg_mode, stats)


def main():
    neg_mode = ("--negative" in sys.argv[1:])
    need = -10**9  # -inf sentinel (pure integer, zero float)
    stats = [0, 0]

    # G1: even w_L in {6, 8, 10, 12}, r in {0, 1, 2}, p_L in {6, 7, 8, 9}
    g1_stats = [0, 0]
    for wL in [6, 8, 10, 12]:
        for r in [0, 1, 2]:
            for pL in [6, 7, 8, 9]:
                check_cliff("G1_w" + str(wL) + "_r" + str(r) + "_p" + str(pL), wL, r, pL, neg_mode, g1_stats)
    stats[0] += g1_stats[0]
    stats[1] += g1_stats[1]

    # G2: odd w_L in {5, 7, 9, 11}, r in {0, 1, 2}, p_L in {6, 7, 8}
    g2_stats = [0, 0]
    for wL in [5, 7, 9, 11]:
        for r in [0, 1, 2]:
            for pL in [6, 7, 8]:
                check_cliff("G2_w" + str(wL) + "_r" + str(r) + "_p" + str(pL), wL, r, pL, neg_mode, g2_stats)
    stats[0] += g2_stats[0]
    stats[1] += g2_stats[1]

    # G3: w_L = 8 fourth-cycle collision m_3 = 13*p_L - 9 -> m_2 = 9*p_L - 6
    g3_stats = [0, 0]
    for pL in [6, 7, 8, 9, 10]:
        m3 = 13 * pL - 9
        m2 = 9 * pL - 6
        L2 = (pL >> 1) - 1
        pi_bar = 3 - ((pL & 1) << 1)
        cliff = 8 * (pL - 1) * (9 * pL + 1) - pL
        tag = "G3_p" + str(pL)
        cur = 3 * pL - 2
        check_case(tag + "_exit3", bdiff(8, m3, cur, pL), sigma(8, pL), neg_mode, g3_stats)
        for t in range(1, L2 + 1):
            cur += 1
            check_case(tag + "_r1_j" + str(cur), bdiff(8, m3, cur, pL), sigma(7, pL), neg_mode, g3_stats)
        cur += 1
        check_case(tag + "_comp_off", bdiff(8, m3, cur, pL), sigma(7, pL) + pi_bar * pL, neg_mode, g3_stats)
        r2_len = L2 - (1 - (pL & 1))
        for t in range(1, r2_len + 1):
            cur += 1
            check_case(tag + "_r2_j" + str(cur), bdiff(8, m3, cur, pL), sigma(9, pL), neg_mode, g3_stats)
        cur += 1
        check_case(tag + "_bdiff_hit", bdiff(8, m3, cur, pL), -cliff, neg_mode, g3_stats)
    stats[0] += g3_stats[0]
    stats[1] += g3_stats[1]

    print("G1_even_wL_factorized_cliff: " + str(g1_stats[0]) + "/" + str(g1_stats[1]))
    print("G2_odd_wL_factorized_cliff: " + str(g2_stats[0]) + "/" + str(g2_stats[1]))
    print("G3_wL8_fourth_cycle_collision: " + str(g3_stats[0]) + "/" + str(g3_stats[1]))
    print("TOTAL: " + str(stats[0]) + "/" + str(stats[1]) + " passing checks")

    if stats[0] == stats[1] and stats[1] > need:
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
