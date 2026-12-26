"""Exact pure-integer verifier for SELF-W2-P01-OQ77 (Version 1.0.1).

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
    """Return (colen, mu, cm_type, frob, pf, e) for S_{w,2}(p, d) = <x-d, x-w, ..., x+w>, x = p*d + 2."""
    x = p * d + 2
    e = x - d
    steps = [x - w + j for j in range(2 * w + 1)]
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
            if vr - g >= tp[red(r - g + 2 * e, e)]:
                is_min = False
                break
        if is_min:
            mu += 1
    return colen, mu, cm_type, frob, pf, e


def pred_dco(w, m, k):
    q = quot(k, m)
    i = red(k, m)
    if q == 0:
        return w * m - w + 1
    sgn = -1 if (q & 1) == 1 else 1
    if i == 0:
        mag = (w - (q << 1)) * (m - 1)
        if q == 1 and (m & 1) == 0:
            mag += 1
        return sgn * mag
    mag = (w * m - w + 2) if (k & 1) == 0 else (w * m - w)
    return sgn * mag


def check_dco_family(w, m_list, delta):
    ok = 0
    for mm in m_list:
        dd = 2 - w + 2 * w * mm
        TT = dd + w
        rr0 = red(TT + 1 - 2 * mm, TT)
        half = quot(w * mm + 1, 2)
        cos = []
        for k in range(half + 1):
            co, _, _, _, _, _ = analyze_full(w, dd, 2 * TT + red(rr0 + k, TT))
            cos.append(co)
        good = (cos[0] == 0)
        for k in range(half):
            if cos[k + 1] - cos[k] != pred_dco(w, mm, k) + delta:
                good = False
                break
        if good:
            ok += 1
    return ok, len(m_list)


def check_odd_m_pf(delta):
    specs = [(2, 3), (2, 5), (2, 7),
             (4, 3), (4, 5),
             (6, 3), (6, 5),
             (8, 3), (10, 3)]
    ok = 0
    for w, mm in specs:
        dd = 2 - w + 2 * w * mm
        TT = dd + w
        rr0 = red(TT + 1 - 2 * mm, TT)
        co, mu, ty, frob, pf, e = analyze_full(w, dd, 2 * TT + red(rr0 + mm, TT))
        q_low = 3 * dd - ((mm - 1) >> 1)
        exp_pf = [q_low * e + (co - w * mm - 2 + j + delta) for j in range(w + 1)]
        exp_pf.append(3 * dd * e + 2 * co - 1 + delta)
        if ty == w + 2 and mu == 3 * w + 1 and pf == exp_pf:
            ok += 1
    return ok, len(specs)


def check_universal_apex_frob(delta):
    specs = [(2, 2), (2, 3), (2, 4),
             (4, 2), (4, 3), (4, 4),
             (6, 2), (6, 3), (6, 4),
             (8, 2), (8, 3), (8, 4)]
    ok = 0
    for w, mm in specs:
        dd = 2 - w + 2 * w * mm
        TT = dd + w
        rr0 = red(TT + 1 - 2 * mm, TT)
        co, _, _, frob, _, e = analyze_full(w, dd, 2 * TT + red(rr0 + mm, TT))
        exp_co = mm * (w * mm - w + 1)
        exp_f = 3 * dd * e + 2 * exp_co - 1
        if co == exp_co and frob == exp_f + delta:
            ok += 1
    return ok, len(specs)


def main():
    negative = ("--negative" in sys.argv[1:])
    delta = 1 if negative else 0
    gates = [
        ("G1", "Even-w dco(k) law (w=2, m=2..6)", check_dco_family(2, [2, 3, 4, 5, 6], delta)),
        ("G2", "Even-w dco(k) law (w=4, m=2..6)", check_dco_family(4, [2, 3, 4, 5, 6], delta)),
        ("G3", "Even-w dco(k) law (w=6, m=2..5)", check_dco_family(6, [2, 3, 4, 5], delta)),
        ("G4", "Even-w dco(k) law (w=8, m=2..4)", check_dco_family(8, [2, 3, 4], delta)),
        ("G5", "Odd-m apex full PF(S) law (9 apexes)", check_odd_m_pf(delta)),
        ("G6", "Universal apex F = 3de + 2co - 1", check_universal_apex_frob(delta)),
    ]
    passed = 0
    for code, label, (ok, total) in gates:
        status = "PASS" if ok == total else "FAIL"
        if status == "PASS":
            passed += 1
        sys.stdout.write(f"{code} {label}: {status} ({ok}/{total})\n")
    sys.stdout.write(f"SUMMARY: {passed}/{len(gates)} gates PASS\n")
    if passed != len(gates):
        sys.exit(1)


if __name__ == "__main__":
    main()
