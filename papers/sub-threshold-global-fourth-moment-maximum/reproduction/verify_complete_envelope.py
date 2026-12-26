"""Exact rational verifier for SELF-24961794-H108 (v1.0.0).

Pure stdlib: fractions, sys. Zero floats, zero asserts.
Dual-mode identical under `python3 -I -B` and `python3 -O`.
Pass `--negative` to execute the negative control (exits 1).
"""
from fractions import Fraction
import sys


def v_hi(d, L, M):
    return (L + M) * d / 2


def v_R(d, M):
    return M * M * d / (2 * M - d)


def s_int(x, a, M):
    ax = x if x >= 0 else -x
    return (ax - a) ** 2 * (ax - M) * (ax + 2 * a + M)


def s_int_expanded(x, a, M):
    ax = x if x >= 0 else -x
    c0 = M * a * a * (M + 2 * a)
    c1 = 2 * a * (M + a) ** 2
    c2 = M * M + 2 * M * a + 3 * a * a
    return x ** 4 - c2 * x * x + c1 * ax - c0


def mu_int(d, v, M):
    a = (d * M - v) / (M - d)
    pM = (d - a) / (M - a)
    pm = d / (2 * a)
    pp = pm - (M / a) * pM
    return (-a, a, M), (pm, pp, pM)


def mu_minus(d, v, L, M):
    D = 2 * L * M - d * (L + M)
    vh = v_hi(d, L, M)
    a = 2 * M * (vh - v) / D
    pM = d / (2 * M)
    pL = (d / 2 - (1 - pM) * a) / (L - a)
    pa = 1 - pM - pL
    return (-L, -a, M), (pL, pa, pM)


def fourth_moment(pts, probs):
    total = Fraction(0)
    for x, p in zip(pts, probs):
        total += p * (x ** 4)
    return total


def k4_int_formula(d, v, M):
    num = (v - d * d) * (M ** 4) + 2 * (M ** 2) * (d ** 2) * v - (M * M + 2 * M * d) * (v * v) + (v ** 3)
    den = (M - d) ** 2
    return num / den


def k4_min_global(d, v, L):
    base = (v ** 3) / (d ** 2)
    if v <= L * d:
        return base
    return base + 3 * v * ((v - L * d) ** 2) / (d ** 2)


def check_all(negative=False):
    # Sub-threshold cases: 0 < d < L < M and d^2 <= v < v_R
    cases = [
        (Fraction(1, 2), Fraction(3, 10), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(2, 5), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(1, 2), Fraction(1), Fraction(2)),
        (Fraction(1, 2), Fraction(11, 20), Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(6, 5), Fraction(2), Fraction(4)),
        (Fraction(1), Fraction(2), Fraction(2), Fraction(5)),
    ]

    sign_ok = 0
    zero_ok = 0
    bound_ok = 0
    feas_ok = 0
    order_ok = 0

    for d, v, L, M in cases:
        pts, pr = mu_int(d, v, M)
        a = pts[1]
        c0 = M * a * a * (M + 2 * a)
        c1 = 2 * a * (M + a) ** 2
        c2 = M * M + 2 * M * a + 3 * a * a

        # 1. Exact sign S_int(x) <= 0 and expansion equality on 17 grid points spanning [-M, M]
        g_ok = True
        for k in range(-8, 9):
            xk = M * Fraction(k, 8)
            sv = s_int(xk, a, M)
            if sv != s_int_expanded(xk, a, M) or sv > 0:
                g_ok = False
        if g_ok:
            sign_ok += 1

        # 2. Exact zero set {-a, a, M} on [-L, M] and strict negativity at 0 and -L
        if (
            s_int(-a, a, M) == 0
            and s_int(a, a, M) == 0
            and s_int(M, a, M) == 0
            and s_int(-M, a, M) == 0
            and s_int(Fraction(0), a, M) < 0
            and s_int(-L, a, M) < 0
        ):
            zero_ok += 1

        # 3. Exact dual upper bound == direct E_{mu_int}[X^4] == closed-form formula
        k4_dir = fourth_moment(pts, pr)
        k4_dual = c2 * v - c1 * d + c0
        k4_cls = k4_int_formula(d, v, M)
        if k4_dir == k4_dual == k4_cls:
            bound_ok += 1

        # 4. Feasibility & strict containment in [-L, M]: 0 < a <= d < L < M, all masses > 0
        mean_x = sum(x * p for x, p in zip(pts, pr))
        mean_ax = sum((x if x >= 0 else -x) * p for x, p in zip(pts, pr))
        mean_x2 = sum(x * x * p for x, p in zip(pts, pr))
        if (
            0 < a <= d < L < M
            and sum(pr) == 1
            and pr[0] > 0 and pr[1] > 0 and pr[2] > 0
            and mean_x == 0 and mean_ax == d and mean_x2 == v
        ):
            feas_ok += 1

        # 5. Strict envelope ordering K_4^min(d, v; L) < E_{mu_int}[X^4]
        if k4_min_global(d, v, L) < k4_dir:
            order_ok += 1

    # 6. C^0 continuity & exact concave kink slope jump at v = v_R
    kink_ok = 0
    for d, L, M in [
        (Fraction(1, 2), Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(2), Fraction(4)),
        (Fraction(1), Fraction(2), Fraction(5)),
    ]:
        vr = v_R(d, M)
        val_int = k4_int_formula(d, vr, M)
        val_m = fourth_moment(*mu_minus(d, vr, L, M))
        val_ref = (M ** 4) * d * (4 * M * M - 6 * M * d + 3 * d * d) / ((2 * M - d) ** 3)
        slope_l = 2 * M * M * (2 * M * M + d * d) / ((2 * M - d) ** 2)
        slope_r = (
            4 * L * L * M * M - 4 * L * L * M * d + L * L * d * d
            + 4 * L * M * M * d - 2 * L * M * d * d + 3 * M * M * d * d
        ) / ((2 * M - d) ** 2)
        jump = (M - L) * (2 * M * (M + L) + d * (M - L)) / (2 * M - d)
        if val_int == val_m == val_ref and slope_l - slope_r == jump and jump > 0:
            kink_ok += 1

    if negative:
        # Negative control: evaluate S_int(x) OUTSIDE [-M, M] at x = M + 1/2
        a, M = Fraction(2, 5), Fraction(2)
        x_out = M + Fraction(1, 2)
        val = s_int(x_out, a, M)
        print(f"NEGATIVE_TEST_SINT_OUTSIDE S_int({x_out})={val} <= 0? {val <= 0}")
        return 1 if not (val <= 0) else 0

    print(f"DUAL_SIGN_CHECKS={sign_ok}/{len(cases)}")
    print(f"ZERO_SET_CHECKS={zero_ok}/{len(cases)}")
    print(f"EXACT_BOUND_CHECKS={bound_ok}/{len(cases)}")
    print(f"FEASIBILITY_CHECKS={feas_ok}/{len(cases)}")
    print(f"ENVELOPE_ORDER_CHECKS={order_ok}/{len(cases)}")
    print(f"KINK_TRANSITION_CHECKS={kink_ok}/3")
    total = (
        int(sign_ok == len(cases))
        + int(zero_ok == len(cases))
        + int(bound_ok == len(cases))
        + int(feas_ok == len(cases))
        + int(order_ok == len(cases))
        + int(kink_ok == 3)
    )
    print(f"SUMMARY={total}/6")
    return 0 if total == 6 else 1


def main():
    negative = "--negative" in sys.argv[1:]
    return check_all(negative=negative)


if __name__ == "__main__":
    raise SystemExit(main())
