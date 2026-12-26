"""Exact pure-integer verifier for the Mirror-Shell Law (Version 1.0.5).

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


def min2(a, b):
    return a if a <= b else b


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
    """Return (by_shell_dict, slice_gap, full_gap, binary_step_ok, e).

    slice_gap counts the Apery-representative slice {r : c_r > a_r and t_r == a_r}.
    full_gap computes the exact cardinality |tr(K(S)) \\ (S:K(S))| by summing
    (c_r - t_r) / e across all residue classes r in [0, e).
    binary_step_ok is True iff for every r, c_r >= t_r, (c_r - t_r) is divisible by e,
    quot((c_r - t_r), e) lies in {0, 1}, and equals 1 iff (c_r > a_r and t_r == a_r).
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
    slice_gap = 0
    full_gap = 0
    binary_step_ok = True
    for r in range(e):
        in_slice = (cp[r] > ap[r] and tp[r] == ap[r])
        if in_slice:
            q = quot(ap[r], e)
            if q not in by_shell:
                by_shell[q] = []
            by_shell[q].append(r)
            slice_gap += 1
        diff = cp[r] - tp[r]
        if diff < 0 or red(diff, e) != 0:
            binary_step_ok = False
        else:
            step_cnt = quot(diff, e)
            full_gap += step_cnt
            if step_cnt != 0 and step_cnt != 1:
                binary_step_ok = False
            if (step_cnt == 1) != in_slice:
                binary_step_ok = False
    return by_shell, slice_gap, full_gap, binary_step_ok, e


def expected_lower(w, pL, m, d, e, delta):
    k = (pL - 1) >> 1
    cap = (pL - 1) * w + 2
    res = {}
    for q in range(k, pL):
        if q == k:
            cnt = 3 + delta
        elif q == pL - 1:
            cnt = min2(cap, (w << 1) * (m - pL + 1) + 5) + delta
        else:
            cnt = min2((w << 1) * (q - k) + 3, (w << 1) * (m - pL + 1) + 6) + delta
        hi = (e - 1) if q == pL - 1 else e - (pL - 1 - q) * (d + w)
        lo = hi - cnt + 1
        res[q] = list(range(lo, hi + 1))
    return res


def expected_upper(w, pL, m, d, delta):
    cap = (pL - 1) * w + 2
    res = {}
    for q in range(pL + 1, m + 2 + delta):
        hi = (w << 1) * (m - 1) + 1 + (q - pL - 1) * (d - w)
        cnt = min2(cap, (w << 1) * (m + 1 + delta - q) + 5) + delta
        lo = hi - cnt + 1
        res[q] = list(range(lo, hi + 1))
    return res


def check_all_gates(delta):
    # Gate 1: Threshold gap=0 at m=pL-2 and empty mirror shell q=pL for m>=pL-1
    # Gate 2: Lower-block exact contiguous residue intervals and counts
    # Gate 3: Upper-block exact contiguous residue intervals and counts
    # Gate 4: Total gap formula, w-independent m=pL-1 profile, and saturation at m_sat=pL-1+k
    # Gate 5: Exact equality between Apery-representative slice and full |tr(K) \ (S:K)|
    g1_ok = g1_tot = 0
    g2_ok = g2_tot = 0
    g3_ok = g3_tot = 0
    g4_ok = g4_tot = 0
    g5_ok = g5_tot = 0

    for w in (3, 5, 7):
        for pL in (7, 9, 11, 13):
            k = (pL - 1) >> 1
            cap = (pL - 1) * w + 2
            init_gap = 3 * pL - 1
            m_sat = pL - 1 + k

            # Threshold check at m = pL - 2
            d_pre = 2 - w + (w << 1) * (pL - 2)
            _, slice_pre, full_pre, bin_pre, _ = gap_by_shell(w, d_pre, pL)
            g1_tot += 1
            if slice_pre == delta:
                g1_ok += 1
            g5_tot += 1
            if bin_pre and full_pre == slice_pre + delta:
                g5_ok += 1

            for m in range(pL - 1, pL + 6):
                d = 2 - w + (w << 1) * m
                by_shell, tot, full_tot, bin_ok, e = gap_by_shell(w, d, pL)

                # Gate 1: exact active shell index set with q=pL permanently absent
                exp_keys = list(range(k, pL + delta)) + list(range(pL + 1, m + 2))
                g1_tot += 1
                if (pL not in by_shell) and (sorted(by_shell.keys()) == exp_keys):
                    g1_ok += 1

                # Gate 2: lower block intervals
                exp_low = expected_lower(w, pL, m, d, e, delta)
                low_ok = True
                for q in range(k, pL):
                    if by_shell.get(q, []) != exp_low[q]:
                        low_ok = False
                        break
                g2_tot += 1
                if low_ok:
                    g2_ok += 1

                # Gate 3: upper block intervals
                exp_hi = expected_upper(w, pL, m, d, delta)
                hi_ok = True
                for q in range(pL + 1, m + 2 + delta):
                    if by_shell.get(q, []) != exp_hi[q]:
                        hi_ok = False
                        break
                g3_tot += 1
                if hi_ok:
                    g3_ok += 1

                # Gate 4: total gap formula, w-independent init profile, saturation check
                tot_exp = cap * (m - pL + 1) + init_gap + delta
                extra_ok = True
                if m == pL - 1:
                    exp_init = [3] + [6] * (k - 1) + [5]
                    got_init = [len(by_shell.get(q, [])) for q in range(k, pL)]
                    if got_init != exp_init:
                        extra_ok = False
                if m >= m_sat:
                    exp_sat = [3] + [(w << 1) * (q - k) + 3 for q in range(k + 1, pL - 1)] + [cap]
                    got_sat = [len(by_shell.get(q, [])) for q in range(k, pL)]
                    if got_sat != exp_sat:
                        extra_ok = False
                g4_tot += 1
                if tot == tot_exp and extra_ok:
                    g4_ok += 1

                # Gate 5: full difference |tr(K) \ (S:K)| equals slice and (c_r - t_r)/e in {0, 1}
                g5_tot += 1
                if bin_ok and full_tot == tot + delta:
                    g5_ok += 1

    return [
        ("G1_mirror_shell", g1_ok, g1_tot),
        ("G2_lower_intervals", g2_ok, g2_tot),
        ("G3_upper_intervals", g3_ok, g3_tot),
        ("G4_wave_and_saturation", g4_ok, g4_tot),
        ("G5_full_gap_equals_slice", g5_ok, g5_tot),
    ]


def main():
    if sys.argv[1:] not in ([], ["--negative"]):
        print("usage: verify_mirror_shell.py [--negative]", file=sys.stderr)
        return 2
    neg = sys.argv[1:] == ["--negative"]
    delta = 1 if neg else 0
    results = check_all_gates(delta)
    tot_ok = 0
    tot_all = 0
    for name, ok, total in results:
        print(name + ": " + str(ok) + "/" + str(total))
        tot_ok += ok
        tot_all += total
    print("TOTAL: " + str(tot_ok) + "/" + str(tot_all))
    if neg:
        if tot_ok == 0:
            print("NEGATIVE_CONTROL: REJECTED_AS_EXPECTED")
            return 1
        print("NEGATIVE_CONTROL: UNEXPECTED_PASS")
        return 0
    if tot_ok == tot_all:
        print("STATUS: PASS")
        return 0
    print("STATUS: FAIL")
    return 1


if __name__ == "__main__":
    sys.exit(main())
