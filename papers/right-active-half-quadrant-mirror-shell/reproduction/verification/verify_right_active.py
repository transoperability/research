"""Exact pure-integer verifier for the Right-Active Half-Quadrant Mirror-Shell Law (Version 1.0.3).

Certifies the Right-Active Half-Quadrant Mirror-Shell Decoupling Law on the finite grid
for the Apery-representative anti-canonical-gap slice
    G_I(S) = { r in {0, ..., e - 1} : t_r <= a_r < i_r }
on S = <e, x - w_L, ..., x + w_R>, where I(S) = (S : K(S)) is the
anti-canonical ideal (distinct from the conductor D(S) = F(S) + 1 + N) and
tr(K(S)) = K(S) + I(S), across:
  - Degenerate right-only slice: w_L = 0, w_R in {1, 2, 3, 4} (constant ceiling C = 2)
  - Opposite asymmetry: w_L < w_R with (w_L, w_R) in {(1,2),(1,3),(1,4),(2,3),(2,4),(3,5)}
  - Symmetric slice: (1, 1) and (2, 2)
under d = 2 - w_R + (w_L + w_R) * m, x = p_L * d + 2, e = x - d, m in {2*p_L, 2*p_L+1, 2*p_L+2},
plus the collapse boundary at w_R = 0 for w_L in {1, 2, 3, 4}, p_L in {6, 7, 8}, m = 2*p_L,
plus Gate 6 certifying Remark 1 conductor vs. anti-canonical examples <42,49,50> and <27,31,32>.

Imports only sys. Uses zero floating-point arithmetic, zero division or modulo
operators, and zero assert statements.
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


def analyze_semigroup(wL, wR, d, pL):
    """Compute exact Apery set, Frobenius number, PF, I(S), tr(K(S)), slice gap, and |S \\ D|."""
    x = pL * d + 2
    e = x - d
    steps = [e] + [x - wL + j for j in range(wL + wR + 1)]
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
    pf.sort()
    k_gens = sorted(frob - q for q in pf)
    # Anti-canonical ideal I(S) = (S : K(S)), distinct from conductor D(S) = F(S) + 1 + N.
    ip = [0] * e
    for r in range(e):
        need = 0
        for k in k_gens:
            cand = ap[red(r + k, e)] - k
            if cand > need:
                need = cand
        rem = red(need, e)
        if rem <= r:
            ip[r] = need + (r - rem)
        else:
            ip[r] = need + (e - rem + r)
    # Trace ideal tr(K(S)) = K(S) + I(S).
    tp = [inf] * e
    for r in range(e):
        yr = ip[r]
        for k in k_gens:
            v = yr + k
            t = red(r + k, e)
            if v < tp[t]:
                tp[t] = v
    by_shell = {}
    slice_gap = 0
    full_gap = 0
    for r in range(e):
        if ip[r] > ap[r] and tp[r] == ap[r]:
            q = quot(ap[r], e)
            if q not in by_shell:
                by_shell[q] = []
            by_shell[q].append(r)
            slice_gap += 1
        diff = ip[r] - tp[r]
        if diff > 0:
            full_gap += quot(diff, e)
    # |S \ D(S)| = number of semigroup elements <= F(S)
    s_minus_d = 0
    for r in range(e):
        ar = ap[r]
        if ar <= frob:
            s_minus_d += quot(frob - ar, e) + 1
    return by_shell, slice_gap, full_gap, e, frob, pf, s_minus_d


def gap_by_shell(wL, wR, d, pL):
    by_shell, slice_gap, _, e, _, _, _ = analyze_semigroup(wL, wR, d, pL)
    return by_shell, slice_gap, e


def expected_halfquad(wL, wR, pL, m, d, e, delta):
    """Exact steady-state decoupling law for wL >= 0, wR >= 1 (m >= 2*pL)."""
    W = wL + wR
    cap = (pL - 1) * wL + 2
    low = {}
    upper = {}

    low[pL - 1] = list(range(e - (cap + delta), e))
    len_low = 1
    r = 1
    while True:
        c = cap + 1 - r * W
        if c < 1 or (pL - 1 - r) < 1:
            break
        q = pL - 1 - r
        hi = e - r * (d + wR)
        low[q] = list(range(hi - (c + delta) + 1, hi + 1))
        len_low += 1
        r += 1

    ell0 = red(cap, W) + 1
    up_base = (ell0 << 1) - 1
    s_max = m - (pL << 1) + (len_low << 1)
    pm1 = pL - 1
    if s_max >= 1:
        for s in range(1, s_max + 1):
            j = quot(s - 1, pm1)
            q = pL + s + j
            hi = W * (m - 1) + 1 + (s - 1) * (d - wL) - j * e
            cnt = min2(cap, W * (s_max - s) + up_base) + delta
            upper[q] = list(range(hi - cnt + 1, hi + 1))
    return low, upper, cap, ell0, up_base


def check_all_gates(delta):
    g1_ok = g1_tot = 0
    g2_ok = g2_tot = 0
    g3_ok = g3_tot = 0
    g4_ok = g4_tot = 0
    g5_ok = g5_tot = 0
    g6_ok = g6_tot = 0

    pairs = [
        (0, 1), (0, 2), (0, 3), (0, 4),
        (1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 5),
        (1, 1), (2, 2),
    ]
    for wL, wR in pairs:
        W = wL + wR
        for pL in (6, 7, 8):
            prev_tot = None
            for m in (2 * pL, 2 * pL + 1, 2 * pL + 2):
                d = 2 - wR + W * m
                by_shell, tot, e = gap_by_shell(wL, wR, d, pL)
                exp_low, exp_hi, cap_e, ell0, up_base = expected_halfquad(wL, wR, pL, m, d, e, delta)
                exp_keys = sorted(list(exp_low.keys()) + list(exp_hi.keys()))

                no_mult = True
                for q in by_shell:
                    if q > 0 and red(q, pL) == 0:
                        no_mult = False
                        break
                g1_tot += 1
                if no_mult and (sorted(by_shell.keys()) == exp_keys) and delta == 0:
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
                g3_tot += 1
                if hi_ok:
                    g3_ok += 1

                if prev_tot is not None:
                    g4_tot += 1
                    if (tot - prev_tot) == (cap_e + delta):
                        g4_ok += 1
                prev_tot = tot

    # Gate 5: Sharp collapse boundary at wR = 0
    for wL in (1, 2, 3, 4):
        for pL in (6, 7, 8):
            m = pL << 1
            d = 2 + wL * m
            by_shell, tot, e = gap_by_shell(wL, 0, d, pL)
            exp_low, exp_hi, cap_e, ell0, up_base = expected_halfquad(wL, 0, pL, m, d, e, 0)
            mx = 0
            for q in by_shell:
                if len(by_shell[q]) > mx:
                    mx = len(by_shell[q])
            collapsed = (tot < cap_e) and (mx < cap_e)
            if wL == 1 or wL == 2:
                collapsed = collapsed and (tot == 0)
            elif wL == 3:
                collapsed = collapsed and (mx == 1) and (tot == (pL << 1) - 4)
            elif wL == 4:
                collapsed = collapsed and (mx == 2) and (tot == (pL << 1) - 3)
            g5_tot += 1
            if delta == 0:
                if collapsed:
                    g5_ok += 1
            else:
                if not collapsed:
                    g5_ok += 1

    # Gate 6: Remark 1 conductor vs. anti-canonical examples
    # (pL=6, wL=1, wR=0, m=6) -> <42,49,50>, F=503, PF=[503], |tr(K)\I|=0, |G_I|=0, |S\D|=252
    # (pL=6, wL=1, wR=0, m=3) -> <27,31,32>, F=227, PF=[161,227], |tr(K)\I|=0, |G_I|=0, |S\D|=111
    remark_cases = [
        (1, 0, 8, 6, 42, 503, [503], 252),
        (1, 0, 5, 6, 27, 227, [161, 227], 111),
    ]
    for wL, wR, d, pL, exp_e, exp_frob, exp_pf, exp_sd in remark_cases:
        _, slice_g, full_g, e, frob, pf, sd = analyze_semigroup(wL, wR, d, pL)
        ok = (
            e == exp_e
            and frob == exp_frob + delta
            and pf == exp_pf
            and slice_g == 0
            and full_g == 0
            and sd == exp_sd
        )
        g6_tot += 1
        if ok:
            g6_ok += 1

    return [
        ("G1_halfquad_periodic_empty_keys", g1_ok, g1_tot),
        ("G2_halfquad_lower_decoupled", g2_ok, g2_tot),
        ("G3_halfquad_upper_wraparound", g3_ok, g3_tot),
        ("G4_halfquad_wL_slope", g4_ok, g4_tot),
        ("G5_wR0_collapse_boundary", g5_ok, g5_tot),
        ("G6_remark1_conductor_examples", g6_ok, g6_tot),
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
