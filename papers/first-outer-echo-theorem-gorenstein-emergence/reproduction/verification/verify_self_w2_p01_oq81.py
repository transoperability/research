"""Exact pure-integer verifier for SELF-W2-P01-OQ81 (1.0.2).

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
    d = 2 - w + (w << 1) * m
    tt = d + w
    rr0 = red(tt + 1 - (m << 1), tt)
    mmid = tt >> 1
    p0 = (tt << 1) + red(rr0 + mmid + tt - (m - 1), tt)
    p = p0 + j
    qfe = (d << 1) + (w - 2) * m - ((w - 5) >> 1)
    return d, tt, p, qfe


def check_gate1_echo_left(delta):
    """Exact left first outer echo at j = -(2m+2) for odd w >= 5, m >= 2."""
    ok = 0
    total = 0
    for w in (5, 7, 9):
        for m in (2, 3, 4, 5):
            d, _, pl, qfe = pos_p(w, m, -((m << 1) + 2))
            dr = d - w
            rem_f = m * dr - 1 + delta
            col, mu, tyl, fl, pfl, el = analyze_full(w, d, pl)
            fl_exp = (qfe - (m << 1)) * el + rem_f
            base_l = (qfe - 3 * m + 1) * el - (w - 4)
            pfl_exp = [base_l + r for r in range(w - 4)] + [fl_exp]
            exp_co = (w - 3) * (m - 1) + 1
            total += 1
            if (
                tyl == w - 3
                and mu == (w << 1) + 2
                and col == exp_co
                and fl == fl_exp
                and pfl == pfl_exp
            ):
                ok += 1
    return ok, total


def check_gate2_echo_right(delta):
    """Exact right first outer echo at j = 4m for odd w >= 5, m >= 2."""
    ok = 0
    total = 0
    for w in (5, 7, 9):
        for m in (2, 3, 4, 5):
            d, _, pr, qfe = pos_p(w, m, m << 2)
            dr = d - w
            rem_f = m * dr - 1 + delta
            cor, mur, tyr, fr, pfr, er = analyze_full(w, d, pr)
            fr_exp = (qfe + (m << 2) - 2) * er + rem_f
            pfr_exp = [fr_exp - dr - (w + 4) + 1 + r for r in range(w + 4)] + [fr_exp]
            exp_co = (w - 3) * (m - 1) + 1
            total += 1
            if (
                tyr == w + 5
                and mur == (w << 1) + 2
                and cor == exp_co
                and fr == fr_exp
                and pfr == pfr_exp
            ):
                ok += 1
    return ok, total


def check_gate3_w3_symmetric(delta):
    """Exact Gorenstein symmetry emergence at w = 3, j in {-(2m+2), 4m}, m >= 2."""
    ok = 0
    total = 0
    w = 3
    for m in (2, 3, 4, 5, 6):
        d, _, pl, qfe = pos_p(w, m, -((m << 1) + 2))
        _, _, pr, _ = pos_p(w, m, m << 2)
        dr = d - w
        rem_f = m * dr - 1 + delta
        col, mul, tyl, fl, pfl, el = analyze_full(w, d, pl)
        cor, mur, tyr, fr, pfr, er = analyze_full(w, d, pr)
        ql_exp = qfe - (m << 1)
        qr_exp = qfe + (m << 2) - 1
        fl_exp = ql_exp * el + rem_f
        fr_exp = qr_exp * er + rem_f
        total += 1
        okl = (pl != pr and tyl == 1 and mul == 1 and col == 0 and fl == fl_exp and pfl == [fl_exp])
        okr = (pl != pr and tyr == 1 and mur == 1 and cor == 0 and fr == fr_exp and pfr == [fr_exp])
        if okl and okr:
            ok += 1
    return ok, total


def check_gate4_shift_and_duality(delta):
    """Exact shift law from k=0 (j=-2, 2m) to k=1 (j=-(2m+2), 4m) and mirror duality."""
    ok = 0
    total = 0
    for w in (5, 7, 9):
        for m in (2, 3, 4, 5):
            d, _, pm2, _ = pos_p(w, m, -2)
            _, _, pr2, _ = pos_p(w, m, m << 1)
            _, _, pl, _ = pos_p(w, m, -((m << 1) + 2))
            _, _, pr, _ = pos_p(w, m, m << 2)
            co_m2, _, ty_m2, fm2, _, em2 = analyze_full(w, d, pm2)
            co_r2, _, ty_r2, fr2, _, er2 = analyze_full(w, d, pr2)
            co_l, _, ty_l, fl, pfl, el = analyze_full(w, d, pl)
            co_r, _, ty_r, fr, _, er = analyze_full(w, d, pr)
            dq_l = quot(fm2, em2) - quot(fl, el)
            dq_r = quot(fr, er) - quot(fr2, er2)
            lag_l = quot(fl, el) - quot(pfl[0], el)
            total += 1
            if (
                ty_l + ty_r == ((w << 1) + 2 + delta)
                and ty_m2 - ty_l == 2
                and ty_r - ty_r2 == 2
                and co_l == co_r
                and co_m2 - co_l == ((m << 1) - 2)
                and dq_l == ((m << 1) - 1)
                and dq_r == ((m << 1) - 1)
                and lag_l == m
            ):
                ok += 1
    return ok, total


def run(negative=False):
    delta = 1 if negative else 0
    gates = [
        ("G1_ECHO_LEFT", check_gate1_echo_left(delta)),
        ("G2_ECHO_RIGHT", check_gate2_echo_right(delta)),
        ("G3_W3_SYMMETRIC", check_gate3_w3_symmetric(delta)),
        ("G4_SHIFT_DUALITY", check_gate4_shift_and_duality(delta)),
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
