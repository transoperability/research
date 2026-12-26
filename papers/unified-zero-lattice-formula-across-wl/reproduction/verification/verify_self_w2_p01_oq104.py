"""Exact pure-integer verifier for SELF-W2-P01-OQ104 (Version 1.0.0).

Certifies the unified zero-lattice formula across even and odd widths
w_L in {5, 6, 7, 8, 9, 10} and the universal second-cycle law for k >= 7
on the left-only boundary w_R = 0 (S = <x - w_L, ..., x>, d = 2 + w_L * m,
x = p_L * d + 2, e = x - d, sigma(k, p_L) = 2*(k-2)*p_L + 2):
  With s(w_L) = 2 if w_L is even else 1:
    k(w_L, r) = (w_L / s(w_L)) * r + 1
    m(w_L, r) = k(w_L, r) * p_L - ((w_L - 2) / s(w_L)) * r

  - G1_even_wL_zero_lattice: w_L in {6, 8, 10}, r in {1,2,3,4}, p_L in {6,7,8}.
    Verifies Delta=0, bdiff(1)=sigma(k,p_L), bdiff(p_L)=(2k-5)p_L+2,
    bdiff(p_L+1)=sigma(k-2,p_L).
  - G2_odd_wL_zero_lattice: w_L=5 (r in {1,2}), w_L=7 (r in {1,2,3}),
    w_L=9 (r in {1,2}), p_L in {6,7}. Verifies the same four conditions.
  - G3_second_cycle_universality: (w_L, k, c) in {(6,7,4), (7,8,5), (8,9,6)},
    p_L in {6,7,8,9}. Verifies bdiff(p_L)=(2k-5)p_L+2, L_2 steps at
    sigma(k-2,p_L), odd-p_L midpoint at sigma(k-1,p_L), L_2 steps at
    sigma(k,p_L), second exit bdiff(2p_L-1)=sigma(k-3,p_L), and second
    recovery bdiff(2p_L)=sigma(k-4,p_L).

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


def verify_lattice_point(tag, wL, r, pL, neg_mode, stats):
    if (wL & 1) == 0:
        a = wL >> 1
        b = (wL - 2) >> 1
    else:
        a = wL
        b = wL - 2
    k = a * r + 1
    m0 = k * pL - b * r
    check_case(tag + "_zero", full_diff(wL, m0, pL), 0, neg_mode, stats)
    check_case(tag + "_p1", bdiff(wL, m0, 1, pL), sigma(k, pL), neg_mode, stats)
    check_case(tag + "_exit", bdiff(wL, m0, pL, pL), ((k << 1) - 5) * pL + 2, neg_mode, stats)
    check_case(tag + "_rec", bdiff(wL, m0, pL + 1, pL), sigma(k - 2, pL), neg_mode, stats)


def main():
    neg_mode = ("--negative" in sys.argv[1:])
    need = -10**9  # -inf sentinel (pure integer, zero float)
    stats = [0, 0]

    # G1: even w_L in {6, 8, 10}, r in {1, 2, 3, 4}, p_L in {6, 7, 8}
    g1_stats = [0, 0]
    for wL in [6, 8, 10]:
        for r in [1, 2, 3, 4]:
            for pL in [6, 7, 8]:
                verify_lattice_point("G1_w" + str(wL) + "_r" + str(r) + "_p" + str(pL), wL, r, pL, neg_mode, g1_stats)
    stats[0] += g1_stats[0]
    stats[1] += g1_stats[1]

    # G2: odd w_L in {5, 7, 9}
    g2_stats = [0, 0]
    for wL, rs in [(5, [1, 2]), (7, [1, 2, 3]), (9, [1, 2])]:
        for r in rs:
            for pL in [6, 7]:
                verify_lattice_point("G2_w" + str(wL) + "_r" + str(r) + "_p" + str(pL), wL, r, pL, neg_mode, g2_stats)
    stats[0] += g2_stats[0]
    stats[1] += g2_stats[1]

    # G3: universal second-cycle law for k >= 7
    g3_stats = [0, 0]
    for wL, k, c in [(6, 7, 4), (7, 8, 5), (8, 9, 6)]:
        for pL in [6, 7, 8, 9]:
            m0 = k * pL - c
            L2 = (pL >> 1) - 1
            is_odd = pL & 1
            tag = "G3_w" + str(wL) + "_k" + str(k) + "_p" + str(pL)
            check_case(tag + "_exit1", bdiff(wL, m0, pL, pL), ((k << 1) - 5) * pL + 2, neg_mode, g3_stats)
            cur = pL
            for t in range(1, L2 + 1):
                cur += 1
                check_case(tag + "_r1_j" + str(cur), bdiff(wL, m0, cur, pL), sigma(k - 2, pL), neg_mode, g3_stats)
            if is_odd == 1:
                cur += 1
                check_case(tag + "_mid_j" + str(cur), bdiff(wL, m0, cur, pL), sigma(k - 1, pL), neg_mode, g3_stats)
            for t in range(1, L2 + 1):
                cur += 1
                check_case(tag + "_r2_j" + str(cur), bdiff(wL, m0, cur, pL), sigma(k, pL), neg_mode, g3_stats)
            cur += 1
            check_case(tag + "_exit2", bdiff(wL, m0, cur, pL), sigma(k - 3, pL), neg_mode, g3_stats)
            cur += 1
            check_case(tag + "_rec2", bdiff(wL, m0, cur, pL), sigma(k - 4, pL), neg_mode, g3_stats)
    stats[0] += g3_stats[0]
    stats[1] += g3_stats[1]

    print("G1_even_wL_zero_lattice: " + str(g1_stats[0]) + "/" + str(g1_stats[1]))
    print("G2_odd_wL_zero_lattice: " + str(g2_stats[0]) + "/" + str(g2_stats[1]))
    print("G3_second_cycle_universality: " + str(g3_stats[0]) + "/" + str(g3_stats[1]))
    print("TOTAL: " + str(stats[0]) + "/" + str(stats[1]) + " passing checks")

    if stats[0] == stats[1] and stats[1] > need:
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
