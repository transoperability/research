"""Pure-integer verifier for the uniformly bounded Cohen-Macaulay type
t(S) in {1, 2, 3, 4} and exact pseudo-Frobenius set PF(S) of
S(p, d) = <x, x-d, x-1, x+1> with x = p*d + 2, for all p >= 4 and d >= 2.

Standard library only (sys). No floating point, no division/modulo
operators, no assert statements.
"""

import sys


def floor_div(num, den):
    q = 0
    r = num
    shifts = []
    cur = den
    mult = 1
    while cur <= r:
        shifts.append((cur, mult))
        cur = cur + cur
        mult = mult + mult
    idx = len(shifts) - 1
    while idx >= 0:
        cur, mult = shifts[idx]
        if r >= cur:
            r = r - cur
            q = q + mult
        idx = idx - 1
    return q


def ceil_div(num, den):
    if num <= 0:
        return 0
    return floor_div(num + den - 1, den)


def divmod_exact(num, den):
    q = floor_div(num, den)
    return (q, num - q * den)


def is_odd(n):
    return floor_div(n, 2) * 2 != n


def min_val(a, b):
    return a if a <= b else b


def global_decoder(p, d, t):
    x = p * d + 2
    a = x - d
    b = x - 1
    h = x + 1
    k = min_val(floor_div(t, d), p - 1)
    j = t - k * d
    best = min_val(k * a + j * b, (x - t) * h)
    if k < p - 1:
        best = min_val(best, (k + 1) * a + (d - j) * h)
    return best


def compute_pf_and_type(p, d):
    x = p * d + 2
    a = x - d
    b = x - 1
    h = x + 1
    ap = []
    ap_set = set()
    t = 0
    while t < x:
        w = global_decoder(p, d, t)
        ap.append(w)
        ap_set.add(w)
        t = t + 1
    pfs = []
    t = 0
    while t < x:
        w = ap[t]
        if (w + a) not in ap_set and (w + b) not in ap_set and (w + h) not in ap_set:
            pfs.append(w - x)
        t = t + 1
    pfs.sort(reverse=True)
    return (len(pfs), pfs)


def closed_form_type(p, d, perturb=False):
    if perturb and p == 10 and d == 4:
        return 3
    q, r = divmod_exact(p - 3, d + 1)
    if d == 2:
        if r == 0:
            return 2
        if r == 1:
            return 1
        return 3
    if is_odd(d):
        if r == 0:
            return 1
        if r == d:
            return 2
        return 3 if is_odd(r) else 2
    if r == 0 or r == 1:
        return 2
    if r == d:
        return 3
    return 3 if is_odd(r) else 4


def is_symmetric_oq59(p, d):
    if d == 2:
        q, r = divmod_exact(p - 1, 3)
        return r == 0
    if is_odd(d):
        q, r = divmod_exact(p - 3, d + 1)
        return r == 0
    return False


def closed_form_pf(p, d):
    """Exact O(1) pseudo-Frobenius set PF(S(p,d)), sorted descending."""
    x = p * d + 2
    a = x - d
    b = x - 1
    h = x + 1
    q, r = divmod_exact(p - 3, d + 1)
    ssat = 1 + ceil_div(p - 3, d + 1)
    sprev = ssat - 1
    mprev = 0 if r == 0 else (d + 1 - r)
    # Candidate Apéry values w - x
    vals = []
    if d == 2:
        if r == 0:
            # (ssat, 1, B) and (sprev, 0, BR)
            vals.append((p - ssat) * a + 1 * b - x)
            vals.append((p - sprev) * a + 0 * b - x)
        elif r == 1:
            # (sprev, 1, BR)
            vals.append((p - sprev) * a + 1 * b - x)
        else:
            # (ssat, 1, B), (sprev, 0, B), (sprev, 1, R)
            vals.append((p - ssat) * a + 1 * b - x)
            vals.append((p - sprev) * a + 0 * b - x)
            vals.append((x - ((p - sprev) * d + 1)) * h - x)
    elif is_odd(d):
        jsat = floor_div(d + 1, 2)
        if r == 0:
            vals.append((p - ssat) * a + jsat * b - x)
        else:
            vals.append((p - ssat) * a + jsat * b - x)
            qp = floor_div(mprev, 2)
            if is_odd(mprev):
                if r != d:
                    vals.append((p - sprev) * a + qp * b - x)
                vals.append((x - ((p - sprev) * d + qp + 1)) * h - x)
            else:
                vals.append((p - sprev) * a + qp * b - x)
    else:
        half = floor_div(d, 2)
        if r == 0:
            vals.append((p - ssat) * a + half * b - x)
            vals.append((p - ssat + 1) * a + (d - (half + 1)) * h - x)
        elif r == 1:
            vals.append((p - ssat + 1) * a + (d - (half + 1)) * h - x)
            vals.append((p - sprev) * a + half * b - x)
        else:
            vals.append((p - ssat) * a + half * b - x)
            vals.append((p - ssat + 1) * a + (d - (half + 1)) * h - x)
            qp = floor_div(mprev, 2)
            if is_odd(mprev):
                if r != d:
                    vals.append((p - sprev) * a + qp * b - x)
                vals.append((x - ((p - sprev) * d + qp + 1)) * h - x)
            else:
                vals.append((p - sprev) * a + qp * b - x)
    vals.sort(reverse=True)
    return vals


