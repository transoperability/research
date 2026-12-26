"""Exact rational verifier for peak scaling of universal Phase-I gap shapes.

Uses only Python standard library modules (fractions.Fraction and sys),
zero floating-point arithmetic, and zero assert statements.
"""
from fractions import Fraction
import sys


def phi_m(m, x):
    """Exact Phase-I shape G_{2k}(1 - x) = x * (m - sum_{j=0}^{m-1} x^j)."""
    s = Fraction(0)
    p = Fraction(1)
    for _ in range(m):
        s += p
        p *= x
    return x * (m - s)


def dphi_m(m, x):
    """Exact derivative Phi_m'(x) = m - sum_{r=0}^{m-1} (r+1) x^r."""
    s = Fraction(0)
    p = Fraction(1)
    for r in range(m):
        s += (r + 1) * p
        p *= x
    return m - s


def f_m(m, theta):
    """Exact critical polynomial f_m(theta) = m*theta^2 + (1-theta)^m*(1+m*theta) - 1."""
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def isqrt_ceil(n):
    """Exact integer ceiling of sqrt(n) for positive integer n."""
    r = 0
    bit = 1 << ((n.bit_length() + 1) // 2)
    while bit > 0:
        cand = r + bit
        if cand * cand <= n:
            r = cand
        bit >>= 1
    return r if r * r == n else r + 1


def rat_ceil_inv_sqrt(n, den=10000):
    """Smallest rational num/den >= 1/sqrt(n), i.e., n * num^2 >= den^2."""
    # Need num^2 >= ceil(den^2 / n)
    rhs = (den * den + n - 1) // n
    num = isqrt_ceil(rhs)
    return Fraction(num, den)


def bisect_theta_bracket(m, width=Fraction(1, 10000)):
    """Exact rational bracket (a, b) with f_m(a) < 0 < f_m(b) and b - a <= width."""
    a = Fraction(1, 1000)
    b = Fraction(999, 1000)
    while b - a > width:
        mid = (a + b) / 2
        if f_m(m, mid) < 0:
            a = mid
        else:
            b = mid
    return a, b


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("UNIVERSAL_GAP_PEAK_SCALING_VERIFICATION")

    # 1. Exact algebraic identity: theta^2 * Phi_m'(1 - theta) == f_m(theta)
    sample_thetas = [Fraction(1, 10), Fraction(1, 4), Fraction(2, 5), Fraction(3, 5)]
    id_ok = 0
    for m in (3, 5, 7, 9, 11, 13):
        for th in sample_thetas:
            lhs = th * th * dphi_m(m, 1 - th)
            rhs = f_m(m, th)
            if negative and m == 3 and th == Fraction(1, 10):
                rhs = rhs + Fraction(1, 1000)
            if lhs == rhs:
                id_ok += 1
            else:
                errors += 1
    lines.append(f"IDENTITY_CHECKS={id_ok}/24")

    # 2. Finite lower-bound certification: f_m(r_m) < 0 for r_m >= 1/sqrt(m+2)
    #    covering all 18 odd integers m in {3, 5, ..., 37} (k = 2..19).
    lb_ok = 0
    for k in range(2, 20):
        m = 2 * k - 1
        r_m = rat_ceil_inv_sqrt(m + 2, 10000)
        cond_ge = (m + 2) * r_m * r_m >= 1
        cond_neg = f_m(m, r_m) < 0
        if cond_ge and cond_neg:
            lb_ok += 1
        else:
            errors += 1
    lines.append(f"FINITE_LB_M_PLUS_2_CHECKS={lb_ok}/18")

    # 2b. Finite sharpened lower-bound certification: f_m(r_m') < 0 for r_m' >= 1/sqrt(m+1)
    #     covering all 11 odd integers m in {17, 19, ..., 37} (k = 9..19).
    lb1_ok = 0
    for k in range(9, 20):
        m = 2 * k - 1
        r_m1 = rat_ceil_inv_sqrt(m + 1, 10000)
        if (m + 1) * r_m1 * r_m1 >= 1 and f_m(m, r_m1) < 0:
            lb1_ok += 1
        else:
            errors += 1
    lines.append(f"FINITE_LB_M_PLUS_1_CHECKS={lb1_ok}/11")

    # 3. Exact rational brackets (a_k, b_k) for k in {2, 3, 4, 5, 10, 15, 20}
    target_ks = (2, 3, 4, 5, 10, 15, 20)
    bracket_ok = 0
    brackets = {}
    for k in target_ks:
        m = 2 * k - 1
        a, b = bisect_theta_bracket(m, Fraction(1, 10000))
        ok = (f_m(m, a) < 0) and (f_m(m, b) > 0) and (m * b * b < 1)
        if ok:
            bracket_ok += 1
        else:
            errors += 1
        brackets[k] = (a, b)
        lines.append(f"K={k} M={m} A={a} B={b}")
    lines.append(f"BRACKET_CHECKS={bracket_ok}/{len(target_ks)}")

    # 4. Exact k=2 minimal polynomial check: f_3(theta) = theta^2 * (3*theta^2 - 8*theta + 3)
    k2_poly_ok = True
    for th in (Fraction(1, 5), Fraction(2, 5), Fraction(1, 2), Fraction(3, 4)):
        if f_m(3, th) != -th * th * (3 * th * th - 8 * th + 3):
            k2_poly_ok = False
    if k2_poly_ok:
        lines.append("K2_MINPOLY_FACTORIZATION=PASS")
    else:
        errors += 1
        lines.append("K2_MINPOLY_FACTORIZATION=FAIL")

    # 5. Exact k=5 (m=9, sqrt(m)=3) peak value sandwich: 4 < G_10(1/3) < G_10(theta_5*) < 4 + (1-a_5)^10 / a_5
    a5, b5 = brackets[5]
    g_at_inv3 = phi_m(9, Fraction(2, 3))
    g_at_a5 = phi_m(9, 1 - a5)
    g_upper_amgm = Fraction(4) + ((1 - a5) ** 10) / a5
    if g_at_inv3 > 4 and g_at_a5 > g_at_inv3 and g_at_a5 < g_upper_amgm:
        lines.append(f"K5_SANDWICH=PASS G10_INV3={g_at_inv3} G10_A5_LT_41_10={g_upper_amgm < Fraction(41, 10)}")
    else:
        errors += 1
        lines.append("K5_SANDWICH=FAIL")

    # 6. Check exact crossover k=9 (m=17): 1/sqrt(18) < theta_9^* while for k=8 (m=15): theta_8^* < 1/sqrt(16)=1/4
    f15_q = f_m(15, Fraction(1, 4))
    r17 = rat_ceil_inv_sqrt(18, 10000)
    f17_r = f_m(17, r17)
    if f15_q > 0 and (18 * r17 * r17 >= 1) and f17_r < 0:
        lines.append(f"CROSSOVER_M_PLUS_1=PASS F15_AT_1_4={f15_q} R17={r17} F17_NEG={f17_r < 0}")
    else:
        errors += 1
        lines.append("CROSSOVER_M_PLUS_1=FAIL")

    lines.append(f"TOTAL_ERRORS={errors}")
    lines.append("STATUS=PASS" if errors == 0 else "STATUS=FAIL")
    return errors, "\n".join(lines) + "\n"


def main():
    neg = "--negative" in sys.argv[1:]
    errors, out = run_verification(negative=neg)
    sys.stdout.write(out)
    sys.exit(0 if errors == 0 else 1)


if __name__ == "__main__":
    main()
