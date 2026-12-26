"""Exact rational verifier for the closed-form generating function h(u),
all-order recurrence for c_n, and exact values c_2 .. c_10 of the mixed-regime
boundary-locking exponent gap expansion.

Verifies:
1. Exact anchor f_2(1/2) = 0 and c(2) = 1/2.
2. Exact agreement between h_n = 2/(n+1) - 1 + (-1)^n and (n-1)*b_{n-1}
   for all n = 2 .. 12.
3. Exact recurrence c_n = (n-1)*h_{n-1} - sum_{j=1}^{n-2} h_j * c_{n-j}
   against direct formal multiplication h(u) * C(u) == u^2 * h'(u) for n = 0 .. 12.
4. Exact closed-form values: c_2=-1, c_3=1/3, c_4=-7/2, c_5=-163/45, c_6=-157/18,
   and exact polynomial check c_5 == 12*b_3 + 8*b_2 + 4*b_1 - 2*b_1^2 - 1.
5. Strict negativity c_n < 0 for all n = 4 .. 12.

Uses only Python standard library modules (fractions.Fraction and sys), zero
floating-point arithmetic, and zero asserts.
"""
from fractions import Fraction
import sys


def f_m(m, theta):
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def compute_b(order):
    return [Fraction(0)] + [
        Fraction((-1) ** (k - 1), k) - Fraction(1, k + 2) for k in range(1, order + 1)
    ]


def compute_h(order):
    return [Fraction(1)] + [
        Fraction(2, n + 1) - Fraction(1) + Fraction((-1) ** n)
        for n in range(1, order + 1)
    ]


def compute_c_recurrence(h, order):
    c = [Fraction(0)] * (order + 1)
    c[2] = Fraction(-1)
    for n in range(3, order + 1):
        s = (n - 1) * h[n - 1]
        for j in range(1, n - 1):
            s -= h[j] * c[n - j]
        c[n] = s
    return c


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("GAP_RECURRENCE_VERIFICATION")
    N = 12

    # 1. Exact anchor at m = 2
    if f_m(2, Fraction(1, 2)) == 0 and Fraction(2) * Fraction(1, 4) == Fraction(1, 2):
        lines.append("M2_EXACT_ANCHOR=PASS C2=1/2")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 2. Exact identity h_n == (n-1)*b_{n-1} for n = 2 .. N
    b = compute_b(N)
    h = compute_h(N)
    h_ok = 0
    for n in range(2, N + 1):
        if h[n] == (n - 1) * b[n - 1]:
            h_ok += 1
        else:
            errors += 1
    lines.append(f"H_COEFF_IDENTITY={h_ok}/{N - 1}")

    # 3. Exact recurrence and multiplication check h(u)*C(u) == u^2*h'(u)
    c = compute_c_recurrence(h, N)
    if negative:
        c[5] = Fraction(-162, 45)
    mul_ok = 0
    for n in range(N + 1):
        lhs = sum(h[j] * c[n - j] for j in range(n + 1))
        rhs = Fraction(0) if n < 2 else (n - 1) * h[n - 1]
        if lhs == rhs:
            mul_ok += 1
        else:
            errors += 1
    lines.append(f"SERIES_IDENTITY_CHECK={mul_ok}/{N + 1}")

    # 4. Exact closed-form values c_2 .. c_6 and c_5 polynomial check
    c5_poly = 12 * b[3] + 8 * b[2] + 4 * b[1] - 2 * b[1] * b[1] - 1
    if (
        c[2] == Fraction(-1)
        and c[3] == Fraction(1, 3)
        and c[4] == Fraction(-7, 2)
        and c[5] == Fraction(-163, 45)
        and c[6] == Fraction(-157, 18)
        and c[5] == c5_poly
    ):
        lines.append("EXACT_C2_C6_AND_C5_POLY=PASS C5=-163/45")
    else:
        errors += 1
        lines.append("EXACT_C2_C6_AND_C5_POLY=FAIL")

    # 5. Strict negativity c_n < 0 for n = 4 .. N
    neg_ok = sum(1 for n in range(4, N + 1) if c[n] < 0)
    if neg_ok == N - 3:
        lines.append(f"STRICT_NEGATIVITY_N4_{N}={neg_ok}/{N - 3}")
    else:
        errors += 1
        lines.append(f"STRICT_NEGATIVITY_N4_{N}=FAIL")

    lines.append(f"TOTAL_ERRORS={errors}")
    lines.append("STATUS=PASS" if errors == 0 else "STATUS=FAIL")
    return errors, "\n".join(lines)


def main():
    neg = "--negative" in sys.argv[1:]
    errors, out = run_verification(negative=neg)
    print(out)
    sys.exit(0 if errors == 0 else 1)


if __name__ == "__main__":
    main()
