"""Exact rational verifier for SELF-24961794-H102 (v1.0.0).

Pure stdlib: fractions, sys. Zero floats, zero asserts.
Dual-mode identical under `python3 -I -B` and `python3 -O`.
Pass `--negative` to execute the negative control (exits 1).
"""
from fractions import Fraction
import sys


def v_2pt(d, M):
    return M * M * d / (2 * M - d)


def g_2pt(d, M):
    return 2 * M ** 3 * d * (M - d) / ((2 * M - d) ** 2)


def q_max(a, d, v, M):
    return (2 * M - d) * a * a + M * (M - 2 * d) * a + M * (v - M * d)


def q_cross(a, d, v, M):
    return (3 * M - d) * a * a + (M * M - 2 * M * d - v) * a + M * (v - M * d)


def g_max_of_a(a, v, M):
    return ((M * M + 2 * a * a) * v - M * a * a * (M + 2 * a)) / M


def g_cross_of_a(a, v, M):
    return ((M * M - M * a + 4 * a * a) * v - M * a * a * (M + 3 * a)) / (M - a)


def check_all(negative=False):
    # 1. Exact v_2pt ceiling ordering d^2 < v_2pt < Md and exact 2-pt equality
    ceil_cases = [
        (Fraction(1, 2), Fraction(4)),
        (Fraction(1), Fraction(4)),
        (Fraction(7, 5), Fraction(4)),
        (Fraction(2), Fraction(5)),
        (Fraction(3), Fraction(6)),
        (Fraction(5, 2), Fraction(8)),
    ]
    ceil_ok = 0
    coalesce_ok = 0
    for d, M in ceil_cases:
        v2 = v_2pt(d, M)
        g2 = g_2pt(d, M)
        a_star = M * d / (2 * M - d)
        diff_lo = v2 - d * d
        diff_hi = M * d - v2
        eq_lo = d * (M - d) ** 2 / (2 * M - d)
        eq_hi = M * d * (M - d) / (2 * M - d)
        outer_eq = g2 * g2 * d * d - 4 * v2 ** 3 * (v2 - d * d)
        if diff_lo == eq_lo and diff_lo > 0 and diff_hi == eq_hi and diff_hi > 0 and outer_eq == 0:
            ceil_ok += 1
        if (
            a_star == v2 / M
            and q_max(a_star, d, v2, M) == 0
            and q_cross(a_star, d, v2, M) == 0
            and g_max_of_a(a_star, v2, M) == g2
            and g_cross_of_a(a_star, v2, M) == g2
        ):
            coalesce_ok += 1

    # 2. Exact common evaluation Q_max(v/M) == Q_cross(v/M) across sub-ceiling and super-ceiling fibers
    fiber_cases = [
        (Fraction(7, 5), Fraction(11, 4), Fraction(4)),   # v < v_2pt = 112/33 ≈ 3.394
        (Fraction(7, 5), Fraction(15, 4), Fraction(4)),   # v > v_2pt
        (Fraction(3, 2), Fraction(19, 5), Fraction(5)),   # v < v_2pt = 75/17 ≈ 4.412
        (Fraction(3, 2), Fraction(24, 5), Fraction(5)),   # v > v_2pt
        (Fraction(2), Fraction(6), Fraction(6)),          # v = v_2pt? 72/10=7.2, so v < v_2pt
        (Fraction(2), Fraction(8), Fraction(6)),          # v > v_2pt
    ]
    shared_ok = 0
    for d, v, M in fiber_cases:
        v2 = v_2pt(d, M)
        qm_vm = q_max(v / M, d, v, M)
        qc_vm = q_cross(v / M, d, v, M)
        rhs = -(M * M + v) * (2 * M - d) * (v2 - v) / (M * M)
        sign_ok = (qm_vm < 0) if (v < v2) else ((qm_vm > 0) if (v > v2) else (qm_vm == 0))
        if qm_vm == qc_vm and qm_vm == rhs and sign_ok:
            shared_ok += 1

    # 3. Exact endpoint threshold checks at a = M/2 and a = M/3
    thresh_cases = [
        (Fraction(3), Fraction(12, 5), Fraction(4)),   # M=4, d=3, v=12/5
        (Fraction(2), Fraction(5), Fraction(5)),       # M=5, d=2, v=5
        (Fraction(7, 5), Fraction(11, 4), Fraction(4)),
    ]
    thresh_ok = 0
    for d, v, M in thresh_cases:
        qm_half = q_max(M / 2, d, v, M)
        qc_third = q_cross(M / 3, d, v, M)
        rhs_half = M * (4 * M * M - 9 * M * d + 4 * v) / 4
        rhs_third = 2 * M * (3 * M * M - 8 * M * d + 3 * v) / 9
        if qm_half == rhs_half and qc_third == rhs_third:
            thresh_ok += 1

    # 4. Exact boundary threshold d/M = 2/3 (a_* = M/2) and d/M = 1/2 (a_* = M/3)
    d_half = Fraction(2)
    M_test = Fraction(4)
    a_star_half = M_test * d_half / (2 * M_test - d_half)
    d_two_third = Fraction(8, 3)
    a_star_two_third = M_test * d_two_third / (2 * M_test - d_two_third)
    ratio_ok = (a_star_half == M_test / 3) and (a_star_two_third == M_test / 2)

    if negative:
        d, M = Fraction(7, 5), Fraction(4)
        v_super = v_2pt(d, M) + Fraction(1, 10)
        qm_vm = q_max(v_super / M, d, v_super, M)
        print(f"NEGATIVE_TEST_SUPER_CEILING Q_max(v/M)={qm_vm} < 0? {qm_vm < 0}")
        return 1 if not (qm_vm < 0) else 0

    print(f"CEILING_ORDERING_CHECKS={ceil_ok}/{len(ceil_cases)}")
    print(f"COALESCENCE_AT_V2PT_CHECKS={coalesce_ok}/{len(ceil_cases)}")
    print(f"SHARED_EVAL_AT_VM_CHECKS={shared_ok}/{len(fiber_cases)}")
    print(f"ENDPOINT_THRESHOLD_CHECKS={thresh_ok}/{len(thresh_cases)}")
    print(f"RATIO_THRESHOLDS_OK={ratio_ok}")
    total_pass = (
        int(ceil_ok == len(ceil_cases))
        + int(coalesce_ok == len(ceil_cases))
        + int(shared_ok == len(fiber_cases))
        + int(thresh_ok == len(thresh_cases))
        + int(ratio_ok)
    )
    print(f"SUMMARY={total_pass}/5")
    return 0 if total_pass == 5 else 1


def main():
    negative = "--negative" in sys.argv[1:]
    return check_all(negative=negative)


if __name__ == "__main__":
    raise SystemExit(main())
