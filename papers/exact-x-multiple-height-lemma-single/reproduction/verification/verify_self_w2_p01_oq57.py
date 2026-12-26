"""Pure-integer verifier for the exact x-multiple height lemma and
single-branch closed-form Frobenius number of S = <x, x-d, x-1, x+1>
with x = p*d + 2, for all p >= 4 and d >= 2.

Standard library only (sys). No floating point, no division/modulo
operators, no assert statements.
"""

import sys


def floor_div(num, den):
    """Exact floor division for num >= 0, den > 0 using repeated subtraction."""
    q = 0
    r = num
    step = den
    # Doubling acceleration for speed without using /, //, or %
    shifts = []
    cur = step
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


def min_val(a, b):
    return a if a <= b else b


def max_val(a, b):
    return a if a >= b else b


def clamp(v, lo, hi):
    if v < lo:
        return lo
    if v > hi:
        return hi
    return v


def global_decoder(p, d, t):
    """Exact Apery value A(t) == -t (mod x) via the three-candidate decoder."""
    x = p * d + 2
    a = x - d
    b = x - 1
    h = x + 1
    k = min_val(floor_div(t, d), p - 1)
    j = t - k * d
    v1 = k * a + j * b
    v2 = (x - t) * h
    best = min_val(v1, v2)
    if k < p - 1:
        v3 = (k + 1) * a + (d - j) * h
        best = min_val(best, v3)
    return best


def exact_F_from_decoder(p, d):
    """Ground-truth F(S) = max_{0 <= t < x} A(t) - x."""
    x = p * d + 2
    best = -1
    t = 0
    while t < x:
        v = global_decoder(p, d, t)
        if v > best:
            best = v
        t = t + 1
    return best - x


def closed_form_F(p, d, perturb=False):
    """Single-branch closed-form F(S) for all p >= 4 and d >= 2."""
    x = p * d + 2
    a = x - d
    b = x - 1
    s_sat = 1 + ceil_div(p - 3, d + 1)
    j_sat = min_val(floor_div(d + 1, 2), d - 1)

    s_prev = s_sat - 1
    if s_prev == 1:
        m_prev = d + 4 - p
        j_cap = d + 1
    else:
        m_prev = s_prev * (d + 1) - p + 3
        j_cap = d - 1

    if m_prev >= 1:
        j_prev = min_val(floor_div(m_prev, 2), j_cap)
        if j_prev >= j_sat:
            res = (p - s_prev) * a + j_prev * b - x
            if perturb and p == 8 and d == 2:
                return res + 1
            return res

    res = (p - s_sat) * a + j_sat * b - x
    if perturb and p == 8 and d == 2:
        return res + 1
    return res


def column_height_diff(p, d, s):
    """Compute exact (U_k - L_k) and M_s * x for column k = p - s."""
    x = p * d + 2
    a = x - d
    h = x + 1
    k = p - s
    lk = k * a
    u_wrap = (x - k * d) * h
    if s == 1:
        uk = u_wrap
        ms = d + 4 - p
    else:
        u_next = (k + 1) * a + d * h
        uk = min_val(u_wrap, u_next)
        ms = min_val(s * (d + 1) - p + 3, d + 1)
    return (uk - lk, ms * x, u_wrap - lk, (s * (d + 1) - p + 3) * x)


def column_max_exact(p, d, s):
    """Compute exact column maximum directly from decoder over j in [0, J_k]."""
    x = p * d + 2
    k = p - s
    jk = d + 1 if s == 1 else d - 1
    best = -1
    j = 0
    while j <= jk:
        v = global_decoder(p, d, k * d + j)
        if v > best:
            best = v
        j = j + 1
    return best


def column_max_formula(p, d, s):
    """Compute column maximum from the exact M_s formula."""
    x = p * d + 2
    a = x - d
    k = p - s
    jk = d + 1 if s == 1 else d - 1
    ms = d + 4 - p if s == 1 else min_val(s * (d + 1) - p + 3, d + 1)
    if ms <= 0:
        return k * a + ms * x
    js = min_val(floor_div(ms, 2), jk)
    return k * a + js * (x - 1)


