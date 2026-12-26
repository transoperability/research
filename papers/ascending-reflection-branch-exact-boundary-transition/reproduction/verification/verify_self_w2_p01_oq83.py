"""Exact pure-integer verifier for SELF-W2-P01-OQ83 (1.0.0-rc1).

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


def check_gate1_interior_ascending(delta):
    """Interior ascending branch 1 <= s <= w - 1: swapped PF blocks, mu=2w+2, colen=2s(m-1)+1."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        for m in (2, 3, 4, 5):
            d, _, _, qfe = pos_p(w, m, 0)
            dr = d - w
            rem_f = m * dr - 1 + delta
            step_q = (m << 1) - 1
            for s in range(1, w):
                k = kstar + s
                j_l = -2 - ((k * m) << 1)
                j_r = ((k + 1) * m) << 1
                _, _, pl, _ = pos_p(w, m, j_l)
                _, _, pr, _ = pos_p(w, m, j_r)
                col, mul, tyl, fl, pfl, el = analyze_full(w, d, pl)
                cor, mur, tyr, fr, pfr, er = analyze_full(w, d, pr)
                tl_exp = (w << 1) + 2 - (s << 1)
                tr_exp = s << 1
                co_exp = tr_exp * (m - 1) + 1
                ql_exp = qfe - 1 - kstar * step_q - (m << 1) - (s - 1) * step_q
                qr_exp = qfe + (kstar + 1 + s) * step_q + 1
                fl_exp = ql_exp * el + rem_f
                fr_exp = qr_exp * er + rem_f
                pfl_exp = [fl_exp - dr - (tl_exp - 2) + r for r in range(tl_exp - 1)] + [fl_exp]
                base_r = (qr_exp - m + 1) * er - (tr_exp - 1)
                pfr_exp = [base_r + r for r in range(tr_exp - 1)] + [fr_exp]
                total += 1
                if (
                    tyl == tl_exp
                    and tyr == tr_exp
                    and tyl + tyr == (w << 1) + 2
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


def check_gate2_boundary_transition(delta):
    """Upper boundary echo s = w (k = k* + w): mu drops to 2w+1, colen jumps to 2w(m-1)+2."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        s = w
        for m in (2, 3, 4, 5):
            d, _, _, qfe = pos_p(w, m, 0)
            dr = d - w
            rem_f = m * dr - 1 + delta
            step_q = (m << 1) - 1
            k = kstar + s
            j_l = -2 - ((k * m) << 1)
            j_r = ((k + 1) * m) << 1
            _, _, pl, _ = pos_p(w, m, j_l)
            _, _, pr, _ = pos_p(w, m, j_r)
            col, mul, tyl, fl, pfl, el = analyze_full(w, d, pl)
            cor, mur, tyr, fr, pfr, er = analyze_full(w, d, pr)
            tl_exp = 2
            tr_exp = w << 1
            co_exp = tr_exp * (m - 1) + 2
            ql_exp = qfe - 1 - kstar * step_q - (m << 1) - (s - 1) * step_q
            qr_exp = qfe + (kstar + 1 + s) * step_q + 1
            fl_exp = ql_exp * el + rem_f
            fr_exp = qr_exp * er + rem_f
            pfl_exp = [fl_exp - dr, fl_exp]
            base_r = (qr_exp - m + 1) * er - (tr_exp - 1)
            pfr_exp = [base_r + r for r in range(tr_exp - 1)] + [fr_exp]
            total += 1
            if (
                tyl == tl_exp
                and tyr == tr_exp
                and mul == (w << 1) + 1
                and mur == (w << 1) + 1
                and col == co_exp
                and cor == co_exp
                and fl == fl_exp
                and fr == fr_exp
                and pfl == pfl_exp
                and pfr == pfr_exp
            ):
                ok += 1
    return ok, total


def check_gate3_breakdown_wall(delta):
    """Breakdown at s = w + 1: type resets to (2w, 2), mu=2w+1 (m=2) or 4w-1 (m>=3)."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        s = w + 1
        for m in (2, 3, 4):
            d, _, _, qfe = pos_p(w, m, 0)
            dr = d - w
            rem_f = m * dr - 1 + delta
            step_q = (m << 1) - 1
            k = kstar + s
            j_l = -2 - ((k * m) << 1)
            j_r = ((k + 1) * m) << 1
            _, _, pl, _ = pos_p(w, m, j_l)
            _, _, pr, _ = pos_p(w, m, j_r)
            col, mul, tyl, fl, pfl, el = analyze_full(w, d, pl)
            cor, mur, tyr, fr, pfr, er = analyze_full(w, d, pr)
            ql_exp = qfe - 1 - kstar * step_q - (m << 1) - (s - 1) * step_q
            qr_exp = qfe + (kstar + 1 + s) * step_q + 1
            fl_exp = ql_exp * el + rem_f
            fr_exp = qr_exp * er + rem_f
            if m == 2:
                mu_exp = (w << 1) + 1
                co_exp = (w << 1) * (m - 1) + 2
            else:
                mu_exp = (w << 2) - 1
                co_exp = ((w + 1) << 1) * (m - 1) + 3
            # Check actual failure of swapped PF law on right branch (m >= 2)
            base_r = (qr_exp - m + 1) * er - (2 - 1)
            pfr_swapped = [base_r, fr_exp]
            total += 1
            if (
                tyl == (w << 1)
                and tyr == 2
                and mul == mu_exp
                and mur == mu_exp
                and col == cor
                and col == co_exp
                and fl == fl_exp
                and fr == fr_exp
                and pfr != pfr_swapped
            ):
                ok += 1
    return ok, total


def check_gate4_colength_steps(delta):
    """Exact colength increments across critical Gorenstein -> s=1..w-1 -> s=w."""
    ok = 0
    total = 0
    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        for m in (2, 3, 4, 5):
            d, tt, _, _ = pos_p(w, m, 0)
            # Critical Gorenstein anchor (s = 0)
            jl0 = -2 - ((kstar * m) << 1)
            jr0 = ((kstar + 1) * m) << 1
            _, _, pl0, _ = pos_p(w, m, jl0)
            _, _, pr0, _ = pos_p(w, m, jr0)
            c0, _, t0, _, _, _ = analyze_full(w, d, pl0)
            cr0, _, tr0, _, _, _ = analyze_full(w, d, pr0)
            prev_c = c0
            good = (pr0 - pl0 == tt and t0 == 1 and tr0 == 1 and c0 == 0 and cr0 == 0)
            for s in range(1, w + 1):
                k = kstar + s
                jr = ((k + 1) * m) << 1
                _, _, pr, _ = pos_p(w, m, jr)
                cs, _, _, _, _, _ = analyze_full(w, d, pr)
                diff = cs - prev_c
                if s == 1:
                    expected_diff = (m << 1) - 1 + delta
                elif s < w:
                    expected_diff = (m << 1) - 2 + delta
                else:
                    expected_diff = (m << 1) - 1 + delta
                if diff != expected_diff:
                    good = False
                prev_c = cs
            total += 1
            if good:
                ok += 1
    return ok, total


def run_all(neg_mode):
    delta = 1 if neg_mode else 0
    g1_ok, g1_tot = check_gate1_interior_ascending(delta)
    g2_ok, g2_tot = check_gate2_boundary_transition(delta)
    g3_ok, g3_tot = check_gate3_breakdown_wall(delta)
    g4_ok, g4_tot = check_gate4_colength_steps(delta)
    print(f"GATE1_INTERIOR_ASCENDING: {g1_ok}/{g1_tot}")
    print(f"GATE2_BOUNDARY_TRANSITION: {g2_ok}/{g2_tot}")
    print(f"GATE3_BREAKDOWN_WALL: {g3_ok}/{g3_tot}")
    print(f"GATE4_COLENGTH_STEPS: {g4_ok}/{g4_tot}")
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
