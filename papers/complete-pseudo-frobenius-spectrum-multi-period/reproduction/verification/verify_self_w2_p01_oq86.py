"""Exact pure-integer verifier for the complete pseudo-Frobenius spectrum
and multi-period invariance of the odd-w almost-interval numerical semigroup
family S_{w,2}(p_j, d) = <x_j - d, x_j - w, ..., x_j + w> (version 1.0.1).

Imports only sys. Uses zero floating-point arithmetic, zero division or
modulo operators, and zero assert statements.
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


def analyze_full(w, d, p):
    """Return (colen, mu, cm_type, frob, pf, e) for S_{w,2}(p, d) = <x-d, x-w, ..., x+w>.

    Here colen = |S \\ tr(K(S))| is the colength of the canonical trace ideal
    tr(K(S)) = K(S) + (S : K(S)) (the residue res(S) of Herzog-Hibi-Stamate),
    and mu is its minimal generator count.
    """
    x = p * d + 2
    e = x - d
    # e = x - d is omitted: e = 0 (mod e), so Apery minima are attained without it.
    steps = [x - w + j for j in range((w << 1) + 1)]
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
    cm_type = len(pf)
    if cm_type == 1:
        return 0, 1, 1, frob, pf, e
    k_gens = sorted(frob - q for q in pf)
    cp = [0] * e
    for r in range(e):
        need = 0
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
    colen = 0
    for r in range(e):
        colen += quot(tp[r] - ap[r], e)
    mu = 0
    for r in range(e):
        vr = tp[r]
        is_min = True
        for g in steps:
            idx = r - g
            while idx < 0:
                idx += e
            if vr - g >= tp[red(idx, e)]:
                is_min = False
                break
        if is_min:
            mu += 1
    return colen, mu, cm_type, frob, pf, e


def pos_p(w, m, j):
    """Strictly linear (non-modular) indexing p_j = p_0 + j."""
    d = 2 - w + (w << 1) * m
    tt = d + w
    rr0 = red(tt + 1 - (m << 1), tt)
    mmid = tt >> 1
    p0 = (tt << 1) + red(rr0 + mmid + tt - (m - 1), tt)
    p = p0 + j
    return d, tt, p


def expected_pf0(w, m, d, e, s, delta):
    """Closed-form shifted pseudo-Frobenius set PF_0(S) = {F(S) - q : q in PF(S)}."""
    period = m * w + 1
    sr = red(s, period)
    if sr == 0:
        return [delta] if delta != 0 else [0]
    idx = sr - 1
    b = quot(idx, w)
    u = red(idx, w)
    dr = d - w
    base = (m - 1 - b) * e + (m - b) * dr + delta
    return [0] + [base + h for h in range((u << 1) + 1)]


def expected_type(w, m, s, delta):
    """Closed-form Cohen-Macaulay type t_R(s) along the multi-period wave."""
    period = m * w + 1
    sr = red(s, period)
    if sr == 0:
        return 1 + delta
    idx = sr - 1
    u = red(idx, w)
    return (u << 1) + 2 + delta


def check_all_gates(delta):
    g1_ok = g1_tot = 0  # Multi-period invariance & delta_e = m*d*T
    g2_ok = g2_tot = 0  # Exact closed-form PF_0(S) = {F - q : q in PF(S)}
    g3_ok = g3_tot = 0  # Exact Cohen-Macaulay type sawtooth t_R(s)
    g4_ok = g4_tot = 0  # Dual-symmetry involution inside period 0

    configs = [
        # Original 8 configurations (with (3,4) and (5,2) extended to 6 periods)
        (3, 2, 3),
        (3, 3, 3),
        (3, 4, 6),
        (3, 5, 3),
        (5, 2, 6),
        (5, 3, 3),
        (5, 4, 2),
        (7, 2, 2),
        # Extended configurations up to w <= 11, m <= 8
        (3, 6, 3),
        (3, 8, 2),
        (5, 5, 2),
        (7, 3, 2),
        (9, 2, 3),
        (11, 2, 2),
    ]

    for w, m, num_periods in configs:
        kstar = (w - 1) >> 1
        d, tt, _ = pos_p(w, m, 0)
        dr = d - w
        period = m * w + 1
        rem_exp = m * dr - 1 + delta
        de_exp = m * d * tt + delta
        s_max = num_periods * period

        base = []
        es = []
        cols0 = []
        mus0 = []
        tys0 = []
        q0s = []
        r0s = []

        for s in range(s_max + 1):
            k = kstar + s
            jr = ((k + 1) * m) << 1
            _, _, pr = pos_p(w, m, jr)
            cor, mur, tyr, fr, pf, er = analyze_full(w, d, pr)
            rem = red(fr, er)
            es.append(er)

            # Gate 2: Closed-form PF_0(S)
            pf0_got = sorted(fr - q for q in pf)
            pf0_exp = expected_pf0(w, m, d, er, s, delta)
            g2_tot += 1
            if pf0_got == pf0_exp:
                g2_ok += 1

            # Gate 3: Sawtooth Cohen-Macaulay type
            g3_tot += 1
            if tyr == expected_type(w, m, s, delta):
                g3_ok += 1

            if s < period:
                base.append((cor, mur, tyr, rem))
                cols0.append(cor)
                mus0.append(mur)
                tys0.append(tyr)
                if s == 0:
                    q0s.append(0)
                    r0s.append(0)
                else:
                    idx = s - 1
                    b = quot(idx, w)
                    q0s.append(m - 1 - b)
                    r0s.append((m - b) * dr)
            else:
                sr = red(s, period)
                b_co, b_mu, b_ty, b_rem = base[sr]
                g1_tot += 1
                if (
                    cor == b_co
                    and mur == b_mu
                    and tyr == b_ty
                    and rem == b_rem
                    and rem == rem_exp
                    and er - es[s - period] == de_exp
                ):
                    g1_ok += 1

        # Gate 4: Dual-symmetry involution for 1 <= s <= P - 1
        for s in range(1, period):
            sp = period - s
            g4_tot += 1
            if (
                cols0[s] == cols0[sp]
                and mus0[s] == mus0[sp]
                and tys0[s] + tys0[sp] == (w << 1) + 2 + delta
                and q0s[s] + q0s[sp] == m - 1
                and r0s[s] + r0s[sp] == (m + 1) * dr
            ):
                g4_ok += 1

    return (g1_ok, g1_tot), (g2_ok, g2_tot), (g3_ok, g3_tot), (g4_ok, g4_tot)


def run_all(neg_mode):
    delta = 1 if neg_mode else 0
    (g1_ok, g1_tot), (g2_ok, g2_tot), (g3_ok, g3_tot), (g4_ok, g4_tot) = check_all_gates(delta)
    print(f"GATE1_MULTI_PERIOD: {g1_ok}/{g1_tot}")
    print(f"GATE2_PF0_SPECTRUM: {g2_ok}/{g2_tot}")
    print(f"GATE3_TYPE_SAWTOOTH: {g3_ok}/{g3_tot}")
    print(f"GATE4_DUAL_INVOLUTION: {g4_ok}/{g4_tot}")
    total_ok = g1_ok + g2_ok + g3_ok + g4_ok
    total_all = g1_tot + g2_tot + g3_tot + g4_tot
    print(f"TOTAL_PASS: {total_ok}/{total_all}")
    if total_ok == total_all:
        print("RESULT: PASS")
        return 0
    print("RESULT: FAIL")
    return 1


def main():
    args = sys.argv[1:]
    if args not in ([], ["--negative"]):
        print(f"ERROR: unrecognized argument: {' '.join(args)}", file=sys.stderr)
        sys.exit(2)
    sys.exit(run_all(args == ["--negative"]))


if __name__ == "__main__":
    main()
