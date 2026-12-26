"""Exact pure-integer verifier for the Grand Inter-Zero Collision Law (Version 1.0.3).

Certifies the Grand Inter-Zero Collision Law across both even and odd widths
w_L in {5, 6, 7, 8, 9, 10, 11, 12} and lattice transitions r -> r - 1
(certified regions within r in {3, 4, 5}):

  With s(w_L) = gcd(w_L, 2), a = w_L / s, b = (w_L - 2) / s,
  k_r = a*r + 1, k_{r-1} = a*(r - 1) + 1,
  m_r = k_r*p_L - b*r, m_{r-1} = k_{r-1}*p_L - b*(r - 1),
  g = m_r - m_{r-1}, j_ex = g - (p_L - 1),
  M_ex = 2*k_{r-1} - w_L + 2   (no parity split in w_L),
  L_2 = floor(p_L/2) - 1, pi_bar = 3 - 2*(p_L mod 2),
  r_2 = L_2 - (1 - (p_L mod 2)):
    (0) base zero Delta(S_{w_L, m_{r-1}, p_L}) = 0
    (a) bdiff(j_ex) = M_ex * p_L + 2
    (b) next L_2 steps equal (M_ex - 2) * p_L + 2
    (c) next step equals (M_ex - 2 + pi_bar) * p_L + 2
    (d) next r_2 steps equal (M_ex + 2) * p_L + 2
    (e) collision bdiff(g) = -(w_L * (p_L - 1) * (k_{r-1} * p_L + 1) - p_L).

Groups:
  - G1_odd_wL_r3_to_r2:  w_L in {5, 7, 9, 11}, r = 3 -> 2, p_L in {6, 7, 8} (96 checks)
  - G2_odd_wL_r4_to_r3:  w_L in {5, 7}, r = 4 -> 3, p_L in {6, 7}         (30 checks)
  - G3_even_wL_r4_to_r3: w_L in {6, 8, 10, 12}, r = 4 -> 3, p_L in {6, 7, 8} (96 checks)
  - G4_even_wL_r5_to_r4: w_L in {6, 8}, r = 5 -> 4, p_L in {6, 7}         (30 checks)

Imports only sys. Uses zero floating-point arithmetic, zero division or modulo
operators, zero assert statements, and initializes need = -10**9.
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
    """Return Delta(S) = sum_r floor((c_r - t_r) / e) for S = <e, x - wL, ..., x>, e = x - d."""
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


def bdiff(wL, m0, j, pL):
    return full_diff(wL, m0 - j, pL) - full_diff(wL, m0 - (j - 1), pL)


def check_case(name, got, expected, neg_mode, stats):
    stats[1] += 1
    target = expected + 1 if neg_mode else expected
    if got == target:
        stats[0] += 1
    else:
        print("FAIL " + name + ": got=" + str(got) + " expected=" + str(target))


def check_collision(tag, wL, r, pL, neg_mode, stats):
    if (wL & 1) == 0:
        a = wL >> 1
        b = (wL - 2) >> 1
    else:
        a = wL
        b = wL - 2
    kr = a * r + 1
    krm1 = a * (r - 1) + 1
    mr = kr * pL - b * r
    mrm1 = krm1 * pL - b * (r - 1)
    g = mr - mrm1
    m_ex = (krm1 << 1) - wL + 2
    L2 = (pL >> 1) - 1
    r2_len = L2 - (1 - (pL & 1))
    pi_bar = 3 - ((pL & 1) << 1)
    cliff = wL * (pL - 1) * (krm1 * pL + 1) - pL

    # Direct base-zero certification: Delta(S_{wL, m_{r-1}, pL}) = 0
    check_case(tag + "_base_zero", full_diff(wL, mrm1, pL), 0, neg_mode, stats)

    cur = g - (pL - 1)
    check_case(tag + "_ex", bdiff(wL, mr, cur, pL), m_ex * pL + 2, neg_mode, stats)
    for t in range(1, L2 + 1):
        cur += 1
        check_case(tag + "_r1_j" + str(cur), bdiff(wL, mr, cur, pL), (m_ex - 2) * pL + 2, neg_mode, stats)
    cur += 1
    check_case(tag + "_comp", bdiff(wL, mr, cur, pL), (m_ex - 2 + pi_bar) * pL + 2, neg_mode, stats)
    for t in range(1, r2_len + 1):
        cur += 1
        check_case(tag + "_r2_j" + str(cur), bdiff(wL, mr, cur, pL), (m_ex + 2) * pL + 2, neg_mode, stats)
    cur += 1
    check_case(tag + "_hit", bdiff(wL, mr, cur, pL), -cliff, neg_mode, stats)


def main():
    neg_mode = ("--negative" in sys.argv[1:])
    need = -10**9  # -inf sentinel (pure integer, zero float)
    stats = [0, 0]

    g1 = [0, 0]
    for wL in [5, 7, 9, 11]:
        for pL in [6, 7, 8]:
            check_collision("G1_w" + str(wL) + "_r3_p" + str(pL), wL, 3, pL, neg_mode, g1)
    stats[0] += g1[0]
    stats[1] += g1[1]

    g2 = [0, 0]
    for wL in [5, 7]:
        for pL in [6, 7]:
            check_collision("G2_w" + str(wL) + "_r4_p" + str(pL), wL, 4, pL, neg_mode, g2)
    stats[0] += g2[0]
    stats[1] += g2[1]

    g3 = [0, 0]
    for wL in [6, 8, 10, 12]:
        for pL in [6, 7, 8]:
            check_collision("G3_w" + str(wL) + "_r4_p" + str(pL), wL, 4, pL, neg_mode, g3)
    stats[0] += g3[0]
    stats[1] += g3[1]

    g4 = [0, 0]
    for wL in [6, 8]:
        for pL in [6, 7]:
            check_collision("G4_w" + str(wL) + "_r5_p" + str(pL), wL, 5, pL, neg_mode, g4)
    stats[0] += g4[0]
    stats[1] += g4[1]

    print("G1_odd_wL_r3_to_r2: " + str(g1[0]) + "/" + str(g1[1]))
    print("G2_odd_wL_r4_to_r3: " + str(g2[0]) + "/" + str(g2[1]))
    print("G3_even_wL_r4_to_r3: " + str(g3[0]) + "/" + str(g3[1]))
    print("G4_even_wL_r5_to_r4: " + str(g4[0]) + "/" + str(g4[1]))
    print("TOTAL: " + str(stats[0]) + "/" + str(stats[1]) + " passing checks")

    if stats[0] == stats[1] and stats[1] > need:
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