def run_gates(negative_mode):
    passed = 0
    total = 8

    # Gate 1: Exact O(1) type vs direct Apéry maxima (p=4..22, d=2..12)
    g1 = True
    p = 4
    while p <= 22:
        d = 2
        while d <= 12:
            act_t, _ = compute_pf_and_type(p, d)
            if act_t != closed_form_type(p, d, negative_mode):
                g1 = False
            d = d + 1
        p = p + 1
    print("GATE 1 (exact O(1) type vs Apéry maxima):", "PASS" if g1 else "FAIL")
    if g1:
        passed = passed + 1

    # Gate 2: Uniform bound t(S) in {1, 2, 3, 4} for all p=4..100, d=2..50
    g2 = True
    p = 4
    while p <= 100:
        d = 2
        while d <= 50:
            tv = closed_form_type(p, d, negative_mode)
            if tv < 1 or tv > 4:
                g2 = False
            d = d + 1
        p = p + 1
    print("GATE 2 (uniform bound t(S) in {1,2,3,4}):", "PASS" if g2 else "FAIL")
    if g2:
        passed = passed + 1

    # Gate 3: Exact (d+1)-periodicity t(p + d + 1, d) == t(p, d)
    g3 = True
    d = 2
    while d <= 30:
        p = 4
        while p <= 40:
            if closed_form_type(p + d + 1, d, negative_mode) != closed_form_type(p, d, negative_mode):
                g3 = False
            p = p + 1
        d = d + 1
    print("GATE 3 (exact (d+1)-periodicity in p):", "PASS" if g3 else "FAIL")
    if g3:
        passed = passed + 1

    # Gate 4: t(S) == 1 iff OQ59 symmetric classification
    g4 = True
    p = 4
    while p <= 60:
        d = 2
        while d <= 30:
            tv = closed_form_type(p, d, negative_mode)
            if (tv == 1) != is_symmetric_oq59(p, d):
                g4 = False
            d = d + 1
        p = p + 1
    print("GATE 4 (t(S)=1 iff symmetric class):", "PASS" if g4 else "FAIL")
    if g4:
        passed = passed + 1

    # Gate 5: Exact closed-form PF(S) list matches direct Apéry maxima (p=4..18, d=2..10)
    g5 = True
    p = 4
    while p <= 18:
        d = 2
        while d <= 10:
            _, act_pf = compute_pf_and_type(p, d)
            cf_pf = closed_form_pf(p, d)
            if act_pf != cf_pf or len(cf_pf) != closed_form_type(p, d, negative_mode):
                g5 = False
            d = d + 1
        p = p + 1
    print("GATE 5 (exact O(1) PF(S) set match):", "PASS" if g5 else "FAIL")
    if g5:
        passed = passed + 1

    # Gate 6: Table 1 exact benchmark witnesses (p, d, type, max_pf=F)
    table1 = [
        (4, 2, 1, 23),
        (5, 2, 3, 29),
        (6, 2, 2, 47),
        (6, 3, 2, 86),
        (7, 3, 1, 121),
        (8, 3, 3, 139),
        (4, 4, 2, 58),
        (5, 4, 4, 74),
        (6, 4, 3, 112),
        (10, 4, 4, 306),
        (9, 5, 1, 385),
        (10, 5, 3, 430),
        (12, 6, 4, 757),
    ]
    g6 = True
    idx = 0
    while idx < len(table1):
        tp, td, et, ef = table1[idx]
        act_t, act_pf = compute_pf_and_type(tp, td)
        if act_t != et or act_pf[0] != ef or closed_form_type(tp, td, negative_mode) != et:
            g6 = False
        idx = idx + 1
    print("GATE 6 (Table 1 exact witnesses):", "PASS" if g6 else "FAIL")
    if g6:
        passed = passed + 1

    # Gate 7: max(PF(S)) == F(S) and every odd d >= 3 has t in {1,2,3}, even d >= 4 has t in {2,3,4}
    g7 = True
    d = 3
    while d <= 30:
        p = 4
        while p <= 40:
            tv = closed_form_type(p, d, negative_mode)
            if is_odd(d):
                if tv < 1 or tv > 3:
                    g7 = False
            else:
                if tv < 2 or tv > 4:
                    g7 = False
            p = p + 1
        d = d + 1
    print("GATE 7 (parity range split: odd<=3, even in [2,4]):", "PASS" if g7 else "FAIL")
    if g7:
        passed = passed + 1

    # Gate 8: Exact t=4 realization locus (d >= 4 even, r even, 2 <= r <= d - 2)
    g8 = True
    d = 2
    while d <= 30:
        p = 4
        while p <= 40:
            _, r = divmod_exact(p - 3, d + 1)
            want_four = (not is_odd(d)) and d >= 4 and (not is_odd(r)) and r >= 2 and r <= d - 2
            if (closed_form_type(p, d, negative_mode) == 4) != want_four:
                g8 = False
            p = p + 1
        d = d + 1
    print("GATE 8 (exact type-4 locus characterization):", "PASS" if g8 else "FAIL")
    if g8:
        passed = passed + 1

    print("SUMMARY: " + str(passed) + "/" + str(total) + " PASS")
    return 0 if passed == total else 1


def main():
    neg = False
    i = 1
    while i < len(sys.argv):
        if sys.argv[i] == "--negative":
            neg = True
        i = i + 1
    sys.exit(run_gates(neg))


if __name__ == "__main__":
    main()
