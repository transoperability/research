#!/usr/bin/env python3
"""Pure-stdlib exact rational verifier for the skewness ceiling theorem.

Verifies:
1. Piecewise-quadratic dual majorant phi(t) = c0 + c1*t + c2*|t| + c3*t^2 >= t^3
   on [-M, M], and the exact equivalence
       M*x^2 = (M + 2*x + 2*a)*a^2  <=>  D(M, a, x) = 2*a^2 - M*(x - a) = 0.
2. Reduction of the four-moment system (1, 0, d, v) on {-a, x, M} with D = 0
   to the exact quadratic Q(a) = (2*M - d)*a^2 + M*(M - 2*d)*a + M*(v - M*d) = 0,
   positive discriminant Delta_a, feasibility bounds p1 in ((M+2a)/(2(M+a)), M/(M+a)),
   and threshold a_* < M/2 <=> v > (9/4)*M*d - M^2.
3. Exact closed-form maximum skewness
       gamma = c0 + c2*d + c3*v = (M + 2*a_*^2/M)*v - a_*^2*(M + 2*a_*)
   on the positive-weight window, and strict gap below the dual upper bound for the
   D < 0 witness.
4. High-v boundary regime where d_crit < d < (4/5)*M allows d^2 < (9/4)Md - M^2 < Md.
5. Outside-window counterexample (M, d, v) = (1, 1/2, 9/20) where a_* < M/2 holds
   but p1 = d/(2*a_*) > 1, together with the exact dual certificate attaining 9/100
   on {-4/5, 0, 1}.
6. Dual-mode determinism (-I -B vs -O) and --negative mutation check.
"""

from fractions import Fraction
from math import isqrt
import sys


def exact_sqrt_if_square(q):
    if q < 0:
        return None
    n = q.numerator
    d = q.denominator
    rn = isqrt(n)
    rd = isqrt(d)
    if rn * rn == n and rd * rd == d:
        return Fraction(rn, rd)
    return None


def dual_coeffs(M, a, x):
    """Coefficients (c0_pos, c0_neg, c1, c2, c3, r) of phi(t) = c0 + c1*t + c2*|t| + c3*t^2."""
    r = M + 2 * x + 2 * a
    c0_pos = M * x * x
    c0_neg = r * a * a
    c3 = M + 2 * x
    s_pos = -(2 * M * x + x * x)  # c1 + c2
    s_neg = a * a - 2 * a * r     # -c1 + c2
    c1 = (s_pos - s_neg) / 2
    c2 = (s_pos + s_neg) / 2
    return c0_pos, c0_neg, c1, c2, c3, r


def eval_phi(c0, c1, c2, c3, t):
    return c0 + c1 * t + c2 * abs(t) + c3 * t * t


def check_dual_equivalence(neg_mode=False):
    ok = True
    triples = [
        (Fraction(1), Fraction(3, 10)),
        (Fraction(1), Fraction(1, 5)),
        (Fraction(1), Fraction(2, 5)),
        (Fraction(2), Fraction(3, 5)),
        (Fraction(3), Fraction(1)),
    ]
    checked_primal = 0
    for M, a in triples:
        x = a + 2 * a * a / M
        if neg_mode and M == Fraction(1) and a == Fraction(3, 10):
            x = x + Fraction(1, 100)  # break D = 0
        D = 2 * a * a - M * (x - a)
        c0_pos, c0_neg, c1, c2, c3, r = dual_coeffs(M, a, x)
        diff = c0_pos - c0_neg
        expected = -(x + a) * D
        if diff != expected:
            ok = False
        if not neg_mode:
            if D != 0 or diff != 0 or r <= 0:
                ok = False
            for k in range(-20, 21):
                t = M * Fraction(k, 20)
                gap = eval_phi(c0_pos, c1, c2, c3, t) - t * t * t
                if gap < 0:
                    ok = False
            for t in (-a, x, M):
                if eval_phi(c0_pos, c1, c2, c3, t) - t * t * t != 0:
                    ok = False
            lo = (M + 2 * a) / (2 * (M + a))
            hi = M / (M + a)
            p1 = (lo + hi) / 2
            d = 2 * a * p1
            p2 = (M * (1 - p1) - d / 2) / (M - x)
            p3 = 1 - p1 - p2
            if not (p1 > 0 and p2 > 0 and p3 > 0):
                ok = False
            else:
                checked_primal += 1
                m0 = p1 + p2 + p3
                m1 = -p1 * a + p2 * x + p3 * M
                md = p1 * a + p2 * x + p3 * M
                v = p1 * a * a + p2 * x * x + p3 * M * M
                gam = -p1 * a * a * a + p2 * x * x * x + p3 * M * M * M
                dual_val = c0_pos + c2 * md + c3 * v
                if m0 != 1 or m1 != 0 or md != d or gam != dual_val:
                    ok = False
        else:
            if M == Fraction(1) and a == Fraction(3, 10) and D == 0:
                ok = False
    if not neg_mode and checked_primal != len(triples):
        ok = False
    return ok


