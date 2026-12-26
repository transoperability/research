"""Exact pure-integer verifier for SELF-W2-P01-OQ87 (1.0.0-rc1).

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


def abs_diff(a, b):
    return a - b if a >= b else b - a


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
    """Return (colen, mu, cm_type, frob, pf, e) for S_{w,2}(p, d) = <x-d, x-w, ..., x+w>."""
    x = p * d + 2
    e = x - d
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
            if vr - g >= tp[red(r - g + e, e)]:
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


def expected_block_wave(w, m, s):
    """Closed-form (mu_R, colen_R) at right-ladder phase s."""
    period = m * w + 1
    sr = red(s, period)
    if sr == 0:
        return 1, 0
    half = period >> 1
    sf = sr if sr <= half else period - sr
    idx = sf - 1
    a = quot(idx, w)
    u = red(idx, w)
    kstar = (w - 1) >> 1
    if (m & 1) == 1 and a == ((m - 1) >> 1):
        dist = abs_diff(u, kstar)
        return w + (w << 1) + (dist << 1), ((a * w + 1 + kstar - dist) << 1) * (m - 1) + (a << 1) + 1
    if a == 0:
        if u < w - 1:
            return (w << 1) + 2, ((u + 1) << 1) * (m - 1) + 1
        return (w << 1) + 1, (w << 1) * (m - 1) + 2
    mu_exp = (w << 2) - 1 - (u << 1)
    if u < w - 1:
        co_exp = ((a * w + 1 + u) << 1) * (m - 1) + (a << 1) + 1
    else:
        co_exp = (((a + 1) * w) << 1) * (m - 1) + (a << 1) + 2
    return mu_exp, co_exp


def expected_pf0(w, m, d, e, s):
    """Closed-form shifted pseudo-Frobenius set PF_0(S) at right-ladder phase s."""
    period = m * w + 1
    sr = red(s, period)
    if sr == 0:
        return [0]
    idx = sr - 1
    b = quot(idx, w)
    u = red(idx, w)
    dr = d - w
    base = (m - 1 - b) * e + (m - b) * dr
    return [0] + [base + h for h in range((u << 1) + 1)]


def expected_type(w, m, s):
    period = m * w + 1
    sr = red(s, period)
    if sr == 0:
        return 1
    idx = sr - 1
    u = red(idx, w)
    return (u << 1) + 2


def check_all_gates(delta):
    g1_ok = g1_tot = 0  # Phase-map unification (mu, t, rem, PF_0) across all p_L > 1
    g2_ok = g2_tot = 0  # Boundary & Gorenstein reachability (m=2 vs m>=3)
    g3_ok = g3_tot = 0  # Interior wave exactness for colen_L
    g4_ok = g4_tot = 0  # Colength saturation law at universal boundary p_L = 7 (m>=5)

    for w in (3, 5, 7):
        kstar = (w - 1) >> 1
        for m in (2, 3, 4, 5, 6, 7):
            d, _, _ = pos_p(w, m, 0)
            dr = d - w
            period = m * w + 1
            rem_exp = m * dr - 1 + delta

            s_l = 0
            max_sl = -1
            p_last = -1
            gor_reached = False
            while True:
                k = kstar + s_l
                jl = -(k * m << 1)
                _, _, pl = pos_p(w, m, jl)
                if pl <= 1:
                    break
                max_sl = s_l
                p_last = pl
                sr = red((period << 4) - w - s_l, period)
                col, mu, t, f, pf, e = analyze_full(w, d, pl)
                mu_e, co_e = expected_block_wave(w, m, sr)
                t_e = expected_type(w, m, sr)
                pf0_got = sorted(f - q for q in pf)
                pf0_exp = expected_pf0(w, m, d, e, sr)

                # Gate 1: Universal phase-map unification for (mu, t, rem, PF_0)
                g1_tot += 1
                if mu == mu_e and t == t_e and red(f, e) == red(rem_exp, e) and pf0_got == pf0_exp:
                    g1_ok += 1

                if t == 1 and mu == 1 and col == 0:
                    gor_reached = True

                # Gate 3: Exact colen_L everywhere except p_L = 7 with m >= 5
                if not (pl == 7 and m >= 5):
                    g3_tot += 1
                    if col == co_e + delta:
                        g3_ok += 1

                s_l += 1

            # Gate 2: Boundary & Gorenstein reachability
            g2_tot += 1
            if m == 2:
                sl_gor = w + 1
                _, _, pg = pos_p(w, m, -((kstar + sl_gor) * m << 1))
                b_ok = (
                    max_sl == (w << 1)
                    and p_last == 3
                    and pg == (w << 2) - 1
                    and gor_reached
                    and delta == 0
                )
            else:
                sl_gor = (m - 1) * w + 1
                _, _, pg = pos_p(w, m, -((kstar + sl_gor) * m << 1))
                b_ok = (
                    max_sl == (w << 1) - 1
                    and p_last == 7
                    and pg < 1
                    and (not gor_reached)
                    and delta == 0
                )
            if b_ok:
                g2_ok += 1

    # Gate 4: Exact saturation law at p_L = 7 for (w, m) in {3,5,7,9} x {5,6,7,8,9}
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        for m in (5, 6, 7, 8, 9):
            d, _, _ = pos_p(w, m, 0)
            period = m * w + 1
            s_l = (w << 1) - 1
            k = kstar + s_l
            _, _, pl = pos_p(w, m, -(k * m << 1))
            sr = red((period << 4) - w - s_l, period)
            col, mu, t, f, pf, e = analyze_full(w, d, pl)
            mu_e, co_e = expected_block_wave(w, m, sr)
            t_e = expected_type(w, m, sr)
            pf0_ok = sorted(f - q for q in pf) == expected_pf0(w, m, d, e, sr)
            if m == 5:
                sat_exp = (w << 3) + (w << 2) + 17 + delta
                def_exp = (w << 2) + 4 - delta
            else:
                sat_exp = (w << 4) + (w << 1) - 1 + delta
                def_exp = ((w << 2) + (w << 1) - 2) * (m - 4) - delta
            g4_tot += 1
            if (
                pl == 7
                and col == sat_exp
                and co_e - col == def_exp
                and mu == mu_e
                and t == t_e
                and pf0_ok
            ):
                g4_ok += 1

    return (g1_ok, g1_tot), (g2_ok, g2_tot), (g3_ok, g3_tot), (g4_ok, g4_tot)


def run_all(neg_mode):
    delta = 1 if neg_mode else 0
    (g1_ok, g1_tot), (g2_ok, g2_tot), (g3_ok, g3_tot), (g4_ok, g4_tot) = check_all_gates(delta)
    print(f"GATE1_UNIFIED_PHASE_MAP: {g1_ok}/{g1_tot}")
    print(f"GATE2_BOUNDARY_GORENSTEIN: {g2_ok}/{g2_tot}")
    print(f"GATE3_INTERIOR_COLEN: {g3_ok}/{g3_tot}")
    print(f"GATE4_SATURATION_P7: {g4_ok}/{g4_tot}")
    total_ok = g1_ok + g2_ok + g3_ok + g4_ok
    total_all = g1_tot + g2_tot + g3_tot + g4_tot
    print(f"TOTAL_PASS: {total_ok}/{total_all}")
    if total_ok == total_all:
        print("RESULT: PASS")
        return 0
    print("RESULT: FAIL")
    return 1


def main():
    neg_mode = "--negative" in sys.argv[1:]
    sys.exit(run_all(neg_mode))


if __name__ == "__main__":
    main()
