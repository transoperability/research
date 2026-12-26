"""Exact pure-integer verifier for SELF-W2-P01-OQ79 (1.0.1).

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


def analyze_semigroup(w, d, p, with_canonical=False):
    """Compute (frob, pf, e, colen, mu) for S_{w,2}(p, d) = <x-d, x-w, ..., x+w>, x = p*d + 2."""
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
    if not with_canonical:
        return frob, pf, e, 0, 0
    if len(pf) == 1:
        return frob, pf, e, 0, 1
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
    return frob, pf, e, colen, mu


def wave_params(w, m, j):
    d = 2 - w + (w << 1) * m
    tt = d + w
    rr0 = red(tt + 1 - (m << 1), tt)
    mmid = tt >> 1
    span = m - 1
    p = (tt << 1) + red(rr0 + mmid + tt - span + j, tt)
    qfe = (d << 1) + (w - 2) * m - ((w - 5) >> 1)
    return d, tt, p, qfe


def check_gate1_full_wave_pf(delta):
    """Exact Frobenius number and complete PF(S) across all 2m-1 positions."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        for m in range(2, 7):
            span = m - 1
            for j in range((span << 1) + 1):
                d, _, p, qfe = wave_params(w, m, j)
                frob, pf, e, _, _ = analyze_semigroup(w, d, p, False)
                step_rem = d - w
                h = (j + 1) >> 1
                length = w if (j & 1) == 0 else (w << 1)
                f_exp = (qfe + j) * e + m * step_rem - 1
                low_last = (qfe + j - h) * e + (m - 1 - h) * step_rem - 1 + delta
                pf_exp = [low_last - length + 1 + r for r in range(length)] + [f_exp]
                total += 1
                if frob == f_exp and pf == pf_exp:
                    ok += 1
    return ok, total


def check_gate2_wraparound(delta):
    """Exact quotient difference q_F(j) - floor(low_last / e_j) across all 2m-1 positions."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        for m in range(2, 7):
            span = m - 1
            last_j = span << 1
            for j in range(last_j + 1):
                d, _, p, _ = wave_params(w, m, j)
                frob, pf, e, _, _ = analyze_semigroup(w, d, p, False)
                h = (j + 1) >> 1
                exp_dq = m if j >= (last_j - 1) else h
                qf = quot(frob, e)
                ql = quot(pf[-2], e)
                total += 1
                if (qf - ql) == exp_dq + delta:
                    ok += 1
    return ok, total


def check_gate3_type_mu_colen(delta):
    """Exact type, canonical minimal generator count mu, and closed-form colength."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        for m in range(2, 6):
            span = m - 1
            last_j = span << 1
            for j in range(last_j + 1):
                d, _, p, _ = wave_params(w, m, j)
                _, pf, _, colen, mu = analyze_semigroup(w, d, p, True)
                s = j if j <= span else (last_j - j)
                exp_ty = (w + 1) if (s & 1) == 0 else ((w << 1) + 1)
                if s == 0:
                    exp_mu = (w << 1) + 2
                elif s == 1:
                    exp_mu = (w << 2) + 2
                elif (s & 1) == 0:
                    exp_mu = 3 * w
                else:
                    exp_mu = 6 * w
                q = s >> 1
                eps = s & 1
                exp_co = (w + 1) * m - w + ((q * (w * m - w + 1)) << 1) + eps * (w * m + w + 1)
                total += 1
                if len(pf) == exp_ty and mu == exp_mu and colen == exp_co + delta:
                    ok += 1
    return ok, total


def check_gate4_special_cases(delta):
    """Verify j=0 edge gap = d-1 and j=m-1 midpoint type/gap match unified law."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        for m in range(2, 7):
            d, _, pe, qfe = wave_params(w, m, 0)
            fe, pfe, ee, _, _ = analyze_semigroup(w, d, pe, False)
            _, _, pm, _ = wave_params(w, m, m - 1)
            fm, pfm, em, _, _ = analyze_semigroup(w, d, pm, False)
            k = m >> 1
            exp_mid_gap = k * em + (((k + 1) * (w * m - w + 1)) << 1)
            total += 1
            if (fe - pfe[0]) == (d - 1 + delta) and (fm - pfm[-2]) == exp_mid_gap:
                ok += 1
    return ok, total


def run(negative=False):
    delta = 1 if negative else 0
    gates = [
        ("G1_FULL_WAVE_PF", check_gate1_full_wave_pf(delta)),
        ("G2_WRAPAROUND_COROLLARY", check_gate2_wraparound(delta)),
        ("G3_TYPE_MU_COLEN_WAVE", check_gate3_type_mu_colen(delta)),
        ("G4_EDGE_MIDPOINT_REDUCTION", check_gate4_special_cases(delta)),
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
