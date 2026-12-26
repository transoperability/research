"""Exact pure-integer verifier for SELF-W2-P01-OQ73 (Version 1.0.1).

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


def analyze(w, d, p):
    """Return (colen, mu, cm_type) for S_{w,2}(p, d) = <x-d, x-w, ..., x+w>, x = p*d + 2."""
    x = p * d + 2
    m = x - d
    steps = [x - w + j for j in range(2 * w + 1)]
    inf = 1000000000000000000
    ap = [inf] * m
    ap[0] = 0
    pq = [(0, 0)]
    while pq:
        val, r = heap_pop(pq)
        if val != ap[r]:
            continue
        for g in steps:
            nv = val + g
            nr = red(nv, m)
            if nv < ap[nr]:
                ap[nr] = nv
                heap_push(pq, (nv, nr))
    max_ap = 0
    for a in ap:
        if a > max_ap:
            max_ap = a
    frob = max_ap - m
    pf = []
    for r in range(m):
        a = ap[r]
        is_max = True
        for g in steps:
            if a + g == ap[red(r + g, m)]:
                is_max = False
                break
        if is_max:
            pf.append(a - m)
    cm_type = len(pf)
    if cm_type == 1:
        return 0, 1, 1
    k_gens = sorted(frob - q for q in pf)
    cp = [0] * m
    for r in range(m):
        need = 0
        for k in k_gens:
            cand = ap[red(r + k, m)] - k
            if cand > need:
                need = cand
        rem = red(need, m)
        if rem <= r:
            cp[r] = need + (r - rem)
        else:
            cp[r] = need + (m - rem + r)
    tp = [inf] * m
    for r in range(m):
        yr = cp[r]
        for k in k_gens:
            v = yr + k
            t = red(r + k, m)
            if v < tp[t]:
                tp[t] = v
    colen = 0
    for r in range(m):
        colen += quot(tp[r] - ap[r], m)
    mu = 0
    for r in range(m):
        vr = tp[r]
        is_min = True
        for g in steps:
            if vr - g >= tp[red(r - g + 2 * m, m)]:
                is_min = False
                break
        if is_min:
            mu += 1
    return colen, mu, cm_type


def run_gates(negative):
    delta = 1 if negative else 0
    passed_gates = 0
    total_gates = 6

    # Gate 1: w=3, m=6 refutation of mu(mid)=22; true 11-point saturated wave
    m = 6
    d = 35
    T = 38
    r0 = 27
    mid = 19
    exp_mu6 = [8, 14, 9, 18, 9, 18, 9, 18, 9, 14, 8]
    exp_ty6 = [4, 7, 4, 7, 4, 7, 4, 7, 4, 7, 4]
    exp_co6 = [21, 43, 53, 75, 85, 107, 85, 75, 53, 43, 21]
    ok1 = 0
    for idx in range(11):
        off = idx - 5
        co, mu, ty = analyze(3, d, 2 * T + red(r0 + mid + off, T))
        if (co == exp_co6[idx] + delta and mu == exp_mu6[idx] and ty == exp_ty6[idx]):
            ok1 += 1
    g1 = (ok1 == 11)
    if g1:
        passed_gates += 1
    sys.stdout.write("GATE 1 w=3 m=6 saturated wave (11 pts): " + ("PASS" if g1 else "FAIL") + " (" + str(ok1) + "/11)\n")

    # Gate 2: w=3 standing-wave ceiling, type alternation, and (3m+4, 3m-8) step law for m=1..8
    ok2 = 0
    tot2 = 0
    for mm in range(1, 9):
        dd = 6 * mm - 1
        TT = dd + 3
        rr0 = red(TT + 1 - 2 * mm, TT)
        mmid = 3 * mm + 1
        span = mm - 1
        vals = []
        for idx in range(2 * span + 1):
            off = idx - span
            vals.append(analyze(3, dd, 2 * TT + red(rr0 + mmid + off, TT)))
        # Expected mu, type, colen
        exp_mu = []
        exp_ty = []
        for idx in range(2 * span + 1):
            dist = idx if idx <= span else (2 * span - idx)
            exp_ty.append(4 if (dist & 1) == 0 else 7)
            if dist == 0:
                exp_mu.append(8)
            elif dist == 1:
                exp_mu.append(14)
            elif (dist & 1) == 0:
                exp_mu.append(9)
            else:
                exp_mu.append(18)
        exp_co = [0] * (2 * span + 1)
        cur = 4 * mm - 3
        exp_co[0] = cur
        exp_co[2 * span] = cur
        for j in range(span):
            step = (3 * mm + 4) if (j & 1) == 0 else (3 * mm - 8)
            cur += step
            exp_co[j + 1] = cur
            exp_co[2 * span - 1 - j] = cur
        tot2 += 1
        good = True
        for idx in range(2 * span + 1):
            co, mu, ty = vals[idx]
            if not (co == exp_co[idx] + delta and mu == exp_mu[idx] and ty == exp_ty[idx]):
                good = False
                break
        if good:
            ok2 += 1
    g2 = (ok2 == tot2)
    if g2:
        passed_gates += 1
    sys.stdout.write("GATE 2 w=3 m=1..8 wave + type + step law: " + ("PASS" if g2 else "FAIL") + " (" + str(ok2) + "/" + str(tot2) + ")\n")

    # Gate 3: w=3 midpoint closed form 3m^2 - m + (5 if even else -1) for m=1..8
    ok3 = 0
    for mm in range(1, 9):
        dd = 6 * mm - 1
        TT = dd + 3
        rr0 = red(TT + 1 - 2 * mm, TT)
        mmid = 3 * mm + 1
        co, mu, ty = analyze(3, dd, 2 * TT + red(rr0 + mmid, TT))
        pred = 3 * mm * mm - mm + (5 if (mm & 1) == 0 else -1)
        if co == pred + delta:
            ok3 += 1
    g3 = (ok3 == 8)
    if g3:
        passed_gates += 1
    sys.stdout.write("GATE 3 w=3 m=1..8 midpoint closed form: " + ("PASS" if g3 else "FAIL") + " (" + str(ok3) + "/8)\n")

    # Gate 4: w=2 frozen zero r1=2 and r0=2m+3 for m=1..8
    ok4 = 0
    for mm in range(1, 9):
        dd = 4 * mm
        TT = 4 * mm + 2
        rr0 = 2 * mm + 3
        c0, mu0, t0 = analyze(2, dd, 2 * TT + rr0)
        c1, mu1, t1 = analyze(2, dd, 2 * TT + 2 + delta)
        if (c0 == 0 and mu0 == 1 and t0 == 1 and c1 == 0 and mu1 == 1 and t1 == 1):
            ok4 += 1
    g4 = (ok4 == 8)
    if g4:
        passed_gates += 1
    sys.stdout.write("GATE 4 w=2 m=1..8 frozen zero r1=2 & r0=2m+3: " + ("PASS" if g4 else "FAIL") + " (" + str(ok4) + "/8)\n")

    # Gate 5: w=2 m=7 complete half-period triangle (15 pts)
    mm = 7
    dd = 28
    TT = 30
    rr0 = 17
    Th = 15
    exp_mu7 = [1, 6, 5, 7, 5, 7, 5, 7, 7, 5, 7, 5, 7, 5, 6]
    ok5 = 0
    for k in range(Th):
        co, mu, ty = analyze(2, dd, 2 * TT + red(rr0 + k, TT))
        tri = k if k <= (Th - k) else (Th - k)
        if co == 13 * tri + delta and mu == exp_mu7[k]:
            ok5 += 1
    g5 = (ok5 == 15)
    if g5:
        passed_gates += 1
    sys.stdout.write("GATE 5 w=2 m=7 full triangle (15 pts): " + ("PASS" if g5 else "FAIL") + " (" + str(ok5) + "/15)\n")

    # Gate 6: w=2 m=2..8 hexagonal apex m(2m-1) and (5,7)/(2,4) parity law
    ok6 = 0
    for mm in range(2, 9):
        dd = 4 * mm
        TT = 4 * mm + 2
        rr0 = 2 * mm + 3
        co, mu, ty = analyze(2, dd, 2 * TT + red(rr0 + mm, TT))
        pred_co = mm * (2 * mm - 1)
        pred_mu = 5 if (mm & 1) == 0 else 7
        pred_ty = 2 if (mm & 1) == 0 else 4
        if co == pred_co + delta and mu == pred_mu and ty == pred_ty:
            ok6 += 1
    g6 = (ok6 == 7)
    if g6:
        passed_gates += 1
    sys.stdout.write("GATE 6 w=2 m=2..8 apex parity law: " + ("PASS" if g6 else "FAIL") + " (" + str(ok6) + "/7)\n")

    sys.stdout.write("TOTAL: " + str(passed_gates) + "/" + str(total_gates) + " PASS\n")
    return 0 if passed_gates == total_gates else 1


if __name__ == "__main__":
    neg = ("--negative" in sys.argv[1:])
    sys.exit(run_gates(neg))
