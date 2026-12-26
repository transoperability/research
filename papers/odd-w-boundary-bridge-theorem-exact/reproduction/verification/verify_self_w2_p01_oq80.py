"""Exact pure-integer verifier for SELF-W2-P01-OQ80 (1.0.0-rc1).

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
                heapq_push_ok = heap_push(pq, (nv, nr))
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
    span = m - 1
    offset = j - span
    if offset >= 0:
        p = (tt << 1) + red(rr0 + mmid + offset, tt)
    else:
        p = (tt << 1) + red(rr0 + mmid + tt + offset, tt)
    qfe = (d << 1) + (w - 2) * m - ((w - 5) >> 1)
    return d, tt, p, qfe


def check_gate1_inner_bridge(delta):
    """Exact inner boundary bridges at j=-1 and j=2m-1."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        for m in (2, 3, 4, 5):
            last_j = (m - 1) << 1
            d, tt, pm1, qfe = pos_p(w, m, -1)
            _, _, pr1, _ = pos_p(w, m, last_j + 1)
            dr = d - w
            rem_f = m * dr - 1 + delta
            co1, mu1, ty1, f1, pf1, e1 = analyze_full(w, d, pm1)
            cor1, mur1, tyr1, fr1, pfr1, er1 = analyze_full(w, d, pr1)
            f1_exp = (qfe - 1) * e1 + rem_f
            pf1_exp = [f1_exp - dr - (w << 1) + 1 + r for r in range(w << 1)] + [f1_exp]
            fr1_exp = (qfe + last_j + 1) * er1 + rem_f
            pfr1_exp = [(qfe + last_j + 1 - m) * er1 - tt, fr1_exp]
            total += 1
            ok1 = (ty1 == (w << 1) + 1 and mu1 == (w << 1) + 2 and co1 == m + 1 and f1 == f1_exp and pf1 == pf1_exp)
            okr1 = (tyr1 == 2 and mur1 == (w << 1) + 2 and cor1 == m + 1 and fr1 == fr1_exp and pfr1 == pfr1_exp)
            if ok1 and okr1:
                ok += 1
    return ok, total


def check_gate2_outer_boundary(delta):
    """Exact outer boundary pair at j=-2 and j=2m."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        for m in (2, 3, 4, 5):
            last_j = (m - 1) << 1
            d, _, pm2, qfe = pos_p(w, m, -2)
            _, _, pr2, _ = pos_p(w, m, last_j + 2)
            dr = d - w
            rem_f = m * dr - 1 + delta
            co_l, mu_l, ty_l, fl, pfl, el = analyze_full(w, d, pm2)
            co_r, mu_r, ty_r, fr, pfr, er = analyze_full(w, d, pr2)
            fl_exp = (qfe - 1) * el + rem_f
            ll_l = (qfe - m) * el - 1
            pfl_exp = [ll_l - (w - 2) + 1 + r for r in range(w - 2)] + [fl_exp]
            fr_exp = (qfe + last_j + 1) * er + rem_f
            pfr_exp = [fr_exp - dr - (w + 2) + 1 + r for r in range(w + 2)] + [fr_exp]
            exp_co = (w - 1) * (m - 1) + 1
            total += 1
            okl = (ty_l == w - 1 and mu_l == (w << 1) + 2 and co_l == exp_co and fl == fl_exp and pfl == pfl_exp)
            okr = (ty_r == w + 3 and mu_r == (w << 1) + 2 and co_r == exp_co and fr == fr_exp and pfr == pfr_exp)
            if okl and okr:
                ok += 1
    return ok, total


def check_gate3_quotient_plateaus(delta):
    """Frobenius quotient plateaus at (-2, -1) and (2m-1, 2m) with fixed remainder R(w,m)."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        for m in (2, 3, 4, 5):
            last_j = (m - 1) << 1
            d, _, pm2, qfe = pos_p(w, m, -2)
            _, _, pm1, _ = pos_p(w, m, -1)
            _, _, pr1, _ = pos_p(w, m, last_j + 1)
            _, _, pr2, _ = pos_p(w, m, last_j + 2)
            dr = d - w
            rem_exp = m * dr - 1 + delta
            _, _, _, fm2, _, em2 = analyze_full(w, d, pm2)
            _, _, _, fm1, _, em1 = analyze_full(w, d, pm1)
            _, _, _, fr1, _, er1 = analyze_full(w, d, pr1)
            _, _, _, fr2, _, er2 = analyze_full(w, d, pr2)
            total += 1
            left_ok = (quot(fm2, em2) == qfe - 1 and quot(fm1, em1) == qfe - 1 and red(fm2, em2) == rem_exp and red(fm1, em1) == rem_exp)
            right_ok = (quot(fr1, er1) == qfe + last_j + 1 and quot(fr2, er2) == qfe + last_j + 1 and red(fr1, er1) == rem_exp and red(fr2, er2) == rem_exp)
            if left_ok and right_ok:
                ok += 1
    return ok, total


def check_gate4_duality(delta):
    """Mirror sums t(-2)+t(2m)=2w+2, equal colengths, and colen(0)-colen(-2)=2m-2."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        for m in (2, 3, 4, 5):
            last_j = (m - 1) << 1
            d, _, pm2, _ = pos_p(w, m, -2)
            _, _, pm1, _ = pos_p(w, m, -1)
            _, _, p0, _ = pos_p(w, m, 0)
            _, _, pr1, _ = pos_p(w, m, last_j + 1)
            _, _, pr2, _ = pos_p(w, m, last_j + 2)
            co_m2, _, ty_m2, _, _, _ = analyze_full(w, d, pm2)
            co_m1, _, _, _, _, _ = analyze_full(w, d, pm1)
            co_0, _, _, _, _, _ = analyze_full(w, d, p0)
            co_r1, _, _, _, _, _ = analyze_full(w, d, pr1)
            co_r2, _, ty_r2, _, _, _ = analyze_full(w, d, pr2)
            total += 1
            if (ty_m2 + ty_r2) == ((w << 1) + 2 + delta) and co_m2 == co_r2 and co_m1 == co_r1 and (co_0 - co_m2) == ((m << 1) - 2):
                ok += 1
    return ok, total


def run(negative=False):
    delta = 1 if negative else 0
    gates = [
        ("G1_INNER_BRIDGE", check_gate1_inner_bridge(delta)),
        ("G2_OUTER_BOUNDARY", check_gate2_outer_boundary(delta)),
        ("G3_QUOTIENT_PLATEAU", check_gate3_quotient_plateaus(delta)),
        ("G4_TYPE_COLEN_DUALITY", check_gate4_duality(delta)),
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
