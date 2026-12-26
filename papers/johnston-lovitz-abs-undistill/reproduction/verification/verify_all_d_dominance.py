#!/usr/bin/env python3
"""
Exact pure-integer verifier for the all-d dominance polynomial certificates
and Theorem 3A/3B algebraic identities in Version 1.0.2.

Read-and-print only: stdlib sys only, zero float, zero assert, zero try,
zero division operators (/ or //), zero file writes.
Dual-mode: python3 -I -S -B -W error == python3 -I -S -B -O -W error.
"""

import sys


def check(cond, msg):
    if not cond:
        sys.stderr.write("CHECK_FAILED: " + msg + "\n")
        sys.exit(1)


def poly_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i in range(len(p)):
        for j in range(len(q)):
            r[i + j] += p[i] * q[j]
    return r


def poly_add(p, q):
    n = len(p) if len(p) > len(q) else len(q)
    out = []
    for i in range(n):
        pi = p[i] if i < len(p) else 0
        qi = q[i] if i < len(q) else 0
        out.append(pi + qi)
    return out


def poly_eval(p, x):
    acc = 0
    pw = 1
    for c in p:
        acc += c * pw
        pw *= x
    return acc


def poly_shift_deg3(c, d0):
    # Shift c0 + c1*d + c2*d^2 + c3*d^3 to d = d0 + u
    c0, c1, c2, c3 = c[0], c[1], c[2], c[3]
    u0 = c0 + c1 * d0 + c2 * d0 * d0 + c3 * d0 * d0 * d0
    u1 = c1 + 2 * c2 * d0 + 3 * c3 * d0 * d0
    u2 = c2 + 3 * c3 * d0
    u3 = c3
    return [u0, u1, u2, u3]


def main():
    neg = "--negative" in sys.argv

    # 1. Exact check of f_d(h_JL5(d)) - R_d(p_d) > 0 for d = 3..7 (cleared integer denominators)
    # h_JL5(d) = (100d + 1) / 101; since h_JL5(d) > d - 1 for d <= 101, include kink term.
    tiers_3_7 = (
        (3, 25, 2097),
        (4, 25, 2097),
        (5, 1, 55),
        (6, 1, 55),
        (7, 1, 29),
    )
    for d, a, b in tiers_3_7:
        # f_d((100d+1)/101) = ((100d+1)^2 + (d+1)*((102-d)^2 - 101^2)) / 101^2
        num_f = (100 * d + 1) * (100 * d + 1) + (d + 1) * ((102 - d) * (102 - d) - 10201)
        den_f = 10201
        num_R = d * (b * d + a)
        den_R = a * d + b
        lhs = num_f * den_R
        rhs = num_R * den_f
        check(lhs > rhs, "d=3..7 dominance at d=" + str(d))
    print("FINITE_3_7_THM5_DOM=PASS")

    # 2. All-d >= 8 polynomial certificate for p_8 = 496/9313
    t1 = [-10200, -10001, 10000]
    p8_poly = poly_add(
        poly_mul([9313, 496], t1),
        poly_mul([-10201 * 496, -10201 * 9313], [0, 1]),
    )
    sh8 = poly_shift_deg3(p8_poly, 8)
    expected_sh8 = [1181187552, 739743247, 112207591, 4960000]
    check(sh8 == expected_sh8, "P(8+u) exact coefficients")
    if neg:
        sh8[0] = -1
    for c in sh8:
        check(c > 0, "P(8+u) positive coefficient")
    print("ALL_D_GE8_THM5_POLY_DOM=PASS")

    # 3. All-d >= 18 universal-tier polynomial certificate for p_3 = 25/2097
    p3_poly = poly_add(
        poly_mul([2097, 25], t1),
        poly_mul([-10201 * 25, -10201 * 2097], [0, 1]),
    )
    sh18 = poly_shift_deg3(p3_poly, 18)
    expected_sh18 = [832359276, 197343086, 12828478, 250000]
    check(sh18 == expected_sh18, "P3(18+u) exact coefficients")
    for c in sh18:
        check(c > 0, "P3(18+u) positive coefficient")
    print("ALL_D_GE18_UNIV_POLY_DOM=PASS")

    # 4. Theorem 7 dominance for all d >= 8: p8 > 1/19
    check(496 * 19 - 9313 == 111, "496*19 - 9313 == 111 > 0")
    print("ALL_D_GE8_THM7_P8_GT_1_19=PASS")

    # 5. Theorem 3A: at t_d = 1/2, p = (d-2)/(2d-1) => R_d(p) = 2d, Q(d,p) = (d-1)(d+1)(d-5)/(2d-1)
    for d in range(3, 51):
        num_dp1 = d * (d - 2) + (2 * d - 1)
        check(num_dp1 == (d * d - 1), "dp+1 == (d^2-1)/(2d-1)")
        num_dpp = d * (2 * d - 1) + (d - 2)
        check(num_dpp == 2 * (d * d - 1), "d+p == 2(d^2-1)/(2d-1)")
        num_Q = (d - 2) * (d * d - 3 * d - 1) - 3 * (2 * d - 1)
        check(num_Q == (d - 1) * (d + 1) * (d - 5), "Q factorization")
    print("THM3A_IDENTITIES=PASS")

    # 6. Theorem 3B: at t_d = 1/2, (d-1)(1-p) == dp+1 == (d^2-1)/(2d-1)
    for d in range(3, 51):
        num_1mp = (2 * d - 1) - (d - 2)
        check((d - 1) * num_1mp == (d * d - 1), "Thm3B ratio == 2 identically")
    print("THM3B_IDENTITIES=PASS")

    print("STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
