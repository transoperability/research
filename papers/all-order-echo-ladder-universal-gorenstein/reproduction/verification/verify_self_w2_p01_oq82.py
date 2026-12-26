"""Exact pure-integer verifier for SELF-W2-P01-OQ82 (1.0.0-rc1).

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


def check_gate1_subcritical_ladder(delta):
    """Subcritical echoes 0 <= k < k* = (w-1)/2: exact PF, t, mu, colen, F."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        for m in (2, 3, 4, 5):
            d, _, _, qfe = pos_p(w, m, 0)
            dr = d - w
            rem_f = m * dr - 1 + delta
            for k in range(kstar):
                j_l = -2 - ((k * m) << 1)
                j_r = ((k + 1) * m) << 1
                _, _, pl, _ = pos_p(w, m, j_l)
                _, _, pr, _ = pos_p(w, m, j_r)
                col, mul, tyl, fl, pfl, el = analyze_full(w, d, pl)
                cor, mur, tyr, fr, pfr, er = analyze_full(w, d, pr)
                tl_exp = w - 1 - (k << 1)
                tr_exp = w + 3 + (k << 1)
                co_exp = tl_exp * (m - 1) + 1
                step_q = (m << 1) - 1
                ql_exp = qfe - 1 - k * step_q
                qr_exp = qfe + (k + 1) * step_q
                fl_exp = ql_exp * el + rem_f
                fr_exp = qr_exp * er + rem_f
                base_l = (ql_exp - m + 1) * el - (tl_exp - 1)
                pfl_exp = [base_l + r for r in range(tl_exp - 1)] + [fl_exp]
                pfr_exp = [fr_exp - dr - (tr_exp - 1) + 1 + r for r in range(tr_exp - 1)] + [fr_exp]
                total += 1
                if (
                    tyl == tl_exp
                    and tyr == tr_exp
                    and mul == (w << 1) + 2
                    and mur == (w << 1) + 2
                    and col == co_exp
                    and cor == co_exp
                    and fl == fl_exp
                    and fr == fr_exp
                    and pfl == pfl_exp
                    and pfr == pfr_exp
                ):
                    ok += 1
    return ok, total


def check_gate2_universal_gorenstein(delta):
    """Exact Gorenstein symmetry at critical echo k* = (w-1)/2 with distinct p_L < p_R."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        for m in (2, 3, 4, 5):
            d, tt, _, qfe = pos_p(w, m, 0)
            dr = d - w
            rem_f = m * dr - 1 + delta
            j_l = -2 - ((kstar * m) << 1)
            j_r = ((kstar + 1) * m) << 1
            _, _, pl, _ = pos_p(w, m, j_l)
            _, _, pr, _ = pos_p(w, m, j_r)
            col, mul, tyl, fl, pfl, el = analyze_full(w, d, pl)
            cor, mur, tyr, fr, pfr, er = analyze_full(w, d, pr)
            step_q = (m << 1) - 1
            ql_exp = qfe - 1 - kstar * step_q
            qr_exp = qfe + (kstar + 1) * step_q + 1
            fl_exp = ql_exp * el + rem_f
            fr_exp = qr_exp * er + rem_f
            total += 1
            if (
                pl != pr
                and pr - pl == tt
                and tyl == 1
                and tyr == 1
                and mul == 1
                and mur == 1
                and col == 0
                and cor == 0
                and fl == fl_exp
                and fr == fr_exp
                and pfl == [fl_exp]
                and pfr == [fr_exp]
            ):
                ok += 1
    return ok, total


def check_gate3_reflection(delta):
    """First post-critical reflection echo at k = k* + 1."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        k = kstar + 1
        for m in (2, 3, 4, 5):
            d, _, _, qfe = pos_p(w, m, 0)
            dr = d - w
            rem_f = m * dr - 1 + delta
            j_l = -2 - ((k * m) << 1)
            j_r = ((k + 1) * m) << 1
            _, _, pl, _ = pos_p(w, m, j_l)
            _, _, pr, _ = pos_p(w, m, j_r)
            col, mul, tyl, fl, _, el = analyze_full(w, d, pl)
            cor, mur, tyr, fr, _, er = analyze_full(w, d, pr)
            step_q = (m << 1) - 1
            ql_exp = qfe - 1 - kstar * step_q - (m << 1)
            qr_exp = qfe + (kstar + 2) * step_q + 1
            co_exp = (m << 1) - 1
            total += 1
            if (
                tyl == (w << 1)
                and tyr == 2
                and mul == (w << 1) + 2
                and mur == (w << 1) + 2
                and col == co_exp
                and cor == co_exp
                and quot(fl, el) == ql_exp
                and quot(fr, er) == qr_exp
                and red(fl, el) == rem_f
                and red(fr, er) == rem_f
            ):
                ok += 1
    return ok, total


def check_gate4_duality_and_lag(delta):
    """Mirror sum t_L + t_R = 2w + 2 and constant left floor-quotient lag m across ladder."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        for m in (2, 3, 4, 5):
            d, _, _, _ = pos_p(w, m, 0)
            for k in range(kstar):
                j_l = -2 - ((k * m) << 1)
                j_r = ((k + 1) * m) << 1
                _, _, pl, _ = pos_p(w, m, j_l)
                _, _, pr, _ = pos_p(w, m, j_r)
                col, _, tyl, fl, pfl, el = analyze_full(w, d, pl)
                cor, _, tyr, _, _, _ = analyze_full(w, d, pr)
                lag_l = quot(fl, el) - quot(pfl[0], el)
                total += 1
                if (
                    tyl + tyr == ((w << 1) + 2 + delta)
                    and col == cor
                    and lag_l == m
                ):
                    ok += 1
    return ok, total


def run(negative=False):
    delta = 1 if negative else 0
    gates = [
        ("G1_SUBCRITICAL_LADDER", check_gate1_subcritical_ladder(delta)),
        ("G2_UNIVERSAL_GORENSTEIN", check_gate2_universal_gorenstein(delta)),
        ("G3_POSTCRITICAL_REFLECT", check_gate3_reflection(delta)),
        ("G4_DUALITY_AND_LAG", check_gate4_duality_and_lag(delta)),
    ]
    all_ok = True
    for name, (ok, total) in gates:
        status = "PASS" if ok == total else "FAIL"
        print(f"{name}: {status} ({ok}/{total})")
        if ok != total:
            all_ok = False
    if negative:
        if all_ok:
            print("NEGATIVE_CONTROL: UNEXPECTED_PASS")
            return 0
        print("NEGATIVE_CONTROL: CAUGHT_AS_EXPECTED")
        return 1
    return 0 if all_ok else 1


if __name__ == "__main__":
    neg = len(sys.argv) > 1 and sys.argv[1] == "--negative"
    sys.exit(run(negative=neg))
