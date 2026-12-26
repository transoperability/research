"""Pure-integer verifier for the normalized Apery quotient lemma and
O(1) closed-form genus g(S) of S = <x, x-d, x-1, x+1> with x = p*d + 2,
for all p >= 4 and d >= 2.

Standard library only (sys). No floating point, no division/modulo
operators, no assert statements.
"""

import sys


def floor_div(num, den):
    """Exact floor division for num >= 0, den > 0 using doubling subtraction."""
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


def min_val(a, b):
    return a if a <= b else b


def tri(n):
    """Exact triangular number n*(n+1)/2 for n >= 0 without division."""
    if n <= 0:
        return 0
    # One of n, n+1 is even
    a = n
    b = n + 1
    if floor_div(a, 2) * 2 == a:
        return floor_div(a, 2) * b
    return a * floor_div(b, 2)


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


def exact_genus_from_decoder(p, d):
    """Ground-truth genus g(S) = sum_t (A(t) + t)/x - (x - 1)."""
    x = p * d + 2
    total_q = 0
    t = 0
    while t < x:
        at = global_decoder(p, d, t)
        q = floor_div(at + t, x)
        if q * x != at + t:
            return -1
        total_q = total_q + q
        t = t + 1
    return total_q - (x - 1)


def c_sat_formula(d):
    """Exact C_sat = floor((d^2 + 2*d - 1) / 4) for d >= 2."""
    return floor_div(d * d + d + d - 1, 4)


def o1_genus(p, d, perturb=False):
    """O(1) closed-form genus g(S) for all p >= 4 and d >= 2."""
    x = p * d + 2
    s_sat = 1 + ceil_div(p - 3, d + 1)

    # 1. Saturated right plateau (s = s_sat .. p)
    n_sat = p - s_sat + 1
    sum_sat = d * tri(p - s_sat) + n_sat * c_sat_formula(d)

    # 2. Transition column (s_prev = s_sat - 1)
    s_prev = s_sat - 1
    j_prev = d + 1 if s_prev == 1 else d - 1
    m_prev = (d + 4 - p) if s_prev == 1 else (s_prev * (d + 1) - p + 3)
    if m_prev <= 0:
        c_prev = (j_prev + 1) * m_prev - tri(j_prev)
    else:
        rp = min_val(floor_div(m_prev, 2), j_prev)
        c_prev = rp * (rp + 1) + (j_prev - rp) * m_prev - tri(j_prev)
    sum_prev = (j_prev + 1) * (p - s_prev) + c_prev

    # 3. Unsaturated left ramp (s = 1 .. L := s_sat - 2)
    l_cnt = s_sat - 2
    sum_left = 0
    if l_cnt >= 1:
        sum_left = d * d * tri(l_cnt) + l_cnt * (3 * d - tri(d - 1)) + 5

    res = sum_sat + sum_prev + sum_left - (x - 1)
    if perturb and p == 8 and d == 3:
        return res + 1
    return res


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


