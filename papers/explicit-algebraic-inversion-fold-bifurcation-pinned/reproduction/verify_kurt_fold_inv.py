"""Exact rational verifier for SELF-24961794-H99 (v1.0.0).

Pure stdlib: fractions, sys. Zero floats, zero asserts.
Dual-mode identical under `python3 -I -B` and `python3 -O`.
Pass `--negative` to execute the negative control (exits 1).
"""
from fractions import Fraction
import sys


def moments(a, b, M, th):
    p2 = th * a / (a + b)
    p3 = (1 - th) * a / (a + M)
    p1 = 1 - p2 - p3
    d = a * p1 + b * p2 + M * p3
    v = a * a * p1 + b * b * p2 + M * M * p3
    g = -a * a * a * p1 + b * b * b * p2 + M * M * M * p3
    k = a ** 4 * p1 + b ** 4 * p2 + M ** 4 * p3
    return p1, p2, p3, d, v, g, k


def q_max(a, d, v, M):
    return (2 * M - d) * a * a + M * (M - 2 * d) * a + M * (v - M * d)


def disc_max(d, v, M):
    return M * (M ** 3 + 4 * M * M * d - 8 * M * v + 4 * d * v)


def g_max_of_a(a, v, M):
    return ((M * M + 2 * a * a) * v - M * a * a * (M + 2 * a)) / M


def r_poly(a, d, v, g, M):
    return (
        -M * d * a ** 3
        + d * (2 * v - M * M) * a * a
        + (2 * M * M * v + M * d * v - 2 * v * v - (2 * M - d) * g) * a
        - M * d * (M * v - g)
    )


def dr_da(a, d, v, g, M):
    return (
        -3 * M * d * a * a
        + 2 * d * (2 * v - M * M) * a
        + (2 * M * M * v + M * d * v - 2 * v * v - (2 * M - d) * g)
    )


def b_from_g(a, v, g, M):
    return (g - (M - a) * v) / (v - M * a)


def b_from_d(a, d, v, M):
    return a * (2 * v - (M + a) * d) / ((M + a) * d - 2 * M * a)


def check_all(negative=False):
    bmax_cases = [
        (Fraction(1), Fraction(4), Fraction(1, 2)),
        (Fraction(1), Fraction(5), Fraction(1, 3)),
        (Fraction(1), Fraction(6), Fraction(2, 3)),
        (Fraction(2), Fraction(8), Fraction(1, 4)),
        (Fraction(1), Fraction(3), Fraction(3, 5)),
        (Fraction(3), Fraction(10), Fraction(1, 2)),
    ]

    bmax_ok = 0
    fold_ok = 0
    for a, M, th in bmax_cases:
        b = a + 2 * a * a / M
        p1, p2, p3, d, v, g, _ = moments(a, b, M, th)
        qm = q_max(a, d, v, M)
        dm = disc_max(d, v, M)
        gm = g_max_of_a(a, v, M)
        rv = r_poly(a, d, v, gm, M)
        drv = dr_da(a, d, v, gm, M)
        rhs_r = 2 * a * (M * a - v) * qm / M
        rhs_dr = 2 * (M * a - v) * qm / M
        if (
            p1 > 0 and p2 > 0 and p3 > 0
            and 0 < a < M / 2 and b < M and 0 < th < 1
            and qm == 0 and dm > 0 and g == gm
        ):
            bmax_ok += 1
        if rv == 0 and drv == 0 and rv == rhs_r and drv == rhs_dr:
            fold_ok += 1

    pin_cases = [
        (Fraction(1), Fraction(2), Fraction(4), Fraction(1, 2)),
        (Fraction(1), Fraction(7, 4), Fraction(5), Fraction(1, 2)),
        (Fraction(1), Fraction(3, 2), Fraction(6), Fraction(2, 5)),
        (Fraction(2), Fraction(3), Fraction(10), Fraction(3, 5)),
        (Fraction(3, 2), Fraction(5, 2), Fraction(6), Fraction(1, 2)),
    ]

    inv_ok = 0
    for a, b, M, th in pin_cases:
        bmin = a + 2 * a * a / M
        bmax = min(M, a * (M + 3 * a) / (M - a))
        p1, p2, p3, d, v, g, _ = moments(a, b, M, th)
        rv = r_poly(a, d, v, g, M)
        bg = b_from_g(a, v, g, M)
        bd = b_from_d(a, d, v, M)
        th_rec = (a * M - v) / (a * (M - b))
        r0 = r_poly(Fraction(0), d, v, g, M)
        if (
            p1 > 0 and p2 > 0 and p3 > 0
            and 0 < a < M / 2 and bmin < b < bmax
            and rv == 0 and bg == b and bd == b and th_rec == th
            and r0 < 0
        ):
            inv_ok += 1

    # Polynomial factorization identities on symbolic-free rational grid
    id_cases = [
        (Fraction(1), Fraction(2), Fraction(4), Fraction(3, 2), Fraction(11, 4)),
        (Fraction(2), Fraction(3), Fraction(7), Fraction(5, 2), Fraction(6)),
        (Fraction(1, 2), Fraction(3, 2), Fraction(5), Fraction(4, 5), Fraction(3, 2)),
    ]
    id_ok = 0
    for a, _b, M, d, v in id_cases:
        gm = g_max_of_a(a, v, M)
        qm = q_max(a, d, v, M)
        rv = r_poly(a, d, v, gm, M)
        drv = dr_da(a, d, v, gm, M)
        if (
            rv == 2 * a * (M * a - v) * qm / M
            and drv == 2 * (M * a - v) * qm / M
        ):
            id_ok += 1

    if negative:
        a, M, th = Fraction(1), Fraction(4), Fraction(1, 2)
        b = a + 2 * a * a / M
        _, _, _, d, v, g, _ = moments(a, b, M, th)
        perturbed_gm = g + Fraction(1, 100)
        rv = r_poly(a, d, v, perturbed_gm, M)
        print(f"NEGATIVE_TEST_FOLD R(a_max, g_max+1/100)={rv} == 0? {rv == 0}")
        return 1 if rv != 0 else 0

    print(f"BMAX_QUADRATIC_CHECKS={bmax_ok}/{len(bmax_cases)}")
    print(f"FOLD_BIFURCATION_CHECKS={fold_ok}/{len(bmax_cases)}")
    print(f"PIN_INVERSION_CHECKS={inv_ok}/{len(pin_cases)}")
    print(f"OFF_WALL_IDENTITY_CHECKS={id_ok}/{len(id_cases)}")
    total_pass = int(bmax_ok == len(bmax_cases)) + int(fold_ok == len(bmax_cases)) + int(inv_ok == len(pin_cases)) + int(id_ok == len(id_cases))
    print(f"SUMMARY={total_pass}/4")
    return 0 if total_pass == 4 else 1


def main():
    negative = "--negative" in sys.argv[1:]
    return check_all(negative=negative)


if __name__ == "__main__":
    raise SystemExit(main())
