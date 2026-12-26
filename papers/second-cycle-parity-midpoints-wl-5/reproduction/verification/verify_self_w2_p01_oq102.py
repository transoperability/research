"""Exact pure-integer verifier for SELF-W2-P01-OQ102 (Version 1.0.0).

Certifies three exact structural laws on the left-only boundary w_R = 0
(S = <x - w_L, ..., x>, d = 2 + w_L * m, x = p_L * d + 2, e = x - d):
  - G1_wL5_m6_exit_and_second_cycle: For w_L = 5, k = 6, m_6 = 6*p_L - 3,
    p_L in {6,7,8,9,10,11}, starting at j_drop = p_L:
      (a) bdiff(p_L) = 7*p_L + 2,
      (b) next L_2 = floor(p_L/2) - 1 backward diffs equal sigma(4, p_L),
      (c) if p_L is odd, a single midpoint step equals sigma(5, p_L) = 6*p_L + 2,
      (d) next L_2 backward diffs equal sigma(6, p_L),
      (e) second-cycle exit bdiff(2*p_L - 1) = p_L + 2 and bdiff(2*p_L) = -(3*p_L - 2).
  - G2_wL6_m4_three_phase_and_exit: For w_L = 6, k = 4, m_4 = 4*p_L - 2,
    p_L in {6,7,8,9,10,11}, with j_max = floor((p_L-1)/2), j_b = j_max + 1,
    L_2 = floor(p_L/2) - 1:
      (a) Delta(S_{m_4-j}) = j * sigma(4, p_L) for j in 0..j_max,
      (b) offset Delta(S_{m_4-j_b}) - j_b*sigma(4, p_L) = (1 + 2*(p_L mod 2)) * p_L,
      (c) next L_2 backward diffs equal sigma(6, p_L) = sigma(4, p_L) + 4*p_L,
      (d) exit drop bdiff(p_L) = 3*p_L + 2 and post-drop bdiff(p_L+1) = bdiff(p_L+2) = 2.
  - G3_wL6_zero_lattice: For w_L = 6, p_L in {6,7,8,9,10}, r in {1,2,3},
    Delta(S_{(3*r+1)*p_L - 2*r}) = 0.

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


def main():
    neg_mode = ("--negative" in sys.argv[1:])
    need = -10**9  # -inf sentinel (pure integer, zero float)
    stats = [0, 0]

    # G1: w_L = 5, k = 6, m_6 = 6*p_L - 3, exit drop & second cycle
    g1_stats = [0, 0]
    for pL in [6, 7, 8, 9, 10, 11]:
        m6 = 6 * pL - 3
        L2 = (pL >> 1) - 1
        is_odd = pL & 1
        s4 = sigma(4, pL)
        s5 = sigma(5, pL)
        s6 = sigma(6, pL)
        check_case("G1_drop_p" + str(pL), bdiff(5, m6, pL, pL), 7 * pL + 2, neg_mode, g1_stats)
        cur = pL
        for t in range(1, L2 + 1):
            cur += 1
            check_case("G1_r1_p" + str(pL) + "_j" + str(cur), bdiff(5, m6, cur, pL), s4, neg_mode, g1_stats)
        if is_odd == 1:
            cur += 1
            check_case("G1_mid_p" + str(pL) + "_j" + str(cur), bdiff(5, m6, cur, pL), s5, neg_mode, g1_stats)
        for t in range(1, L2 + 1):
            cur += 1
            check_case("G1_r2_p" + str(pL) + "_j" + str(cur), bdiff(5, m6, cur, pL), s6, neg_mode, g1_stats)
        cur += 1
        check_case("G1_exit2_p" + str(pL) + "_j" + str(cur), bdiff(5, m6, cur, pL), pL + 2, neg_mode, g1_stats)
        cur += 1
        check_case("G1_neg2_p" + str(pL) + "_j" + str(cur), bdiff(5, m6, cur, pL), -(3 * pL - 2), neg_mode, g1_stats)
    stats[0] += g1_stats[0]
    stats[1] += g1_stats[1]

    # G2: w_L = 6, k = 4, m_4 = 4*p_L - 2, three-phase countdown & exit
    g2_stats = [0, 0]
    for pL in [6, 7, 8, 9, 10, 11]:
        m4 = 4 * pL - 2
        jmax = (pL - 1) >> 1
        jb = jmax + 1
        L2 = (pL >> 1) - 1
        s4 = sigma(4, pL)
        s6 = sigma(6, pL)
        pi = 1 + ((pL & 1) << 1)
        for j in range(0, jmax + 1):
            check_case("G2_p1_p" + str(pL) + "_j" + str(j), full_diff(6, m4 - j, pL), j * s4, neg_mode, g2_stats)
        off = full_diff(6, m4 - jb, pL) - jb * s4
        check_case("G2_off_p" + str(pL), off, pi * pL, neg_mode, g2_stats)
        for t in range(1, L2 + 1):
            j = jb + t
            check_case("G2_p2_p" + str(pL) + "_j" + str(j), bdiff(6, m4, j, pL), s6, neg_mode, g2_stats)
        check_case("G2_drop_p" + str(pL), bdiff(6, m4, pL, pL), 3 * pL + 2, neg_mode, g2_stats)
        check_case("G2_rec1_p" + str(pL), bdiff(6, m4, pL + 1, pL), 2, neg_mode, g2_stats)
        check_case("G2_rec2_p" + str(pL), bdiff(6, m4, pL + 2, pL), 2, neg_mode, g2_stats)
    stats[0] += g2_stats[0]
    stats[1] += g2_stats[1]

    # G3: w_L = 6, arithmetic zero lattice m = (3*r + 1)*p_L - 2*r
    g3_stats = [0, 0]
    for pL in [6, 7, 8, 9, 10]:
        for r in [1, 2, 3]:
            m = (3 * r + 1) * pL - 2 * r
            check_case("G3_p" + str(pL) + "_r" + str(r), full_diff(6, m, pL), 0, neg_mode, g3_stats)
    stats[0] += g3_stats[0]
    stats[1] += g3_stats[1]

    print("G1_wL5_m6_exit_and_second_cycle: " + str(g1_stats[0]) + "/" + str(g1_stats[1]))
    print("G2_wL6_m4_three_phase_and_exit: " + str(g2_stats[0]) + "/" + str(g2_stats[1]))
    print("G3_wL6_zero_lattice: " + str(g3_stats[0]) + "/" + str(g3_stats[1]))
    print("TOTAL: " + str(stats[0]) + "/" + str(stats[1]) + " passing checks")

    if stats[0] == stats[1] and stats[1] > need:
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
