"""Pure-integer verifier for the exact linear symmetry defect decomposition
and complete classification of symmetric / pseudo-symmetric pairs for
S = <x, x-d, x-1, x+1> with x = p*d + 2, for all p >= 4 and d >= 2.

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


def tri(n):
    if n <= 0:
        return 0
    a = n
    b = n + 1
    if not is_odd(a):
        return floor_div(a, 2) * b
    return a * floor_div(b, 2)


def o1_genus(p, d):
    x = p * d + 2
    s_sat = 1 + ceil_div(p - 3, d + 1)
    c_sat = floor_div(d * d + d + d - 1, 4)
    n_sat = p - s_sat + 1
    sum_sat = d * tri(p - s_sat) + n_sat * c_sat

    s_prev = s_sat - 1
    j_prev = d + 1 if s_prev == 1 else d - 1
    m_prev = (d + 4 - p) if s_prev == 1 else (s_prev * (d + 1) - p + 3)
    if m_prev <= 0:
        c_prev = (j_prev + 1) * m_prev - tri(j_prev)
    else:
        rp = min_val(floor_div(m_prev, 2), j_prev)
        c_prev = rp * (rp + 1) + (j_prev - rp) * m_prev - tri(j_prev)
    sum_prev = (j_prev + 1) * (p - s_prev) + c_prev

    l_cnt = s_sat - 2
    sum_left = 0
    if l_cnt >= 1:
        sum_left = d * d * tri(l_cnt) + l_cnt * (3 * d - tri(d - 1)) + 5
    return sum_sat + sum_prev + sum_left - (x - 1)


def o1_F(p, d):
    x = p * d + 2
    a = x - d
    b = x - 1
    s_sat = 1 + ceil_div(p - 3, d + 1)
    j_sat = min_val(floor_div(d + 1, 2), d - 1)
    s_prev = s_sat - 1
    m_prev = (d + 4 - p) if s_prev == 1 else (s_prev * (d + 1) - p + 3)
    j_cap = (d + 1) if s_prev == 1 else (d - 1)
    if m_prev >= 1:
        jp = min_val(floor_div(m_prev, 2), j_cap)
        if jp >= j_sat:
            return (p - s_prev) * a + jp * b - x
    return (p - s_sat) * a + j_sat * b - x


def sd_val(p, d, perturb=False):
    res = 2 * o1_genus(p, d) - (o1_F(p, d) + 1)
    if perturb and p == 7 and d == 3:
        return res + 1
    return res


def exact_alpha(d, r):
    if is_odd(d):
        if r == 0:
            return 0
        return d * (d + 1 - r)
    half = floor_div(d, 2)
    if r == 0:
        return d * half
    if r == 1:
        return (d - 2) * half
    return d * (d + 1 - r + half)


def is_symmetric_class(p, d):
    if d == 2:
        q, r = divmod_exact(p - 1, 3)
        return r == 0
    if is_odd(d):
        q, r = divmod_exact(p - 3, d + 1)
        return r == 0
    return False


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


def decoder_sd(p, d):
    x = p * d + 2
    total_q = 0
    best = -1
    t = 0
    while t < x:
        at = global_decoder(p, d, t)
        if at > best:
            best = at
        total_q = total_q + floor_div(at + t, x)
        t = t + 1
    g = total_q - (x - 1)
    f = best - x
    return 2 * g - (f + 1)


def run_gates(negative_mode):
    passed = 0
    total = 8

    # Gate 1: Exact linearity sd(m*(d+1)+3+r, d) == alpha(d,r)*m + beta(d,r) for m >= m0
    g1 = True
    d = 2
    while d <= 24:
        r = 0
        while r <= d:
            al = exact_alpha(d, r)
            m0 = 1 if r == 0 else 0
            b0 = sd_val(m0 * (d + 1) + 3 + r, d, negative_mode) - al * m0
            m = m0
            while m <= m0 + 5:
                p = m * (d + 1) + 3 + r
                if sd_val(p, d, negative_mode) != al * m + b0:
                    g1 = False
                m = m + 1
            r = r + 1
        d = d + 1
    print("GATE 1 (exact linearity sd = alpha*m + beta):", "PASS" if g1 else "FAIL")
    if g1:
        passed = passed + 1

    # Gate 2: Complete symmetric iff classification (p=4..60, d=2..30)
    g2 = True
    p = 4
    while p <= 60:
        d = 2
        while d <= 30:
            if (sd_val(p, d, negative_mode) == 0) != is_symmetric_class(p, d):
                g2 = False
            d = d + 1
        p = p + 1
    print("GATE 2 (complete symmetric iff classification):", "PASS" if g2 else "FAIL")
    if g2:
        passed = passed + 1

    # Gate 3: Nonexistence of pseudo-symmetric (sd=1) and sd=2; all non-sym have sd >= 3
    g3 = True
    p = 4
    while p <= 60:
        d = 2
        while d <= 30:
            s = sd_val(p, d, negative_mode)
            if s == 1 or s == 2 or s < 0:
                g3 = False
            d = d + 1
        p = p + 1
    print("GATE 3 (no sd=1, sd=2; non-sym satisfies sd >= 3):", "PASS" if g3 else "FAIL")
    if g3:
        passed = passed + 1

    # Gate 4: Cross-check O(1) sd(S) vs direct decoder sd(S) (p=4..14, d=2..10)
    g4 = True
    p = 4
    while p <= 14:
        d = 2
        while d <= 10:
            if sd_val(p, d, negative_mode) != decoder_sd(p, d):
                g4 = False
            d = d + 1
        p = p + 1
    print("GATE 4 (O(1) sd vs decoder ground truth):", "PASS" if g4 else "FAIL")
    if g4:
        passed = passed + 1

    # Gate 5: Even d >= 4 is NEVER symmetric (d=4,6,...,28, p=4..60)
    g5 = True
    d = 4
    while d <= 28:
        p = 4
        while p <= 60:
            if sd_val(p, d, negative_mode) == 0:
                g5 = False
            p = p + 1
        d = d + 2
    print("GATE 5 (even d >= 4 never symmetric):", "PASS" if g5 else "FAIL")
    if g5:
        passed = passed + 1

    # Gate 6: Exact alpha = 0 iff (d=2, r=1) or (d odd, r=0) for d=2..40
    g6 = True
    d = 2
    while d <= 40:
        r = 0
        while r <= d:
            al = exact_alpha(d, r)
            want_zero = (d == 2 and r == 1) or (is_odd(d) and r == 0)
            if (al == 0) != want_zero:
                g6 = False
            if al < 0:
                g6 = False
            r = r + 1
        d = d + 1
    print("GATE 6 (exact zero-slope locus of alpha(d,r)):", "PASS" if g6 else "FAIL")
    if g6:
        passed = passed + 1

    # Gate 7: Table 1 exact witnesses for (d, r): alpha, beta
    table1 = [
        (2, 0, 2, 2),
        (2, 1, 0, 0),
        (2, 2, 4, 6),
        (3, 0, 0, 0),
        (3, 1, 9, 7),
        (3, 2, 6, 6),
        (3, 3, 3, 3),
        (4, 0, 8, 5),
        (4, 1, 4, 3),
        (4, 2, 20, 17),
        (4, 3, 16, 17),
        (4, 4, 12, 15),
        (5, 0, 0, 0),
        (5, 1, 25, 12),
        (5, 5, 5, 4),
    ]
    g7 = True
    idx = 0
    while idx < len(table1):
        td, tr, ea, eb = table1[idx]
        al = exact_alpha(td, tr)
        m0 = 1 if tr == 0 else 0
        bt = sd_val(m0 * (td + 1) + 3 + tr, td, negative_mode) - al * m0
        if al != ea or bt != eb:
            g7 = False
        idx = idx + 1
    print("GATE 7 (Table 1 exact alpha, beta entries):", "PASS" if g7 else "FAIL")
    if g7:
        passed = passed + 1

    # Gate 8: Specific minimum non-symmetric witnesses: (6,2)->4, (6,3)->3, (4,4)->3, (9,5)->0
    g8 = (
        sd_val(6, 2, negative_mode) == 4
        and sd_val(6, 3, negative_mode) == 3
        and sd_val(4, 4, negative_mode) == 3
        and sd_val(9, 5, negative_mode) == 0
        and sd_val(7, 3, negative_mode) == 0
    )
    print("GATE 8 (specific symmetry & min-defect witnesses):", "PASS" if g8 else "FAIL")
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
