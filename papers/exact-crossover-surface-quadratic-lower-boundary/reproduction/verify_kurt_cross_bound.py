"""Exact rational verifier for SELF-24961794-H101 (v1.0.0).

Pure stdlib: fractions, sys. Zero floats, zero asserts.
Dual-mode identical under `python3 -I -B` and `python3 -O`.
Pass `--negative` to execute the negative control (exits 1).
"""
from fractions import Fraction
import sys


def b_cross(a, M):
    return a * (M + 3 * a) / (M - a)


def b_min(a, M):
    return a + 2 * a * a / M


def moments_cross(a, M, th):
    b = b_cross(a, M)
    p2 = th * a / (a + b)
    p3 = (1 - th) * a / (a + M)
    p1 = 1 - p2 - p3
    d = a * p1 + b * p2 + M * p3
    v = a * a * p1 + b * b * p2 + M * M * p3
    g = -a * a * a * p1 + b * b * b * p2 + M * M * M * p3
    return b, p1, p2, p3, d, v, g


def q_cross(a, d, v, M):
    return (3 * M - d) * a * a + (M * M - 2 * M * d - v) * a + M * (v - M * d)


def q_max(a, d, v, M):
    return (2 * M - d) * a * a + M * (M - 2 * d) * a + M * (v - M * d)


def disc_cross(d, v, M):
    return (M * M - 2 * M * d - v) ** 2 + 4 * M * (3 * M - d) * (M * d - v)


def g_cross_of_a(a, v, M):
    return ((M * M - M * a + 4 * a * a) * v - M * a * a * (M + 3 * a)) / (M - a)


def r_poly(a, d, v, g, M):
    return (
        -M * d * a ** 3
        + d * (2 * v - M * M) * a * a
        + (2 * M * M * v + M * d * v - 2 * v * v - (2 * M - d) * g) * a
        - M * d * (M * v - g)
    )


def check_all(negative=False):
    cross_cases = [
        (Fraction(1), Fraction(4), Fraction(1, 2)),
        (Fraction(1), Fraction(5), Fraction(1, 3)),
        (Fraction(1), Fraction(6), Fraction(2, 3)),
        (Fraction(1), Fraction(7), Fraction(1, 4)),
        (Fraction(2), Fraction(8), Fraction(3, 5)),
        (Fraction(3, 2), Fraction(6), Fraction(1, 2)),
    ]

    slack_ok = 0
    quad_ok = 0
    order_ok = 0
    id_ok = 0

    for a, M, th in cross_cases:
        b, p1, p2, p3, d, v, g = moments_cross(a, M, th)
        r_val = a * a * (2 * M + b + 3 * a) / (M * (b - a) - 2 * a * a)
        alpha = -(2 * a + 2 * b + 2 * M)
        beta = b * b * M * M / (a * a)
        disc_minus = alpha * alpha - 4 * beta
        disc_minus_formula = -16 * a * (M + a) ** 2 / (M - a)
        if (
            0 < a < M / 3 and b_min(a, M) < b < M
            and p1 > 0 and p2 > 0 and p3 > 0
            and r_val == M
            and disc_minus == disc_minus_formula and disc_minus < 0
        ):
            slack_ok += 1

        qc = q_cross(a, d, v, M)
        dc = disc_cross(d, v, M)
        gc = g_cross_of_a(a, v, M)
        rv = r_poly(a, d, v, gc, M)
        if qc == 0 and dc > 0 and g == gc and rv == 0:
            quad_ok += 1

        qm = q_max(a, d, v, M)
        qm_formula = -a * a * th * (M - 3 * a) * (M + a) / (M - a)
        diff_q = q_cross(a, d, v, M) - q_max(a, d, v, M)
        if qm == qm_formula and qm < 0 and diff_q == a * (M * a - v):
            order_ok += 1

    # Off-surface polynomial factorization checks
    off_cases = [
        (Fraction(1), Fraction(4), Fraction(3, 2), Fraction(11, 4)),
        (Fraction(2), Fraction(9), Fraction(2), Fraction(5)),
        (Fraction(1, 2), Fraction(5), Fraction(4, 5), Fraction(3, 2)),
    ]
    for a, M, d, v in off_cases:
        gc = g_cross_of_a(a, v, M)
        qc = q_cross(a, d, v, M)
        rv = r_poly(a, d, v, gc, M)
        rhs = 2 * a * (M * a - v) * qc / (M - a)
        if rv == rhs and q_cross(a, d, v, M) - q_max(a, d, v, M) == a * (M * a - v):
            id_ok += 1

    # Merger boundary check at a = M/3
    a_m, M_m = Fraction(2), Fraction(6)
    merger_ok = (b_cross(a_m, M_m) == M_m)

    if negative:
        a, M, th = Fraction(1), Fraction(4), Fraction(1, 2)
        b, _, _, _, d, v, g = moments_cross(a, M, th)
        bad_q = q_max(a, d, v, M)
        print(f"NEGATIVE_TEST_QMAX_ON_CROSS Q_max(a_cross)={bad_q} == 0? {bad_q == 0}")
        return 1 if bad_q != 0 else 0

    n = len(cross_cases)
    print(f"CROSS_SLACK_CHECKS={slack_ok}/{n}")
    print(f"CROSS_QUADRATIC_CHECKS={quad_ok}/{n}")
    print(f"CROSS_ORDERING_CHECKS={order_ok}/{n}")
    print(f"OFF_SURFACE_IDENTITY_CHECKS={id_ok}/{len(off_cases)}")
    print(f"MERGER_AT_M3={merger_ok}")
    total_pass = (
        int(slack_ok == n)
        + int(quad_ok == n)
        + int(order_ok == n)
        + int(id_ok == len(off_cases))
        + int(merger_ok)
    )
    print(f"SUMMARY={total_pass}/5")
    return 0 if total_pass == 5 else 1


def main():
    negative = "--negative" in sys.argv[1:]
    return check_all(negative=negative)


if __name__ == "__main__":
    raise SystemExit(main())
