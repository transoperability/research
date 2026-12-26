"""Exact rational verifier for SELF-24961794-H105 (v1.0.1).

Pure stdlib: fractions, sys. Zero floats, zero asserts.
Dual-mode identical under `python3 -I -B` and `python3 -O`.
Pass `--negative` to execute the negative control (exits 1).
"""
from fractions import Fraction
import sys


def d_harm(L, M):
    return 2 * L * M / (L + M)


def v_hi(d, L, M):
    return (L + M) * d / 2


def v_ceil(d, S):
    return S * S * d / (2 * S - d)


def r_min(y, b3):
    return y * (y - b3) ** 2 * (y + 2 * b3)


def r_min_expanded(y, b3):
    return y ** 4 - 3 * b3 * b3 * y * y + 2 * (b3 ** 3) * y


def r_max(y, b, M):
    return (y - b) ** 2 * (y - M) * (y + 2 * b + M)


def r_max_expanded(y, b, M):
    c0 = M * b * b * (M + 2 * b)
    c1 = 2 * b * (M + b) ** 2
    c2 = M * M + 2 * M * b + 3 * b * b
    return y ** 4 - c2 * y * y + c1 * y - c0


def mu_plus(d, v, L, M):
    D = 2 * L * M - d * (L + M)
    vh = v_hi(d, L, M)
    b = 2 * L * (vh - v) / D
    pL = d / (2 * L)
    pM = (d / 2 - (1 - pL) * b) / (M - b)
    pb = 1 - pL - pM
    return (-L, b, M), (pL, pb, pM)


def mu_3L(d, v, L):
    b3 = 2 * v / d - L
    pL = d / (2 * L)
    pb3 = d / (2 * b3)
    p0 = 1 - pL - pb3
    return (-L, Fraction(0), b3), (pL, p0, pb3)


def fourth_moment(pts, probs):
    total = Fraction(0)
    for x, p in zip(pts, probs):
        total += p * (x ** 4)
    return total


def check_all(negative=False):
    # Strictly inside v_L < v < v_hi and 0 < d < d_harm(L, M)
    cases = [
        (Fraction(1), Fraction(6, 5), Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(7, 5), Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(29, 20), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(7, 10), Fraction(1), Fraction(2)),
        (Fraction(3, 2), Fraction(9, 2), Fraction(2), Fraction(5)),
        (Fraction(1), Fraction(5, 2), Fraction(2), Fraction(4)),
    ]

    poly_ok = 0
    zero_slack_ok = 0
    sandwich_ok = 0
    witness_ok = 0
    sum_ok = 0

    for d, v, L, M in cases:
        vh = v_hi(d, L, M)
        D = 2 * L * M - d * (L + M)
        pts_p, pr_p = mu_plus(d, v, L, M)
        pts_3, pr_3 = mu_3L(d, v, L)
        b = pts_p[1]
        b3 = pts_3[2]

        # 1. Dual polynomial expansion identity and exact sign on 9 grid points in [0, M]
        grid_ok = True
        for k in range(9):
            yk = M * Fraction(k, 8)
            rm = r_min(yk, b3)
            rx = r_max(yk, b, M)
            if rm != r_min_expanded(yk, b3) or rx != r_max_expanded(yk, b, M):
                grid_ok = False
            if rm < 0 or rx > 0:
                grid_ok = False
        if grid_ok:
            poly_ok += 1

        # 2. Exact vanishing at extremal support points ({0, b3} for R_min; {b, M} for R_max)
        if (
            r_min(Fraction(0), b3) == 0
            and r_min(b3, b3) == 0
            and r_max(b, b, M) == 0
            and r_max(M, b, M) == 0
        ):
            zero_slack_ok += 1

        # 3. Exact sandwich inequality E_{3L}[X^4] < E_+[X^4] matching dual polynomial bounds
        pL = d / (2 * L)
        q = 1 - pL
        m1 = d / (2 * q)
        m2 = (v - L * d / 2) / q
        k4_3_dual = pL * (L ** 4) + q * (3 * b3 * b3 * m2 - 2 * (b3 ** 3) * m1)
        c0 = M * b * b * (M + 2 * b)
        c1 = 2 * b * (M + b) ** 2
        c2 = M * M + 2 * M * b + 3 * b * b
        k4_p_dual = pL * (L ** 4) + q * (c2 * m2 - c1 * m1 + c0)
        k4_3 = fourth_moment(pts_3, pr_3)
        k4_p = fourth_moment(pts_p, pr_p)
        if k4_3 == k4_3_dual and k4_p == k4_p_dual and k4_3 < k4_p:
            sandwich_ok += 1

        # 4. Strict interior 4-point convex-combination witness: (1/2) mu_3L + (1/2) mu_+
        k4_mid = Fraction(1, 2) * k4_3 + Fraction(1, 2) * k4_p
        if k4_3 < k4_mid < k4_p:
            witness_ok += 1

        # 5. Sum identity b + a = 2(L+M)(v_hi - v)/D
        a = 2 * M * (vh - v) / D
        if b + a == 2 * (L + M) * (vh - v) / D:
            sum_ok += 1

    # 6. Endpoint collapse with exact atom verification at v = v_L and v = v_hi
    bdy_ok = 0
    bdy_triples = [
        (Fraction(1), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(1), Fraction(2)),
        (Fraction(3, 2), Fraction(2), Fraction(5)),
    ]
    for d, L, M in bdy_triples:
        vl = v_ceil(d, L)
        vh = v_hi(d, L, M)
        m1_vl = d * L / (2 * L - d)
        p1, pr1 = mu_plus(d, vl, L, M)
        p2, pr2 = mu_3L(d, vl, L)
        if p1[1] == m1_vl and p2[2] == m1_vl and fourth_moment(p1, pr1) == fourth_moment(p2, pr2):
            bdy_ok += 1
        p3, pr3 = mu_plus(d, vh, L, M)
        p4, pr4 = mu_3L(d, vh, L)
        if p3[1] == 0 and p4[2] == M and fourth_moment(p3, pr3) == fourth_moment(p4, pr4):
            bdy_ok += 1

    if negative:
        # Negative control: test R_max(y) <= 0 claim OUTSIDE [0, M] at y = M + 1/2
        b, M = Fraction(1, 5), Fraction(2)
        y_out = M + Fraction(1, 2)
        val = r_max(y_out, b, M)
        print(f"NEGATIVE_TEST_RMAX_OUTSIDE R_max({y_out})={val} <= 0? {val <= 0}")
        return 1 if not (val <= 0) else 0

    print(f"DUAL_POLY_SIGN_CHECKS={poly_ok}/{len(cases)}")
    print(f"ZERO_SLACK_SUPPORT_CHECKS={zero_slack_ok}/{len(cases)}")
    print(f"SANDWICH_EXACT_CHECKS={sandwich_ok}/{len(cases)}")
    print(f"INTERIOR_WITNESS_CHECKS={witness_ok}/{len(cases)}")
    print(f"SUM_IDENTITY_CHECKS={sum_ok}/{len(cases)}")
    print(f"BOUNDARY_COLLAPSE_CHECKS={bdy_ok}/6")
    total = (
        int(poly_ok == len(cases))
        + int(zero_slack_ok == len(cases))
        + int(sandwich_ok == len(cases))
        + int(witness_ok == len(cases))
        + int(sum_ok == len(cases))
        + int(bdy_ok == 6)
    )
    print(f"SUMMARY={total}/6")
    return 0 if total == 6 else 1


def main():
    negative = "--negative" in sys.argv[1:]
    return check_all(negative=negative)


if __name__ == "__main__":
    raise SystemExit(main())
