r"""Exact pure-integer verifier for SELF-W2-P01-OQ98 (Version 1.0.4).

Certifies the Bilinear Countdown Slope Law (k <= 6) on the left-only boundary
w_R = 0 (S = <e, x - w_L, ..., x>, d = 2 + w_L * m, x = p_L * d + 2, e = x - d):
  Delta_I(S) = |Tr(K(S)) \ I(S)| = sum_r floor((i_r - t_r) / e)
  sigma(k, p_L) = 2 * (k - 2) * p_L + 2
where I(S) = (S : K(S)) (computed as cp[r]) is distinct from the conductor ideal
D(S) = (S : N) = F(S) + 1 + N, and Delta_I(S) = 0 certifies Tr(K(S)) = I(S).
Verifies:
  - G1: w_L = 1, m_k = k * (p_L + 1) - 1, p_L in {6,7,8,9}, k in {2..6}, j in {0..3}
  - G2: w_L = 2, m_k = k * p_L,           p_L in {6,7,8,9}, k in {2..6}, j in {0..3}
  - G3: w_L = 3, m_4 = 4 * p_L - 1,       p_L in {6,7,8},   j in {0,1,2} -> sigma(4, p_L)
  - G4: w_L = 4, m_3 = 3 * p_L - 1,       p_L in {6,7,8},   j in {0,1,2} -> sigma(3, p_L)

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
    """Return Delta_I(S) = sum_r floor((i_r - t_r) / e) for S = <e, x - wL, ..., x>."""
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


def check_all_gates(delta):
    g1_ok = g1_tot = 0
    g2_ok = g2_tot = 0
    g3_ok = g3_tot = 0
    g4_ok = g4_tot = 0

    for pL in (6, 7, 8, 9):
        for k in (2, 3, 4, 5, 6):
            s = sigma(k, pL)
            m1 = k * (pL + 1) - 1
            m2 = k * pL
            for j in (0, 1, 2, 3):
                g1_tot += 1
                if full_diff(1, m1 - j, pL) == j * s + delta:
                    g1_ok += 1
                g2_tot += 1
                if full_diff(2, m2 - j, pL) == j * s + delta:
                    g2_ok += 1

    for pL in (6, 7, 8):
        s4 = sigma(4, pL)
        m4 = (pL << 2) - 1
        for j in (0, 1, 2):
            g3_tot += 1
            if full_diff(3, m4 - j, pL) == j * s4 + delta:
                g3_ok += 1

        s3 = sigma(3, pL)
        m3 = 3 * pL - 1
        for j in (0, 1, 2):
            g4_tot += 1
            if full_diff(4, m3 - j, pL) == j * s3 + delta:
                g4_ok += 1

    return [
        ("G1_wL1_k2_to_k6_countdown", g1_ok, g1_tot),
        ("G2_wL2_k2_to_k6_countdown", g2_ok, g2_tot),
        ("G3_wL3_k4_zero_and_slope", g3_ok, g3_tot),
        ("G4_wL4_k3_zero_and_slope", g4_ok, g4_tot),
    ]


def main():
    if sys.argv[1:] not in ([], ["--negative"]):
        print("usage: verify_self_w2_p01_oq98.py [--negative]", file=sys.stderr)
        return 2
    neg = (sys.argv[1:] == ["--negative"])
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