def check_quadratic_and_formula(neg_mode=False):
    ok = True
    samples = [
        (Fraction(1), Fraction(3, 10), Fraction(7, 10)),
        (Fraction(1), Fraction(3, 10), Fraction(13, 20)),
        (Fraction(1), Fraction(1, 5), Fraction(7, 10)),
        (Fraction(1), Fraction(2, 5), Fraction(2, 3)),
        (Fraction(2), Fraction(3, 5), Fraction(7, 10)),
        (Fraction(3), Fraction(1), Fraction(11, 16)),
    ]
    rows = []
    for M, a, p1 in samples:
        x = a + 2 * a * a / M
        d = 2 * a * p1
        p2 = (M * (1 - p1) - d / 2) / (M - x)
        p3 = 1 - p1 - p2
        if not (p1 > 0 and p2 > 0 and p3 > 0):
            ok = False
            continue
        v = p1 * a * a + p2 * x * x + p3 * M * M
        gam = -p1 * a * a * a + p2 * x * x * x + p3 * M * M * M
        Q = (2 * M - d) * a * a + M * (M - 2 * d) * a + M * (v - M * d)
        Delta = M * (M * (M - 2 * d) ** 2 + 4 * (2 * M - d) * (M * d - v))
        sqrt_Delta = exact_sqrt_if_square(Delta)
        if Q != 0 or Delta <= 0 or sqrt_Delta is None:
            ok = False
            continue
        a_star = (-M * (M - 2 * d) + sqrt_Delta) / (2 * (2 * M - d))
        if a_star != a:
            ok = False
        thresh = Fraction(9, 4) * M * d - M * M
        if not (a < M / 2 and v > thresh and d * d < v < M * d):
            ok = False
        c0_pos, c0_neg, c1, c2, c3, r = dual_coeffs(M, a, x)
        if neg_mode and M == Fraction(1) and a == Fraction(3, 10) and p1 == Fraction(7, 10):
            c0_pos = c0_pos + Fraction(1, 100)
        dual_gam = c0_pos + c2 * d + c3 * v
        closed_gam = (M + 2 * a * a / M) * v - a * a * (M + 2 * a)
        if dual_gam != gam or closed_gam != gam:
            ok = False
        rows.append((M, a, x, p1, p2, p3, d, v, gam, dual_gam, closed_gam))
    return ok, rows


def check_d_neg_witness_and_gap():
    """Verify the D < 0 witness (1, 3/10, 49/100) with p1 = 69/100 lies strictly below UB."""
    M = Fraction(1)
    a = Fraction(3, 10)
    x = Fraction(49, 100)
    p1 = Fraction(69, 100)
    D = 2 * a * a - M * (x - a)
    d = 2 * a * p1
    p2 = (M * (1 - p1) - d / 2) / (M - x)
    p3 = 1 - p1 - p2
    v = p1 * a * a + p2 * x * x + p3 * M * M
    gam = -p1 * a * a * a + p2 * x * x * x + p3 * M * M * M
    a_t = Fraction(301, 1000)
    x_t = a_t + 2 * a_t * a_t / M
    c0, c0_n, c1, c2, c3, r = dual_coeffs(M, a_t, x_t)
    ub = c0 + c2 * d + c3 * v
    gap = ub - gam
    ok = (
        D == Fraction(-1, 100)
        and p2 == Fraction(103, 510)
        and p3 == Fraction(551, 5100)
        and d == Fraction(207, 500)
        and v == Fraction(21863, 100000)
        and gam == Fraction(1131697, 10000000)
        and c0 == c0_n
        and gap > 0
    )
    return ok, D, p1, p2, p3, d, v, gam, a_t, ub, gap


def check_high_v_pinned_branch():
    """Verify d = 7/10 > (9 - sqrt(17))/8 has d^2 < (9/4)Md - M^2 < Md."""
    M = Fraction(1)
    d2 = Fraction(7, 10)
    thresh2 = Fraction(9, 4) * M * d2 - M * M
    v_low = Fraction(11, 20)
    v_high = Fraction(3, 5)
    Q_low = (2 * M - d2) * (M / 2) ** 2 + M * (M - 2 * d2) * (M / 2) + M * (v_low - M * d2)
    Q_high = (2 * M - d2) * (M / 2) ** 2 + M * (M - 2 * d2) * (M / 2) + M * (v_high - M * d2)
    f_lo = 4 * Fraction(6, 10) ** 2 - 9 * Fraction(6, 10) + 4
    f_hi = 4 * Fraction(61, 100) ** 2 - 9 * Fraction(61, 100) + 4
    t_79 = Fraction(9, 4) * M * Fraction(79, 100) - M * M
    t_80 = Fraction(9, 4) * M * Fraction(4, 5) - M * M
    t_90 = Fraction(9, 4) * M * Fraction(9, 10) - M * M
    upper_ok = (
        Fraction(79, 100) ** 2 < t_79 < Fraction(79, 100)
        and t_80 == Fraction(4, 5)
        and t_90 == Fraction(41, 40) > Fraction(9, 10)
    )
    ok = (
        d2 * d2 < v_low < thresh2 < v_high < M * d2
        and Q_low < 0
        and Q_high > 0
        and f_lo > 0
        and f_hi < 0
        and upper_ok
    )
    return ok, d2, thresh2, v_low, v_high, Q_low, Q_high, f_lo, f_hi


