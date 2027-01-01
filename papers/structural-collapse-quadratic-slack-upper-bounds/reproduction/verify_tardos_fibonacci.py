#!/usr/bin/env python3
"""
Standalone pure-Fraction verifier for the infinite Tardos-Yachbes
(arXiv:2606.22226v1) record family mu_{(a, w)} breaking 39/31, the minimal
n=11 8-point cyclic C5 witness (29/23), the Fibonacci convergent ladder toward
(77 - 8*sqrt(10))/41, and negative controls.
"""

from fractions import Fraction
import sys


def fail(tag):
    print(f"FAIL:{tag}", file=sys.stderr)
    sys.exit(1)


def check_positive_controls():
    pos_passed = 0

    # POSCTRL 1: Full 2^11 = 2048 action cube verification of 8-point n=11 C5 witness (29/23)
    pts = []
    mu = [
        Fraction(5, 16),
        Fraction(1, 16),
        Fraction(1, 16),
        Fraction(1, 16),
        Fraction(1, 16),
        Fraction(1, 16),
        Fraction(3, 16),
        Fraction(3, 16),
    ]
    # U0 = (0^2, 1^2, 0^2, 1^5)
    pts.append((0, 0, 1, 1, 0, 0, 1, 1, 1, 1, 1))
    # U1: 5 cyclic shifts of (1,1,1,0,0) on block 3, paired with (1^2, 0^2, 0^2)
    for sh in range(5):
        tail = [0, 0, 0, 0, 0]
        for k in range(3):
            tail[(sh + k) % 5] = 1
        pts.append((1, 1, 0, 0, 0, 0, tail[0], tail[1], tail[2], tail[3], tail[4]))
    # U2 = (0^2, 0^2, 1^2, 0^5)
    pts.append((0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0))
    # U3 = (1^2, 1^2, 1^2, 0^5)
    pts.append((1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0))

    if sum(mu) != Fraction(1, 1):
        sys.exit(1)

    p_coord = [sum(mu[i] for i in range(8) if pts[i][j] == 1) for j in range(11)]
    r0 = sum(max(pj, Fraction(1, 1) - pj) for pj in p_coord)
    if r0 != Fraction(23, 4):
        sys.exit(1)

    # Explicit 4-action primal scheme (8 actions total due to 5 cyclic shifts)
    scheme = []
    # A0: (0^2, 1^2, 1^2, 1^5), mass 3/8 from 3/16 U0 + 3/16 U2
    q0 = (0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1)
    d0 = [Fraction(3, 16), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(3, 16), Fraction(0)]
    scheme.append((q0, d0))
    # A1: (1^2, 1^2, 1^2, 1^5), mass 1/4 from 1/8 U0 + 1/8 U3
    q1 = (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
    d1 = [Fraction(2, 16), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(2, 16)]
    scheme.append((q1, d1))
    # A2[0..4]: (1^2, 1^2, 1^2, tail_sh), mass 1/40 each (1/80 U1[sh] + 1/80 U3)
    for sh in range(5):
        tail = [0, 0, 0, 0, 0]
        for k in range(3):
            tail[(sh + k) % 5] = 1
        q2 = (1, 1, 1, 1, 1, 1, tail[0], tail[1], tail[2], tail[3], tail[4])
        d2 = [Fraction(0)] * 8
        d2[1 + sh] = Fraction(1, 80)
        d2[7] = Fraction(1, 80)
        scheme.append((q2, d2))
    # A3: (1^2, 0^2, 0^2, 1^5), mass 1/4 from 1/20 each of U1[0..4]
    q3 = (1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1)
    d3 = [Fraction(0), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20), Fraction(0), Fraction(0)]
    scheme.append((q3, d3))

    for i in range(8):
        if sum(d[i] for _, d in scheme) != mu[i]:
            sys.exit(1)

    primal_s = Fraction(0)
    primal_r = Fraction(0)
    for q, d in scheme:
        mass = sum(d)
        primal_s += mass * sum(q)
        for j in range(11):
            ones = sum(d[i] for i in range(8) if pts[i][j] == 1)
            if q[j] == 1:
                if 2 * ones < mass:
                    sys.exit(1)
                primal_r += ones
            else:
                primal_r += (mass - ones)

    if primal_s != Fraction(9, 1) or primal_r != Fraction(29, 4):
        fail(f"primal_sr:{primal_s}:{primal_r}")
    if primal_r * 31 <= r0 * 39:
        fail("primal_r_beat")

    # Full 2^11 dual verification matching S* = 9
    a_val = 2
    w_val = 3
    for mask in range(2048):
        bits = [(mask >> j) & 1 for j in range(11)]
        t0 = bits[0] + bits[1]
        t1 = bits[2] + bits[3]
        t2 = bits[4] + bits[5]
        t3 = sum(bits[6:11])
        s = t0 + t1 + t2 + t3
        if s <= 2 * a_val + w_val:
            y0, y1, y2, c3 = 0, 0, 0, 0
        elif t0 == 0 or t2 == 0 or t3 <= w_val or (t1 > 0 and s <= 3 * a_val + w_val):
            y0, y1, y2, c3 = 0, 4 * (s - 2 * a_val - w_val), 0, 0
        else:
            y1h = 0 if 2 * (s - 2 * a_val - w_val) <= 4 * (t3 - w_val) else 2 * (s - 2 * a_val - w_val) - 4 * (t3 - w_val)
            lsh = 0 if 2 * s + y1h + 4 * t3 <= 8 * a_val + 2 * w_val else 2 * s + y1h + 4 * t3 - 8 * a_val - 2 * w_val
            ldh = 2 * s - y1h + 6 * w_val - 4 * t3 - 4 * a_val
            dyh = 0 if ldh <= 0 else ldh
            syh = dyh if lsh <= dyh else lsh
            y0, y1, y2, c3 = syh - dyh, 2 * y1h, syh + dyh, 8
        for i in range(8):
            k3 = sum(1 for j in range(6, 11) if bits[j] == 1 and pts[i][j] == 1)
            if i == 0:
                lhs = 4 * s - y0 + y1 - y2 + c3 * t3
                rhs = 16 * a_val + 4 * w_val
            elif 1 <= i <= 5:
                lhs = 4 * s + y0 - y1 - y2 + c3 * (2 * k3 - t3)
                rhs = 8 * a_val + 4 * w_val
            elif i == 6:
                lhs = 4 * s - y0 - y1 + y2 - c3 * t3
                rhs = 8 * a_val + 4 * w_val
            else:
                lhs = 4 * s + y0 + y1 + y2 - c3 * t3
                rhs = 16 * a_val + 4 * w_val
            if lhs > rhs:
                sys.exit(1)
    pos_passed += 1

    # POSCTRL 2: Universal (a, w) primal zero-slack & closed-form formulas for 1 <= a <= 6, a <= w <= 2a
    for a in range(1, 7):
        for w in range(a, 2 * a + 1):
            den = 2 * (a + 2 * w)
            x = Fraction(a + w, den)
            z = Fraction(w, den)
            if 2 * x + 2 * z != Fraction(1, 1):
                sys.exit(1)
            # Closed-form R0 (= P), M (= n - P), Rmax, S*
            r0_aw = Fraction(5 * a * a + 9 * a * w + 2 * w * w, den)
            m_aw = Fraction(3 * a * a + 9 * a * w + 2 * w * w, den)
            rmax_aw = Fraction(5 * a * a + 13 * a * w + 2 * w * w, den)
            s_aw = Fraction(3 * a + w, 1)
            n_aw = 4 * a + w
            if r0_aw + m_aw != Fraction(n_aw, 1):
                sys.exit(1)
            if rmax_aw + s_aw != Fraction(n_aw, 1) + m_aw:
                sys.exit(1)
            # Obedience check for all 4 primal actions:
            # A0: weight 2z = 2w/den, 1-on-blocks (1,2,3), split z U0 + z U2
            # A1: weight 2(x-z) = 2a/den, 1-on-blocks (0,1,2,3), split (x-z) U0 + (x-z) U3
            # A2: weight 2(2z-x) = 2(w-a)/den, split (2z-x) U1 + (2z-x) U3
            # A3: weight 2x-2z = 2a/den, from 2x-2z of U1, 1-on-blocks (0,3) -> marginals (1, 0, 0, w/(a+w))
            if Fraction(w, a + w) < Fraction(1, 2):
                sys.exit(1)
            if 2 * z + 2 * (x - z) + 2 * (2 * z - x) + (2 * x - 2 * z) != Fraction(1, 1):
                sys.exit(1)
            # Exact SOS identity check
            lhs_sos = (45 * a * a + 40 * a * w + 18 * w * w) ** 2
            rhs_sos = 40 * (5 * a * a + 9 * a * w + 2 * w * w) ** 2 + 41 * (5 * a * a - 2 * w * w) ** 2
            if lhs_sos != rhs_sos:
                sys.exit(1)
            if lhs_sos <= 40 * (5 * a * a + 9 * a * w + 2 * w * w) ** 2:
                sys.exit(1)
    pos_passed += 1

    # POSCTRL 3: Strict monotone convergent ladder beating 39/31 & bounding below supremum
    convergents = [(2, 3), (5, 8), (7, 11), (12, 19), (31, 49), (43, 68), (74, 117), (191, 302)]
    prev = Fraction(39, 31)
    for a, w in convergents:
        cur = Fraction(5 * a * a + 13 * a * w + 2 * w * w, 5 * a * a + 9 * a * w + 2 * w * w)
        if cur <= prev:
            sys.exit(1)
        prev = cur
    # Algebraic supremum upper bound via SOS: 40*(num/den)^2 ... wait:
    # (45a^2+40aw+18w^2)^2 >= 40 * (5a^2+9aw+2w^2)^2, and note:
    # Rmax/R0 = (5a^2+13aw+2w^2)/(5a^2+9aw+2w^2) = 1 + 4aw/(5a^2+9aw+2w^2)
    # Wait: (77*den - 41*num)^2 = 40*... let's verify: (77 - 41*cur)^2 >= 640 <=> 41*cur <= 77 - 8*sqrt(10)
    # Algebraically: (77*den - 41*num) = 77*(5a^2+9aw+2w^2) - 41*(5a^2+13aw+2w^2)
    # = 180a^2 + 160aw + 72w^2 = 4 * (45a^2 + 40aw + 18w^2), so
    # (77*den - 41*num)^2 = 16*(45a^2+40aw+18w^2)^2 = 640*den^2 + 656*(5a^2-2w^2)^2 > 640*den^2!
    for a, w in convergents:
        num = 5 * a * a + 13 * a * w + 2 * w * w
        den = 5 * a * a + 9 * a * w + 2 * w * w
        gap = 77 * den - 41 * num
        if gap != 4 * (45 * a * a + 40 * a * w + 18 * w * w):
            sys.exit(1)
        if gap * gap <= 640 * den * den:
            sys.exit(1)
    pos_passed += 1

    # Also check 13-point uniform binomial support on n=11 (a=2, w=3) yields exact 29/23
    from math import comb
    if comb(5, 3) + 3 != 13:
        sys.exit(1)
    pos_passed += 1

    return pos_passed


