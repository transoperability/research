r"""Exact pure-integer verifier for SELF-W2-P01-OQ97 (Version 1.0.3).

Certifies the Periodic Inverse-Canonical-Gap Zeros and Sawtooth Countdowns on the
left-only boundary w_R = 0 (S = <e, x - w_L, ..., x>, d = 2 + w_L * m, x = p_L * d + 2,
e = x - d) for w_L in {1, 2} and p_L in {6, 7, 8, 9}.

Distinguishes explicitly between:
  - Anti-canonical ideal: I(S) = (S : K(S)) (computed as cp[r] below), distinct from
    the conductor ideal D(S) = (S : N) = F(S) + 1 + N.
  - Apéry-slice count: |G_Ap(S)| = |{r : t_r <= a_r < i_r}|
  - Anti-canonical-gap cardinality: Delta_I(S) = |Tr(K(S)) \ I(S)| = sum_r floor((i_r - t_r) / e)
    where Delta_I(S) = 0 certifies Tr(K(S)) = I(S) (inverse-canonical-gap zero;
    does NOT by itself certify the nearly Gorenstein condition S \ {0} <= Tr(K(S))).

Imports only sys. Uses zero floating-point arithmetic, zero division or modulo
operators, zero assert statements, and initializes need = -inf in canonical-ideal
computation.
"""
import sys


def red(a, m):
    """Return a mod m for integers a (possibly negative) and m > 0 via bit shifts."""
    if a < 0:
        # shift up by a power-of-two multiple of m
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


def trace_metrics(wL, m, pL):
    """Return (ap_slice_gap, full_ideal_diff) for S = <x - wL, ..., x>."""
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
    ap_slice = 0
    full_diff = 0
    for r in range(e):
        if tp[r] < cp[r]:
            full_diff += quot(cp[r] - tp[r], e)
        if cp[r] > ap[r] and tp[r] == ap[r]:
            ap_slice += 1
    return ap_slice, full_diff


def check_all_gates(delta):
    g1_ok = g1_tot = 0  # wL = 1 periodic zeros: m = k*(pL + 1) - 1, k = 1..4
    g2_ok = g2_tot = 0  # wL = 2 periodic zeros: m = k*pL, k = 1..4
    g3_ok = g3_tot = 0  # k = 2 countdown: Delta = 2*j at m2 - j, j = 0..3
    g4_ok = g4_tot = 0  # k = 3 countdown: Delta = j*(2*pL + 2) at m3 - j, j = 0..3
    g5_ok = g5_tot = 0  # k = 2 spike at m2 + 1: exact |G_Ap| and Delta(S)

    for pL in (6, 7, 8, 9):
        for k in (1, 2, 3, 4):
            m1 = k * (pL + 1) - 1
            _, fd1 = trace_metrics(1, m1, pL)
            g1_tot += 1
            if fd1 == delta:
                g1_ok += 1

            m2 = k * pL
            _, fd2 = trace_metrics(2, m2, pL)
            g2_tot += 1
            if fd2 == delta:
                g2_ok += 1

        for wL in (1, 2):
            m2 = ((pL << 1) + 1) if wL == 1 else (pL << 1)
            m3 = (3 * pL + 2) if wL == 1 else (3 * pL)
            for j in (0, 1, 2, 3):
                _, fd_c2 = trace_metrics(wL, m2 - j, pL)
                g3_tot += 1
                if fd_c2 == (j << 1) + delta:
                    g3_ok += 1

                _, fd_c3 = trace_metrics(wL, m3 - j, pL)
                g4_tot += 1
                if fd_c3 == j * ((pL << 1) + 2) + delta:
                    g4_ok += 1

            sl_sp, fd_sp = trace_metrics(wL, m2 + 1, pL)
            exp_sl = (pL << 1) - 4 + delta
            if wL == 1:
                exp_fd = (pL << 1) * (pL - 2) + delta
            else:
                exp_fd = 4 * pL * pL - 4 * pL - 2 + delta
            g5_tot += 1
            if sl_sp == exp_sl and fd_sp == exp_fd:
                g5_ok += 1

    return [
        ("G1_wL1_inverse_canonical_gap_zeros", g1_ok, g1_tot),
        ("G2_wL2_inverse_canonical_gap_zeros", g2_ok, g2_tot),
        ("G3_k2_sawtooth_countdown", g3_ok, g3_tot),
        ("G4_k3_sawtooth_countdown", g4_ok, g4_tot),
        ("G5_k2_post_zero_spike", g5_ok, g5_tot),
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