def run_gates(negative_mode):
    passed = 0
    total = 8

    # Gate 1: Normalized quotient identity q(kd+j) = k + min(j, M_s - j)
    g1 = True
    p = 4
    while p <= 14:
        d = 2
        while d <= p + 2:
            x = p * d + 2
            s = 1
            while s <= p:
                k = p - s
                jk = d + 1 if s == 1 else d - 1
                ms = (d + 4 - p) if s == 1 else min_val(s * (d + 1) - p + 3, d + 1)
                j = 0
                while j <= jk:
                    t = k * d + j
                    at = global_decoder(p, d, t)
                    rhs = k + min_val(j, ms - j)
                    if at + t != rhs * x:
                        g1 = False
                    j = j + 1
                s = s + 1
            d = d + 1
        p = p + 1
    print("GATE 1 (normalized quotient q(kd+j) identity):", "PASS" if g1 else "FAIL")
    if g1:
        passed = passed + 1

    # Gate 2: C_sat parity-free identity floor((d^2 + 2d - 1)/4)
    g2 = True
    d = 2
    while d <= 40:
        r = floor_div(d + 1, 2)
        direct = r * (r + 1) + (d - 1 - r) * (d + 1) - tri(d - 1)
        if direct != c_sat_formula(d):
            g2 = False
        d = d + 1
    print("GATE 2 (C_sat = floor((d^2+2d-1)/4)):", "PASS" if g2 else "FAIL")
    if g2:
        passed = passed + 1

    # Gate 3: Constant boundary adjustment +5 at s = 1 (when L >= 1)
    g3 = True
    p = 6
    while p <= 30:
        d = 2
        while d <= p - 3:
            s_sat = 1 + ceil_div(p - 3, d + 1)
            if s_sat >= 3:
                m1 = d + 4 - p
                # Direct sum of column s=1 with J_1 = d+1
                sum_full = (d + 2) * (p - 1) + (d + 2) * m1 - tri(d + 1)
                # Base formula with J = d-1
                sum_base = d * d + 3 * d - tri(d - 1)
                if sum_full - sum_base != 5:
                    g3 = False
            d = d + 1
        p = p + 1
    print("GATE 3 (left boundary excess = constant 5):", "PASS" if g3 else "FAIL")
    if g3:
        passed = passed + 1

    # Gate 4: O(1) closed-form genus vs decoder ground truth (p=4..16, d=2..p+2)
    g4 = True
    p = 4
    while p <= 16:
        d = 2
        while d <= p + 2:
            if o1_genus(p, d, negative_mode) != exact_genus_from_decoder(p, d):
                g4 = False
            d = d + 1
        p = p + 1
    print("GATE 4 (O(1) genus vs decoder):", "PASS" if g4 else "FAIL")
    if g4:
        passed = passed + 1

    # Gate 5: Non-negative symmetry defect 2*g(S) >= F(S) + 1
    g5 = True
    p = 4
    while p <= 28:
        d = 2
        while d <= p + 4:
            if 2 * o1_genus(p, d, negative_mode) < o1_F(p, d) + 1:
                g5 = False
            d = d + 1
        p = p + 1
    print("GATE 5 (universal bound 2g(S) >= F(S) + 1):", "PASS" if g5 else "FAIL")
    if g5:
        passed = passed + 1

    # Gate 6: Exact Table 1 benchmarks (F and g)
    benchmarks = [
        (4, 2, 23, 12),
        (6, 2, 47, 26),
        (7, 2, 69, 35),
        (8, 2, 79, 45),
        (8, 3, 139, 78),
        (10, 5, 430, 234),
        (12, 8, 1190, 617),
        (20, 4, 1250, 664),
        (50, 7, 15887, 7964),
    ]
    g6 = True
    idx = 0
    while idx < len(benchmarks):
        bp, bd, ef, eg = benchmarks[idx]
        if o1_F(bp, bd) != ef or o1_genus(bp, bd, negative_mode) != eg:
            g6 = False
        idx = idx + 1
    print("GATE 6 (Table 1 benchmarks F and g):", "PASS" if g6 else "FAIL")
    if g6:
        passed = passed + 1

    # Gate 7: Exact d=2 symmetry check for p = 3m + 1 (2g = F + 1)
    g7 = True
    m = 1
    while m <= 12:
        p = 3 * m + 1
        if 2 * o1_genus(p, 2, negative_mode) != o1_F(p, 2) + 1:
            g7 = False
        m = m + 1
    print("GATE 7 (d=2, p=3m+1 symmetry 2g=F+1):", "PASS" if g7 else "FAIL")
    if g7:
        passed = passed + 1

    # Gate 8: Direct column sum identity for left ramp s=1..L (p=6..24, d=2..p-3)
    g8 = True
    p = 6
    while p <= 24:
        d = 2
        while d <= p - 3:
            s_sat = 1 + ceil_div(p - 3, d + 1)
            l_cnt = s_sat - 2
            if l_cnt >= 1:
                direct_l = 0
                s = 1
                while s <= l_cnt:
                    jk = d + 1 if s == 1 else d - 1
                    ms = s * (d + 1) - p + 3
                    direct_l = direct_l + (jk + 1) * (p - s) + (jk + 1) * ms - tri(jk)
                    s = s + 1
                formula_l = d * d * tri(l_cnt) + l_cnt * (3 * d - tri(d - 1)) + 5
                if direct_l != formula_l:
                    g8 = False
            d = d + 1
        p = p + 1
    print("GATE 8 (left ramp closed-form sum):", "PASS" if g8 else "FAIL")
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