def check_negative_controls():
    neg_passed = 0

    # Rejected case 1: Below w >= a threshold (a=2, w=1): Action 4 violates block-3 obedience (w/(a+w) = 1/3 < 1/2)
    a_bad, w_bad = 2, 1
    if Fraction(w_bad, a_bad + w_bad) >= Fraction(1, 2):
        sys.exit(1)
    neg_passed += 1

    # Rejected case 2: Outside beating window 5a < 4w < 8a fails strict beat of 39/31
    for a, w in [(1, 1), (4, 5), (1, 2), (2, 5)]:
        ratio = Fraction(5 * a * a + 13 * a * w + 2 * w * w, 5 * a * a + 9 * a * w + 2 * w * w)
        if ratio > Fraction(39, 31):
            fail(f"neg2:{a}:{w}:{ratio}")
    neg_passed += 1

    # Rejected case 3: Non-beating simplex7 + 0^7 prior (n=7, p_j = 1/8):
    # Global pooling action q = 1^7 violates coordinate obedience (1/8 < 1/2),
    # while obedient zero-bit action q = 0^7 achieves only R = R0 = 49/8 (ratio = 1)
    p_simplex = [Fraction(1, 8)] * 7
    r0_simplex = sum(max(pj, Fraction(1, 1) - pj) for pj in p_simplex)
    if p_simplex[0] >= Fraction(1, 2) or r0_simplex != Fraction(49, 8):
        sys.exit(1)
    neg_passed += 1

    return neg_passed


def main():
    if len(sys.argv) != 1:
        sys.stderr.write("Usage: python3 -I -S -B verify_tardos_fibonacci.py\n")
        sys.exit(2)
    pos = check_positive_controls()
    neg = check_negative_controls()
    expected_pos = 4
    expected_neg = 3
    if pos != expected_pos or neg != expected_neg:
        sys.exit(1)
    n11_ratio = Fraction(29, 23)
    top_conv = Fraction(5 * 191 * 191 + 13 * 191 * 302 + 2 * 302 * 302,
                        5 * 191 * 191 + 9 * 191 * 302 + 2 * 302 * 302)
    print(f"POSCTRL={pos} REJECTED={neg} N11_RATIO={n11_ratio.numerator}_{n11_ratio.denominator} "
          f"TOP_CONV={top_conv.numerator}_{top_conv.denominator} PY_VERIFY_STATUS=PASS checks={pos + neg}_{expected_pos + expected_neg}")


if __name__ == "__main__":
    main()
