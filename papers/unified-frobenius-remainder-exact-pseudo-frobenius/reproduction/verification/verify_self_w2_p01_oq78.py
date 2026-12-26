"""Exact pure-integer verifier for SELF-W2-P01-OQ78 (1.0.0-rc1).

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


def analyze_pf(w, d, p):
    """Return (frob, pf, e) for S_{w,2}(p, d) = <x-d, x-w, ..., x+w>, x = p*d + 2."""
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
    return frob, pf, e


def odd_w_params(w, m):
    d = 2 - w + (w << 1) * m
    tt = d + w
    rr0 = red(tt + 1 - (m << 1), tt)
    mmid = tt >> 1
    span = m - 1
    pe = (tt << 1) + red(rr0 + mmid + tt - span, tt)
    pm = (tt << 1) + red(rr0 + mmid, tt)
    return d, tt, pe, pm


def check_gate1_unified_remainder(delta):
    """Universal Frobenius remainder r(F) = 2*m*(w*m - w + 1) - 1 for even apex and odd wave."""
    ok = 0
    total = 0
    # Even-w apexes
    for w in (2, 4, 6, 8):
        for m in (2, 3, 4):
            d = 2 - w + (w << 1) * m
            tt = d + w
            rr0 = red(tt + 1 - (m << 1), tt)
            k_apex = (w >> 1) * m + 1
            pa = (tt << 1) + red(rr0 + k_apex, tt)
            frob, _, e = analyze_pf(w, d, pa)
            r_exp = ((m * (w * m - w + 1)) << 1) - 1
            total += 1
            if red(frob, e) == r_exp + delta:
                ok += 1
    # Odd-w edge and midpoint
    for w in (3, 5, 7, 9):
        for m in range(2, 7):
            d, _, pe, pm = odd_w_params(w, m)
            r_exp = ((m * (w * m - w + 1)) << 1) - 1
            fe, _, ee = analyze_pf(w, d, pe)
            fm, _, em = analyze_pf(w, d, pm)
            total += 2
            if red(fe, ee) == r_exp + delta:
                ok += 1
            if red(fm, em) == r_exp + delta:
                ok += 1
    return ok, total


def check_gate2_odd_edge(delta):
    """Exact odd-w edge Frobenius number and full single-quotient PF set."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9, 11):
        for m in range(2, 9):
            d, _, pe, _ = odd_w_params(w, m)
            fe, pfe, ee = analyze_pf(w, d, pe)
            q_exp = (d << 1) + (w - 2) * m - ((w - 5) >> 1)
            r_exp = ((m * (w * m - w + 1)) << 1) - 1
            f_exp = q_exp * ee + r_exp + delta
            pf_exp = [q_exp * ee + (r_exp - d + 1 + j) for j in range(w)] + [f_exp]
            total += 1
            if fe == f_exp and pfe == pf_exp:
                ok += 1
    return ok, total


def check_gate3_odd_midpoint(delta):
    """Exact odd-w midpoint Frobenius number and consecutive lower PF block."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9, 11):
        for m in range(2, 9):
            d, _, _, pm = odd_w_params(w, m)
            fm, pfm, em = analyze_pf(w, d, pm)
            q_edge = (d << 1) + (w - 2) * m - ((w - 5) >> 1)
            q_mid = q_edge + (m - 1)
            r_exp = ((m * (w * m - w + 1)) << 1) - 1
            f_exp = q_mid * em + r_exp + delta
            delta_m = 1 if (m & 1) == 1 else 2
            k = m >> 1
            gap_last = k * em + (((k + 1) * (w * m - w + 1)) << 1)
            low_last = (q_mid * em + r_exp) - gap_last
            length = w * delta_m
            pf_exp = [low_last - length + 1 + j for j in range(length)] + [f_exp]
            total += 1
            if fm == f_exp and pfm == pf_exp:
                ok += 1
    return ok, total


def check_gate4_canonical_gaps(delta):
    """Edge gap = d - 1 independent of e; midpoint gap matches unified formula."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9, 11):
        for m in range(2, 9):
            d, _, pe, pm = odd_w_params(w, m)
            fe, pfe, _ = analyze_pf(w, d, pe)
            fm, pfm, em = analyze_pf(w, d, pm)
            k = m >> 1
            exp_mid_gap = k * em + (((k + 1) * (w * m - w + 1)) << 1)
            total += 1
            if (fe - pfe[0]) == (d - 1 + delta) and (fm - pfm[-2]) == exp_mid_gap:
                ok += 1
    return ok, total


def check_gate5_separation_and_wrap(delta):
    """Verify q_mid - q_edge = m - 1 and m=2 quotient wraparound q_mid - q_low = 2."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9, 11):
        for m in range(2, 9):
            d, _, pe, pm = odd_w_params(w, m)
            fe, _, ee = analyze_pf(w, d, pe)
            fm, pfm, em = analyze_pf(w, d, pm)
            qe = quot(fe, ee)
            qm = quot(fm, em)
            ql = quot(pfm[-2], em)
            exp_dq = 2 if m == 2 else (m >> 1)
            total += 1
            if (qm - qe) == (m - 1 + delta) and (qm - ql) == exp_dq:
                ok += 1
    return ok, total


def run(negative=False):
    delta = 1 if negative else 0
    gates = [
        ("G1_UNIFIED_REMAINDER", check_gate1_unified_remainder(delta)),
        ("G2_ODD_EDGE_PF", check_gate2_odd_edge(delta)),
        ("G3_ODD_MIDPOINT_PF", check_gate3_odd_midpoint(delta)),
        ("G4_CANONICAL_GAPS", check_gate4_canonical_gaps(delta)),
        ("G5_SEPARATION_AND_WRAP", check_gate5_separation_and_wrap(delta)),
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