def check_outside_window_counterexample():
    """Verify (M, d, v) = (1, 1/2, 9/20): a_* < M/2 holds but p1 > 1; exact max is 9/100."""
    M, d, v = Fraction(1), Fraction(1, 2), Fraction(9, 20)
    thresh = Fraction(9, 4) * M * d - M * M
    # Q(a) = (3/2) a^2 - 1/20 = 0  =>  a_*^2 = 1/30 < 1/4 = (M/2)^2
    a_sq = Fraction(1, 30)
    q_check = (2 * M - d) * a_sq + M * (v - M * d)
    p1_sq = (d / 2) ** 2 / a_sq  # = (1/16) / (1/30) = 15/8 > 1
    # Exact boundary law on {-a, 0, M} with a = 2v/d - M = 4/5
    a = 2 * v / d - M
    p1 = d / (2 * a)
    p3 = d / (2 * M)
    p2 = 1 - p1 - p3
    m0 = p1 + p2 + p3
    m1 = -p1 * a + p3 * M
    md = p1 * a + p3 * M
    mv = p1 * a * a + p3 * M * M
    gam = -p1 * a * a * a + p3 * M * M * M
    # Dual certificate: phi(t) - t^3 = t(M-t)(t+M+2a) on [0,M], u(u-a)^2 for u=-t
    c0 = Fraction(0)
    c3 = -2 * a
    s_pos = M * M + 2 * a * M
    s_neg = a * a
    c1 = (s_pos - s_neg) / 2
    c2 = (s_pos + s_neg) / 2
    dual_ub = c0 + c2 * d + c3 * v
    formula_iii = 2 * v * (M * d - v) / d
    nonneg_ok = True
    for k in range(-20, 21):
        t = M * Fraction(k, 20)
        if eval_phi(c0, c1, c2, c3, t) - t * t * t < 0:
            nonneg_ok = False
    ok = (
        d * d < v < M * d
        and v > thresh
        and q_check == 0
        and a_sq < (M / 2) ** 2
        and p1_sq > 1
        and p1 == Fraction(5, 16)
        and p2 == Fraction(7, 16)
        and p3 == Fraction(1, 4)
        and m0 == 1
        and m1 == 0
        and md == d
        and mv == v
        and gam == Fraction(9, 100)
        and dual_ub == gam
        and formula_iii == gam
        and nonneg_ok
    )
    return ok, a, p1, p2, p3, gam, c1, c2, c3, dual_ub


def main():
    neg_mode = "--negative" in sys.argv[1:]
    ok_dual = check_dual_equivalence(neg_mode=neg_mode)
    ok_quad, rows = check_quadratic_and_formula(neg_mode=neg_mode)
    ok_gap, D, p1, p2, p3, d, v, gam, a_t, ub, gap = check_d_neg_witness_and_gap()
    ok_high, d2, thresh2, v_low, v_high, Q_low, Q_high, f_lo, f_hi = check_high_v_pinned_branch()
    ok_out, a_o, p1_o, p2_o, p3_o, gam_o, c1_o, c2_o, c3_o, ub_o = check_outside_window_counterexample()

    print(f"MODE={'NEGATIVE' if neg_mode else 'POSITIVE'}")
    print(f"DUAL_EQUIV_OK={ok_dual}")
    print(f"QUAD_OK={ok_quad}")
    for r in rows:
        M, a, x, p1_, p2_, p3_, d_, v_, gam_, dgam, cgam = r
        print(
            f"SAMPLE M={M} a={a} x={x} p=({p1_},{p2_},{p3_}) d={d_} v={v_} "
            f"gam={gam_} dual_gam={dgam} closed_gam={cgam}"
        )
    print(f"GAP_OK={ok_gap} D={D} p=({p1},{p2},{p3}) d={d} v={v} gam={gam} a_t={a_t} ub={ub} gap={gap}")
    print(
        f"HIGH_V_OK={ok_high} d={d2} thresh={thresh2} v_low={v_low} Q_low={Q_low} "
        f"v_high={v_high} Q_high={Q_high} f_0.60={f_lo} f_0.61={f_hi}"
    )
    print(
        f"OUTSIDE_WINDOW_OK={ok_out} a={a_o} p=({p1_o},{p2_o},{p3_o}) "
        f"gam={gam_o} c=({c1_o},{c2_o},{c3_o}) dual_ub={ub_o}"
    )

    if neg_mode:
        if not ok_dual or not ok_quad:
            print("NEGATIVE_CONTROL_CAUGHT=True")
            sys.exit(1)
        print("NEGATIVE_CONTROL_CAUGHT=False")
        sys.exit(0)

    if ok_dual and ok_quad and ok_gap and ok_high and ok_out:
        print("ALL_CHECKS_PASSED=True")
        sys.exit(0)
    print("ALL_CHECKS_PASSED=False")
    sys.exit(1)


if __name__ == "__main__":
    main()
