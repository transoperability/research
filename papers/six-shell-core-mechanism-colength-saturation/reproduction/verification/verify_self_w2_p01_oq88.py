"""Exact pure-integer verifier for SELF-W2-P01-OQ88 (1.0.0-rc1).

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


def analyze_shells(w, d, p):
    """Return (colen, cond_colen, max_tr_jump, max_cond_jump, tr_shells, e) at p."""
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
    cond_colen = 0
    max_tr_jump = 0
    max_cond_jump = 0
    shells = [0, 0, 0, 0, 0, 0]
    higher = 0
    for r in range(e):
        tj = quot(tp[r] - ap[r], e)
        cj = quot(cp[r] - ap[r], e)
        colen += tj
        cond_colen += cj
        if tj > max_tr_jump:
            max_tr_jump = tj
        if cj > max_cond_jump:
            max_cond_jump = cj
        if tj > 0:
            sq = quot(ap[r], e)
            if sq < 6:
                shells[sq] += 1
            else:
                higher += 1
    return colen, cond_colen, max_tr_jump, max_cond_jump, shells, higher, e


def pos_p(w, m, j):
    d = 2 - w + (w << 1) * m
    tt = d + w
    rr0 = red(tt + 1 - (m << 1), tt)
    mmid = tt >> 1
    p0 = (tt << 1) + red(rr0 + mmid + tt - (m - 1), tt)
    return d, tt, p0 + j


def expected_shells(w, m, delta):
    if m == 4:
        return [1, (w << 1) + 1, (w << 1) + 4, (w << 1) + 4, 5 + delta, 0]
    if m == 5:
        return [1, (w << 1) + 1, (w << 2) + 1, (w << 2) + 4, (w << 1) + 5 + delta, 5]
    return [1, (w << 1) + 1, (w << 2) + 1, (w << 2) + (w << 1) - 2, (w << 2) - 1 + delta, (w << 1) - 1]


def check_all_gates(delta):
    g1_ok = g1_tot = 0  # Single-jump decomposition (max_tr_jump == 1, max_cond_jump == 1)
    g2_ok = g2_tot = 0  # Conductor colength law & equality threshold (m<=5 vs m>=6)
    g3_ok = g3_tot = 0  # Exact six-shell core vector (zero elements in shells >= 6)
    g4_ok = g4_tot = 0  # Exact gap |tr \ (S:K)| = (6w+2)(m-6) + 20 for m>=6, 0 for m<=5

    for w in (3, 5, 7, 9):
        kstar = (w - 1) >> 1
        s_l = (w << 1) - 1
        for m in (4, 5, 6, 7, 8, 9):
            d, _, _ = pos_p(w, m, 0)
            k = kstar + s_l
            _, _, pl = pos_p(w, m, -(k * m << 1))
            col, cond, max_tj, max_cj, shells, higher, _ = analyze_shells(w, d, pl)

            # Gate 1: Unit-jump decomposition at p_L = 7
            g1_tot += 1
            if pl == 7 and max_tj == 1 + delta and max_cj == 1:
                g1_ok += 1

            # Gate 2: Conductor colength formula
            cond_exp = ((w << 2) + (w << 1) + 2) * (m - 4) + (w << 2) + (w << 1) + 15 + delta
            g2_tot += 1
            if cond == cond_exp:
                g2_ok += 1

            # Gate 3: Exact six-shell core vector & zero higher-shell leakage
            sh_exp = expected_shells(w, m, delta)
            g3_tot += 1
            if shells == sh_exp and higher == 0 and sum(shells) == col:
                g3_ok += 1

            # Gate 4: Exact ideal equality threshold & gap law
            if m <= 5:
                gap_exp = 0 + delta
            else:
                gap_exp = ((w << 2) + (w << 1) + 2) * (m - 6) + 20 + delta
            g4_tot += 1
            if cond - col == gap_exp:
                g4_ok += 1

    return (g1_ok, g1_tot), (g2_ok, g2_tot), (g3_ok, g3_tot), (g4_ok, g4_tot)


def run_all(neg_mode):
    delta = 1 if neg_mode else 0
    (g1_ok, g1_tot), (g2_ok, g2_tot), (g3_ok, g3_tot), (g4_ok, g4_tot) = check_all_gates(delta)
    print(f"GATE1_UNIT_JUMP: {g1_ok}/{g1_tot}")
    print(f"GATE2_CONDUCTOR_COLEN: {g2_ok}/{g2_tot}")
    print(f"GATE3_SIX_SHELL_CORE: {g3_ok}/{g3_tot}")
    print(f"GATE4_TRACE_COND_GAP: {g4_ok}/{g4_tot}")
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
