"""Exact pure-integer verifier for SELF-W2-P01-OQ84 (1.0.1).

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


def check_gate1_m4plus_regime(delta):
    """m >= 4 second regime: mu_R = 4w-1-2u, linear col_R with +1 boundary jump at u=w-1."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        for m in (4, 5):
            d, _, _, qfe = pos_p(w, m, 0)
            dr = d - w
            rem_f = m * dr - 1 + delta
            step_q = (m << 1) - 1
            for u in range(w):
                s = w + 1 + u
                k = kstar + s
                jr = ((k + 1) * m) << 1
                _, _, pr, _ = pos_p(w, m, jr)
                cor, mur, tyr, fr, _, er = analyze_full(w, d, pr)
                tr_exp = (u + 1) << 1
                qr_exp = qfe + (kstar + 1 + s) * step_q + 1
                fr_exp = qr_exp * er + rem_f
                mu_exp = (w << 2) - 1 - (u << 1)
                if u < w - 1:
                    co_exp = ((w + 1 + u) << 1) * (m - 1) + 3
                else:
                    co_exp = (w << 2) * (m - 1) + 4
                total += 1
                if tyr == tr_exp and mur == mu_exp and cor == co_exp and fr == fr_exp:
                    ok += 1
    return ok, total


def check_gate2_m3_tent(delta):
    """m = 3 exact palindromic tent: mu_R = 3w + 2|u-k*|, col_R = 6w + 5 - 4|u-k*|."""
    ok = 0
    total = 0
    m = 3
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        d, _, _, qfe = pos_p(w, m, 0)
        dr = d - w
        rem_f = m * dr - 1 + delta
        step_q = (m << 1) - 1
        for u in range(w):
            s = w + 1 + u
            k = kstar + s
            jr = ((k + 1) * m) << 1
            _, _, pr, _ = pos_p(w, m, jr)
            cor, mur, tyr, fr, _, er = analyze_full(w, d, pr)
            dist = abs_diff(u, kstar)
            tr_exp = (u + 1) << 1
            qr_exp = qfe + (kstar + 1 + s) * step_q + 1
            fr_exp = qr_exp * er + rem_f
            mu_exp = w + (w << 1) + (dist << 1)
            co_exp = (w << 2) + (w << 1) + 5 - (dist << 2)
            total += 1
            if tyr == tr_exp and mur == mu_exp and cor == co_exp and fr == fr_exp:
                ok += 1
    return ok, total


def check_gate3_m2_descent(delta):
    """m = 2 frozen descent: (2w+1, 2w+2) at u=0, then (2w+2, 2(w-u)+1) for 1 <= u <= w-2."""
    ok = 0
    total = 0
    m = 2
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        d, _, _, qfe = pos_p(w, m, 0)
        dr = d - w
        rem_f = m * dr - 1 + delta
        step_q = (m << 1) - 1
        for u in range(w - 1):
            s = w + 1 + u
            k = kstar + s
            jr = ((k + 1) * m) << 1
            _, _, pr, _ = pos_p(w, m, jr)
            cor, mur, tyr, fr, _, er = analyze_full(w, d, pr)
            tr_exp = (u + 1) << 1
            qr_exp = qfe + (kstar + 1 + s) * step_q + 1
            fr_exp = qr_exp * er + rem_f
            if u == 0:
                mu_exp = (w << 1) + 1
                co_exp = (w << 1) + 2
            else:
                mu_exp = (w << 1) + 2
                co_exp = ((w - u) << 1) + 1
            total += 1
            if tyr == tr_exp and mur == mu_exp and cor == co_exp and fr == fr_exp:
                ok += 1
    return ok, total


def check_gate4_slope_and_remainder(delta):
    """Constant Frobenius quotient slope 2m-1 and universal remainder R(w,m) across regime 2."""
    ok = 0
    total = 0
    for w in (3, 5, 7):
        kstar = (w - 1) >> 1
        for m in (2, 3, 4, 5):
            d, _, _, _ = pos_p(w, m, 0)
            dr = d - w
            rem_f = m * dr - 1 + delta
            step_q = (m << 1) - 1
            u_lim = w - 1 if m == 2 else w
            prev_q = None
            good = True
            for u in range(u_lim):
                s = w + 1 + u
                k = kstar + s
                jr = ((k + 1) * m) << 1
                _, _, pr, _ = pos_p(w, m, jr)
                _, _, _, fr, _, er = analyze_full(w, d, pr)
                qr = quot(fr, er)
                rr = red(fr, er)
                if rr != rem_f:
                    good = False
                if prev_q is not None and (qr - prev_q) != step_q:
                    good = False
                prev_q = qr
            total += 1
            if good:
                ok += 1
    return ok, total


def run_all(neg_mode):
    delta = 1 if neg_mode else 0
    g1_ok, g1_tot = check_gate1_m4plus_regime(delta)
    g2_ok, g2_tot = check_gate2_m3_tent(delta)
    g3_ok, g3_tot = check_gate3_m2_descent(delta)
    g4_ok, g4_tot = check_gate4_slope_and_remainder(delta)
    print(f"GATE1_M4PLUS_REGIME: {g1_ok}/{g1_tot}")
    print(f"GATE2_M3_TENT: {g2_ok}/{g2_tot}")
    print(f"GATE3_M2_DESCENT: {g3_ok}/{g3_tot}")
    print(f"GATE4_SLOPE_REMAINDER: {g4_ok}/{g4_tot}")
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
