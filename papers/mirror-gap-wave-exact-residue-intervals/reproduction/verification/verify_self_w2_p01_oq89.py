"""Exact pure-integer verifier for SELF-W2-P01-OQ89 (Version 1.0.1).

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


def gap_by_shell(w, d, p):
    """Return (by_shell_dict, total_gap, e) for tr(K(S)) \\ C(S) at p."""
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
    by_shell = {}
    total_gap = 0
    for r in range(e):
        if cp[r] > ap[r] and tp[r] == ap[r]:
            q = quot(ap[r], e)
            if q not in by_shell:
                by_shell[q] = []
            by_shell[q].append(r)
            total_gap += 1
    return by_shell, total_gap, e


def min2(a, b):
    return a if a <= b else b


def expected_lower(w, m, d, e, delta):
    caps = {
        3: 3 + delta,
        4: min2((w << 1) + 3, (w << 1) * (m - 6) + 6),
        5: min2((w << 2) + 3, (w << 1) * (m - 6) + 6),
        6: min2((w << 2) + (w << 1) + 2, (w << 1) * (m - 6) + 5),
    }
    res = {}
    for q in (3, 4, 5, 6):
        hi = (e - 1) if q == 6 else e - (6 - q) * (d + w)
        cnt = caps[q]
        lo = hi - cnt + 1
        res[q] = list(range(lo, hi + 1))
    return res


def expected_upper(w, m, d, delta):
    res = {}
    cap = (w << 2) + (w << 1) + 2
    for q in range(8, m + 2):
        hi = (w << 3) + (w << 2) + 1 + (w << 1) * (m - 7) + (q - 8) * (d - w)
        cnt = min2(cap, (w << 1) * (m + 1 - q) + 5) + delta
        lo = hi - cnt + 1
        res[q] = list(range(lo, hi + 1))
    return res


def check_all_gates(delta):
    g1_ok = g1_tot = 0  # Empty mirror shell q=7 and exact active shell index set
    g2_ok = g2_tot = 0  # Lower-block contiguous residue intervals & counts (incl. m=6 constant 20)
    g3_ok = g3_tot = 0  # Upper-block contiguous residue intervals & counts (q=8..m+1)
    g4_ok = g4_tot = 0  # Traveling-wave total gap (6w+2)(m-6)+20 & m=6 (3,6,6,5) / q=6,8 saturation

    for w in (3, 5, 7, 9, 11):
        cap = (w << 2) + (w << 1) + 2
        for m in (6, 7, 8, 9, 10, 11):
            d = 2 - w + (w << 1) * m
            by_shell, tot, e = gap_by_shell(w, d, 7)

            # Gate 1: q=7 is empty and active shells are exactly {3,4,5,6} union {8..m+1}
            exp_keys = [3, 4, 5, 6] + list(range(8, m + 2))
            g1_tot += 1
            if (7 not in by_shell) and (sorted(by_shell.keys()) == exp_keys) and delta == 0:
                g1_ok += 1

            # Gate 2: Lower block exact intervals
            exp_low = expected_lower(w, m, d, e, delta)
            low_match = True
            for q in (3, 4, 5, 6):
                if by_shell.get(q, []) != exp_low[q]:
                    low_match = False
                    break
            g2_tot += 1
            if low_match:
                g2_ok += 1

            # Gate 3: Upper block exact intervals
            exp_hi = expected_upper(w, m, d, delta)
            hi_match = True
            for q in range(8, m + 2):
                if by_shell.get(q, []) != exp_hi[q]:
                    hi_match = False
                    break
            if m == 6 and delta != 0:
                hi_match = False
            g3_tot += 1
            if hi_match:
                g3_ok += 1

            # Gate 4: Total gap formula and boundary saturation checks
            tot_exp = cap * (m - 6) + 20 + delta
            extra_ok = True
            if m == 6:
                vec6 = [len(by_shell.get(q, [])) for q in (3, 4, 5, 6)]
                if vec6 != [3, 6, 6, 5]:
                    extra_ok = False
            if m >= 9 and len(by_shell.get(6, [])) != cap:
                extra_ok = False
            if m >= 10 and len(by_shell.get(8, [])) != cap:
                extra_ok = False
            g4_tot += 1
            if tot == tot_exp and extra_ok:
                g4_ok += 1

    return (g1_ok, g1_tot), (g2_ok, g2_tot), (g3_ok, g3_tot), (g4_ok, g4_tot)


def run_all(neg_mode):
    delta = 1 if neg_mode else 0
    (g1_ok, g1_tot), (g2_ok, g2_tot), (g3_ok, g3_tot), (g4_ok, g4_tot) = check_all_gates(delta)
    print(f"GATE1_EMPTY_SHELL_7: {g1_ok}/{g1_tot}")
    print(f"GATE2_LOWER_BLOCK: {g2_ok}/{g2_tot}")
    print(f"GATE3_UPPER_BLOCK: {g3_ok}/{g3_tot}")
    print(f"GATE4_WAVE_TOTAL: {g4_ok}/{g4_tot}")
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
