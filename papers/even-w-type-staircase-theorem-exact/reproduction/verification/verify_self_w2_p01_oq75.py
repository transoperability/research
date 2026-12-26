"""Exact pure-integer verifier for SELF-W2-P01-OQ75 (1.0.0-rc1).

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
            if vr - g >= tp[red(r - g + e, e)]:
                is_min = False
                break
        if is_min:
            mu += 1
    return colen, mu, cm_type, frob, pf, e


def expected_staircase(w, m):
    s = w >> 1
    seq = [1]
    for b in range(s):
        for _ in range(m):
            seq.append(w + 2 + (b << 1))
            seq.append(2 + (b << 1))
    seq.append(1)
    return seq


def check_gate1_staircase(delta):
    specs = [(2, 2), (2, 3), (2, 4), (2, 5),
             (4, 2), (4, 3), (4, 4), (4, 5), (4, 6),
             (6, 2), (6, 3), (6, 4),
             (8, 2)]
    ok = 0
    for w, mm in specs:
        dd = 2 - w + 2 * w * mm
        TT = dd + w
        rr0 = red(TT + 1 - 2 * mm, TT)
        Th = w * mm + 1
        exp = expected_staircase(w, mm)
        good = True
        for k in range(Th + 1):
            _, _, ty, _, _, _ = analyze_full(w, dd, 2 * TT + red(rr0 + k, TT))
            if ty != exp[k] + delta:
                good = False
                break
        if good:
            ok += 1
    return ok, len(specs)


def check_gate2_canonical_gap(delta):
    specs = [(2, 2), (2, 4), (2, 6), (2, 8),
             (4, 2), (4, 4), (4, 6),
             (6, 2), (6, 4), (6, 6),
             (8, 2), (8, 4),
             (10, 2)]
    ok = 0
    for w, mm in specs:
        dd = 2 - w + 2 * w * mm
        TT = dd + w
        rr0 = red(TT + 1 - 2 * mm, TT)
        co, mu, ty, frob, pf, e = analyze_full(w, dd, 2 * TT + red(rr0 + mm, TT))
        exp_co = mm * (w * mm - w + 1)
        exp_gap = ((mm >> 1) - 1) * e + exp_co
        if ty == 2 and mu == 2 * w + 1 and co == exp_co and (frob - pf[0]) == exp_gap + delta:
            ok += 1
    return ok, len(specs)


def check_gate3_w7_wave(delta):
    w = 7
    ok = 0
    total = 6
    for mm in range(1, 7):
        dd = 2 - w + 2 * w * mm
        TT = dd + w
        rr0 = red(TT + 1 - 2 * mm, TT)
        mmid = quot(TT, 2)
        span = mm - 1
        good = True
        for idx in range(2 * span + 1):
            off = idx - span
            co, mu, ty, _, _, _ = analyze_full(w, dd, 2 * TT + red(rr0 + mmid + off, TT))
            dist = idx if idx <= span else (2 * span - idx)
            exp_ty = (w + 1) if (dist & 1) == 0 else (2 * w + 1)
            if dist == 0:
                exp_mu = 2 * w + 2
            elif dist == 1:
                exp_mu = 4 * w + 2
            elif (dist & 1) == 0:
                exp_mu = 3 * w
            else:
                exp_mu = 6 * w
            exp_co = (w + 1) * mm - w
            for j in range(dist):
                exp_co += (w * mm + w + 1) if (j & 1) == 0 else (w * mm - (3 * w - 1))
            if not (co == exp_co + delta and mu == exp_mu and ty == exp_ty):
                good = False
                break
        if good:
            ok += 1
    return ok, total


def check_gate4_w7_midpoint(delta):
    w = 7
    ok = 0
    total = 6
    for mm in range(1, 7):
        dd = 2 - w + 2 * w * mm
        TT = dd + w
        rr0 = red(TT + 1 - 2 * mm, TT)
        mmid = quot(TT, 2)
        span = mm - 1
        co, _, _, _, _, _ = analyze_full(w, dd, 2 * TT + red(rr0 + mmid, TT))
        base = w * mm * mm - (w - 2) * mm
        exp_mid = (base - 1) if (span & 1) == 0 else (base + (2 * w - 1))
        if co == exp_mid + delta:
            ok += 1
    return ok, total


def check_gate5_palindromy_and_sum(delta):
    specs = [(4, 2), (4, 3), (4, 4), (4, 5),
             (6, 2), (6, 3), (6, 4)]
    ok = 0
    for w, mm in specs:
        dd = 2 - w + 2 * w * mm
        TT = dd + w
        rr0 = red(TT + 1 - 2 * mm, TT)
        Th = w * mm + 1
        cos = []
        mus = []
        tys = []
        for k in range(Th + 1):
            co, mu, ty, _, _, _ = analyze_full(w, dd, 2 * TT + red(rr0 + k, TT))
            cos.append(co)
            mus.append(mu)
            tys.append(ty)
        good = True
        if cos[0] != 0 or cos[Th] != 0 or tys[0] != 1 or tys[Th] != 1:
            good = False
        for k in range(1, Th):
            if cos[k] != cos[Th - k] or mus[k] != mus[Th - k]:
                good = False
                break
            if tys[k] + tys[Th - k] != (2 * w + 2) + delta:
                good = False
                break
        if good:
            ok += 1
    return ok, len(specs)


def check_gate6_apex_block0(delta):
    specs = [(2, 2), (2, 3), (2, 4), (2, 5),
             (4, 2), (4, 3), (4, 4), (4, 5),
             (6, 2), (6, 3), (6, 4),
             (8, 2), (8, 3),
             (10, 2), (10, 3)]
    ok = 0
    for w, mm in specs:
        dd = 2 - w + 2 * w * mm
        TT = dd + w
        rr0 = red(TT + 1 - 2 * mm, TT)
        co, mu, ty, _, _, _ = analyze_full(w, dd, 2 * TT + red(rr0 + mm, TT))
        exp_co = mm * (w * mm - w + 1)
        if (mm & 1) == 0:
            exp_mu = 2 * w + 1
            exp_ty = 2
        else:
            exp_mu = 3 * w + 1
            exp_ty = w + 2
        if co == exp_co + delta and mu == exp_mu and ty == exp_ty:
            ok += 1
    return ok, len(specs)


def main():
    negative = ("--negative" in sys.argv[1:])
    delta = 1 if negative else 0
    gates = [
        ("G1", "Even-w type staircase law", check_gate1_staircase(delta)),
        ("G2", "Even-m apex canonical-gap law", check_gate2_canonical_gap(delta)),
        ("G3", "Odd w=7 standing-wave law", check_gate3_w7_wave(delta)),
        ("G4", "Odd w=7 midpoint formula", check_gate4_w7_midpoint(delta)),
        ("G5", "Palindromic co/mu & constant type sum", check_gate5_palindromy_and_sum(delta)),
        ("G6", "Even-w block-0 apex parity law", check_gate6_apex_block0(delta)),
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