def run_gates(negative_mode):
    passed = 0
    total = 8

    # Gate 1: Exact x-multiple height identity across p=4..18, d=2..p+2
    g1 = True
    p = 4
    while p <= 18:
        d = 2
        while d <= p + 2:
            s = 1
            while s <= p:
                d_actual, d_formula, w_actual, w_formula = column_height_diff(p, d, s)
                if d_actual != d_formula or w_actual != w_formula:
                    g1 = False
                s = s + 1
            d = d + 1
        p = p + 1
    print("GATE 1 (exact x-multiple height identity):", "PASS" if g1 else "FAIL")
    if g1:
        passed = passed + 1

    # Gate 2: Exact column maximum formula vs decoder scan (p=4..15, d=2..p+2)
    g2 = True
    p = 4
    while p <= 15:
        d = 2
        while d <= p + 2:
            s = 1
            while s <= p:
                if column_max_exact(p, d, s) != column_max_formula(p, d, s):
                    g2 = False
                s = s + 1
            d = d + 1
        p = p + 1
    print("GATE 2 (exact column max V(s) formula):", "PASS" if g2 else "FAIL")
    if g2:
        passed = passed + 1

    # Gate 3: Bounds 2 <= s_sat <= p for all p=4..40, d=2..2p+5
    g3 = True
    p = 4
    while p <= 40:
        d = 2
        while d <= 2 * p + 5:
            s_sat = 1 + ceil_div(p - 3, d + 1)
            if s_sat < 2 or s_sat > p:
                g3 = False
            d = d + 1
        p = p + 1
    print("GATE 3 (admissibility bounds 2 <= s_sat <= p):", "PASS" if g3 else "FAIL")
    if g3:
        passed = passed + 1

    # Gate 4: Strict monotonicity outside {s_sat - 1, s_sat} (p=4..20, d=2..p+3)
    g4 = True
    p = 4
    while p <= 20:
        d = 2
        while d <= p + 3:
            s_sat = 1 + ceil_div(p - 3, d + 1)
            s = 1
            while s <= s_sat - 2:
                if column_max_formula(p, d, s) >= column_max_formula(p, d, s + 1):
                    g4 = False
                s = s + 1
            s = s_sat
            while s <= p - 1:
                if column_max_formula(p, d, s + 1) >= column_max_formula(p, d, s):
                    g4 = False
                s = s + 1
            d = d + 1
        p = p + 1
    print("GATE 4 (two-sided strict monotonicity):", "PASS" if g4 else "FAIL")
    if g4:
        passed = passed + 1

    # Gate 5: Single-branch closed-form F(S) vs decoder ground truth (p=4..14, d=2..p+3)
    g5 = True
    p = 4
    while p <= 14:
        d = 2
        while d <= p + 3:
            if closed_form_F(p, d, negative_mode) != exact_F_from_decoder(p, d):
                g5 = False
            d = d + 1
        p = p + 1
    print("GATE 5 (closed-form F(S) vs decoder):", "PASS" if g5 else "FAIL")
    if g5:
        passed = passed + 1

    # Gate 6: Odd-M_s exact tie difference of 1 (p=4..18, d=2..p+2)
    g6 = True
    p = 4
    while p <= 18:
        d = 2
        while d <= p + 2:
            x = p * d + 2
            a = x - d
            b = x - 1
            h = x + 1
            s = 1
            while s <= p:
                ms = d + 4 - p if s == 1 else min_val(s * (d + 1) - p + 3, d + 1)
                if ms >= 1:
                    q = floor_div(ms, 2)
                    if ms == q + q + 1:
                        lhs = (p - s) * a + q * b
                        rhs = (p - s) * a + ms * x - (q + 1) * h
                        if lhs - rhs != 1:
                            g6 = False
                s = s + 1
            d = d + 1
        p = p + 1
    print("GATE 6 (odd-M_s exact difference = 1):", "PASS" if g6 else "FAIL")
    if g6:
        passed = passed + 1

    # Gate 7: Exact benchmarks (Table 1)
    benchmarks = [
        (4, 2, 23),
        (6, 2, 47),
        (7, 2, 69),
        (8, 2, 79),
        (8, 3, 139),
        (10, 5, 430),
        (12, 8, 1190),
        (20, 4, 1250),
        (50, 7, 15887),
    ]
    g7 = True
    idx = 0
    while idx < len(benchmarks):
        bp, bd, expected = benchmarks[idx]
        if closed_form_F(bp, bd, negative_mode) != expected:
            g7 = False
        idx = idx + 1
    print("GATE 7 (Table 1 exact benchmarks):", "PASS" if g7 else "FAIL")
    if g7:
        passed = passed + 1

    # Gate 8: Direct comparison rule V(s_sat - 1) > V(s_sat) <=> M_prev >= 1 and j_prev >= j_sat
    g8 = True
    p = 4
    while p <= 25:
        d = 2
        while d <= p + 4:
            s_sat = 1 + ceil_div(p - 3, d + 1)
            j_sat = min_val(floor_div(d + 1, 2), d - 1)
            s_prev = s_sat - 1
            m_prev = d + 4 - p if s_prev == 1 else s_prev * (d + 1) - p + 3
            j_cap = d + 1 if s_prev == 1 else d - 1
            pred = (m_prev >= 1) and (min_val(floor_div(m_prev, 2), j_cap) >= j_sat)
            actual = column_max_formula(p, d, s_prev) > column_max_formula(p, d, s_sat)
            if pred != actual:
                g8 = False
            d = d + 1
        p = p + 1
    print("GATE 8 (single-branch selection equivalence):", "PASS" if g8 else "FAIL")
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
