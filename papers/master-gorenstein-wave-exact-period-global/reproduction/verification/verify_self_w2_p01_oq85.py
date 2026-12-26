"""Exact pure-integer verifier for SELF-W2-P01-OQ85 (1.0.0-rc1).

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
    """Return (colen, mu, cm_type, frob, pf, e) for S_{w,2}(p, d) = <x-d, x-w, ..., x+w>.

    Here colen = |S \\ tr(K(S))| is the colength of the canonical trace ideal
    tr(K(S)) = K(S) + (S : K(S)), and mu is its minimal generator count.
    """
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
    qfe = (d << 1) + (w - 2) * m - ((w - 5) >> 1)
    return d, tt, p, qfe


def expected_wave(w, m, s):
    """Closed-form (mu_R, colen_R) for s in 0..m*w+1 using exact palindrome folding."""
    period = m * w + 1
    if s == 0 or s == period:
        return 1, 0
    # Fold s into the first half 1 <= sf <= floor(period / 2)
    half = period >> 1
    sf = s if s <= half else period - s
    # Block coordinates: sf - 1 = a * w + u, 0 <= u < w
    idx = sf - 1
    a = quot(idx, w)
    u = red(idx, w)
    kstar = (w - 1) >> 1
    # Check if m is odd and a == (m - 1) / 2 (central tent block)
    if (m & 1) == 1 and a == ((m - 1) >> 1):
        dist = abs_diff(u, kstar)
        mu_exp = w + (w << 1) + (dist << 1)
        co_exp = ((a * w + 1 + kstar - dist) << 1) * (m - 1) + (a << 1) + 1
        return mu_exp, co_exp
    if a == 0:
        if u < w - 1:
            return (w << 1) + 2, ((u + 1) << 1) * (m - 1) + 1
        return (w << 1) + 1, (w << 1) * (m - 1) + 2
    # Interior ascending block (a >= 1)
    mu_exp = (w << 2) - 1 - (u << 1)
    if u < w - 1:
        co_exp = ((a * w + 1 + u) << 1) * (m - 1) + (a << 1) + 1
    else:
        co_exp = (((a + 1) * w) << 1) * (m - 1) + (a << 1) + 2
    return mu_exp, co_exp


def check_all_gates(delta):
    g1_ok = g1_tot = 0  # Exact period P = m*w+1 & Gorenstein return + delta_p = m*T
    g2_ok = g2_tot = 0  # Global palindrome symmetry col(s)=col(P-s), mu(s)=mu(P-s)
    g3_ok = g3_tot = 0  # Complete closed-form block formula across every 0 <= s <= P
    g4_ok = g4_tot = 0  # Exact global peak (unique for odd m, twin for even m) + rem R(w,m)

    for w in (3, 5, 7):
        kstar = (w - 1) >> 1
        for m in (2, 3, 4, 5):
            d, tt, _, _ = pos_p(w, m, 0)
            dr = d - w
            rem_f = m * dr - 1 + delta
            period = m * w + 1
            j0 = ((kstar + 1) * m) << 1
            jend = ((kstar + 1 + period) * m) << 1
            _, _, p0, _ = pos_p(w, m, j0)
            _, _, pend, _ = pos_p(w, m, jend)
            cols = []
            mus = []
            tys = []
            all_rem_ok = True
            for s in range(period + 1):
                k = kstar + s
                jr = ((k + 1) * m) << 1
                _, _, pr, _ = pos_p(w, m, jr)
                cor, mur, tyr, fr, _, er = analyze_full(w, d, pr)
                cols.append(cor)
                mus.append(mur)
                tys.append(tyr)
                if red(fr, er) != rem_f:
                    all_rem_ok = False
                mu_exp, co_exp = expected_wave(w, m, s)
                g3_tot += 1
                if mur == mu_exp and cor == co_exp and red(fr, er) == rem_f:
                    g3_ok += 1

            # Gate 1: Period & Gorenstein return
            g1_tot += 1
            if (
                pend - p0 == m * tt
                and tys[0] == 1
                and mus[0] == 1
                and cols[0] == 0
                and tys[period] == 1
                and mus[period] == 1
                and cols[period] == 0
                and delta == 0
            ):
                g1_ok += 1

            # Gate 2: Global palindrome symmetry
            g2_tot += 1
            if cols == cols[::-1] and mus == mus[::-1] and delta == 0:
                g2_ok += 1

            # Gate 4: Global peak & universal remainder
            g4_tot += 1
            if (m & 1) == 0:
                peak_val = (m * w) * (m - 1) + m
                s1 = (m * w) >> 1
                s2 = s1 + 1
                peak_ok = (
                    cols[s1] == peak_val
                    and cols[s2] == peak_val
                    and mus[s1] == (w << 1) + 1
                    and mus[s2] == (w << 1) + 1
                    and max(cols) == peak_val
                )
            else:
                peak_val = period * (m - 1) + m
                sm = period >> 1
                peak_ok = (
                    cols[sm] == peak_val
                    and mus[sm] == w + (w << 1)
                    and max(cols) == peak_val
                )
            if peak_ok and all_rem_ok:
                g4_ok += 1

    return (g1_ok, g1_tot), (g2_ok, g2_tot), (g3_ok, g3_tot), (g4_ok, g4_tot)


def run_all(neg_mode):
    delta = 1 if neg_mode else 0
    (g1_ok, g1_tot), (g2_ok, g2_tot), (g3_ok, g3_tot), (g4_ok, g4_tot) = check_all_gates(delta)
    print(f"GATE1_PERIOD_GORENSTEIN: {g1_ok}/{g1_tot}")
    print(f"GATE2_GLOBAL_PALINDROME: {g2_ok}/{g2_tot}")
    print(f"GATE3_BLOCK_FORMULAS: {g3_ok}/{g3_tot}")
    print(f"GATE4_GLOBAL_PEAK_REM: {g4_ok}/{g4_tot}")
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
