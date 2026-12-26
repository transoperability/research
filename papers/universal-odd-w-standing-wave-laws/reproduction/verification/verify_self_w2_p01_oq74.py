"""Exact pure-integer verifier for SELF-W2-P01-OQ74 (1.0.0-rc1).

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
            if vr - g >= tp[red(r - g + m, m)]:
                is_min = False
                break
        if is_min:
            mu += 1
    return colen, mu, cm_type


def check_odd_w_family(w, m_max, delta):
    ok = 0
    for mm in range(1, m_max + 1):
        dd = 2 - w + 2 * w * mm
        TT = dd + w
        rr0 = red(TT + 1 - 2 * mm, TT)
        mmid = quot(TT, 2)
        span = mm - 1
        vals = []
        for idx in range(2 * span + 1):
            off = idx - span
            vals.append(analyze(w, dd, 2 * TT + red(rr0 + mmid + off, TT)))
        good = True
        cur = (w + 1) * mm - w
        for idx in range(2 * span + 1):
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
            # compute expected colen via alternating steps
            exp_co = (w + 1) * mm - w
            for j in range(dist):
                exp_co += (w * mm + w + 1) if (j & 1) == 0 else (w * mm - (3 * w - 1))
            co, mu, ty = vals[idx]
            if not (co == exp_co + delta and mu == exp_mu and ty == exp_ty):
                good = False
                break
        if good:
            ok += 1
    return ok


def run_gates(negative):
    delta = 1 if negative else 0
    passed_gates = 0
    total_gates = 6

    # Gate 1: Universal odd-w wave, type, and step law for w=5, m=1..7
    ok1 = check_odd_w_family(5, 7, delta)
    g1 = (ok1 == 7)
    if g1:
        passed_gates += 1
    sys.stdout.write("GATE 1 w=5 m=1..7 universal odd-w wave/type/steps: " + ("PASS" if g1 else "FAIL") + " (" + str(ok1) + "/7)\n")

    # Gate 2: Universal odd-w wave, type, and step law for w=3, m=1..8
    ok2 = check_odd_w_family(3, 8, delta)
    g2 = (ok2 == 8)
    if g2:
        passed_gates += 1
    sys.stdout.write("GATE 2 w=3 m=1..8 universal odd-w wave/type/steps: " + ("PASS" if g2 else "FAIL") + " (" + str(ok2) + "/8)\n")

    # Gate 3: Unified odd-w midpoint closed form wm^2 - (w-2)m + (2w-1 if even else -1)
    ok3 = 0
    tot3 = 0
    for w, m_max in ((3, 8), (5, 7)):
        for mm in range(1, m_max + 1):
            tot3 += 1
            dd = 2 - w + 2 * w * mm
            TT = dd + w
            rr0 = red(TT + 1 - 2 * mm, TT)
            mmid = quot(TT, 2)
            co, mu, ty = analyze(w, dd, 2 * TT + red(rr0 + mmid, TT))
            pred = w * mm * mm - (w - 2) * mm + ((2 * w - 1) if (mm & 1) == 0 else -1)
            if co == pred + delta:
                ok3 += 1
    g3 = (ok3 == tot3)
    if g3:
        passed_gates += 1
    sys.stdout.write("GATE 3 odd-w midpoint closed form (w=3,5): " + ("PASS" if g3 else "FAIL") + " (" + str(ok3) + "/" + str(tot3) + ")\n")

    # Gate 4: Universal even-w frozen zeros r0=1-2m and r1=(w-2)m+2 for (w=4, m=1..7) & (w=6, m=1..5)
    ok4 = 0
    tot4 = 0
    for w, m_max in ((4, 7), (6, 5)):
        for mm in range(1, m_max + 1):
            tot4 += 1
            dd = 2 - w + 2 * w * mm
            TT = dd + w
            rr0 = red(TT + 1 - 2 * mm, TT)
            rr1 = red((w - 2) * mm + 2, TT)
            c0, m0, t0 = analyze(w, dd, 2 * TT + rr0)
            c1, m1, t1 = analyze(w, dd, 2 * TT + red(rr1 + delta, TT))
            if (c0 == 0 and m0 == 1 and t0 == 1 and c1 == 0 and m1 == 1 and t1 == 1):
                ok4 += 1
    g4 = (ok4 == tot4)
    if g4:
        passed_gates += 1
    sys.stdout.write("GATE 4 even-w frozen zeros (w=4,6): " + ("PASS" if g4 else "FAIL") + " (" + str(ok4) + "/" + str(tot4) + ")\n")

    # Gate 5: Universal even-w apex parity law k=m: colen=m(wm-w+1), (mu,t)=(2w+1,2) even / (3w+1,w+2) odd
    ok5 = 0
    tot5 = 0
    for w, m_max in ((2, 8), (4, 7), (6, 5)):
        for mm in range(2, m_max + 1):
            tot5 += 1
            dd = 2 - w + 2 * w * mm
            TT = dd + w
            rr0 = red(TT + 1 - 2 * mm, TT)
            co, mu, ty = analyze(w, dd, 2 * TT + red(rr0 + mm, TT))
            pred_co = mm * (w * mm - w + 1)
            pred_mu = (2 * w + 1) if (mm & 1) == 0 else (3 * w + 1)
            pred_ty = 2 if (mm & 1) == 0 else (w + 2)
            if co == pred_co + delta and mu == pred_mu and ty == pred_ty:
                ok5 += 1
    g5 = (ok5 == tot5)
    if g5:
        passed_gates += 1
    sys.stdout.write("GATE 5 even-w apex parity law (w=2,4,6): " + ("PASS" if g5 else "FAIL") + " (" + str(ok5) + "/" + str(tot5) + ")\n")

    # Gate 6: Asymmetric Cohen-Macaulay type profile at w=4, m=4 (17 pts)
    exp_co4 = [0, 13, 26, 39, 52, 45, 33, 19, 7, 7, 19, 33, 45, 52, 39, 26, 13]
    exp_mu4 = [1, 10, 9, 13, 9, 11, 15, 10, 10, 10, 10, 15, 11, 9, 13, 9, 10]
    exp_ty4 = [1, 6, 2, 6, 2, 6, 2, 6, 2, 8, 4, 8, 4, 8, 4, 8, 4]
    ok6 = 0
    for k in range(17):
        co, mu, ty = analyze(4, 30, 68 + red(27 + k, 34))
        if co == exp_co4[k] + delta and mu == exp_mu4[k] and ty == exp_ty4[k]:
            ok6 += 1
    g6 = (ok6 == 17)
    if g6:
        passed_gates += 1
    sys.stdout.write("GATE 6 w=4 m=4 asymmetric type profile (17 pts): " + ("PASS" if g6 else "FAIL") + " (" + str(ok6) + "/17)\n")

    sys.stdout.write("TOTAL: " + str(passed_gates) + "/" + str(total_gates) + " PASS\n")
    return 0 if passed_gates == total_gates else 1


if __name__ == "__main__":
    neg = ("--negative" in sys.argv[1:])
    sys.exit(run_gates(neg))
