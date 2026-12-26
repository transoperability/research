"""Exact pure-Fraction verifier for global uniqueness of the dominant zero u_*
of h(z) on the entire closed unit disk |z| <= 1 via a degree-4 Rouche-Bernstein-Schur
certificate.

Imports only Python standard library modules: fractions.Fraction, math.comb, sys.
Zero floating-point operations. Zero assert statements.
"""
from fractions import Fraction
from math import comb
import sys


def h_coeff(n):
    """Exact Taylor coefficient h_n of h(z) = -(2/z)ln(1-z) - 1/(1-z) - z/(1+z)."""
    if n == 0:
        return Fraction(1)
    return Fraction(2, n + 1) - Fraction(1 - (-1) ** n)


def H_coeff(n):
    """Exact Taylor coefficient of H(z) = (1 - z^2) h(z)."""
    if n < 2:
        return h_coeff(n)
    return h_coeff(n) - h_coeff(n - 2)


def shift_scale(p, a_s, b_s):
    """Return coefficients of p(a_s * u + b_s) in ascending powers of u."""
    res = [Fraction(0)] * len(p)
    for k, ck in enumerate(p):
        term = [Fraction(1)]
        for _ in range(k):
            nt = [Fraction(0)] * (len(term) + 1)
            for i, ti in enumerate(term):
                nt[i] += ti * b_s
                nt[i + 1] += ti * a_s
            term = nt
        for i, ti in enumerate(term):
            res[i] += ck * ti
    return res


def to_bernstein(d):
    """Convert ascending monomial coefficients d_0..d_n on [0,1] to Bernstein basis."""
    n = len(d) - 1
    out = []
    for k in range(n + 1):
        s = Fraction(0)
        for j in range(k + 1):
            s += d[j] * Fraction(comb(k, j), comb(n, j))
        out.append(s)
    return out


def schur_zero_count(coeffs):
    """Count zeros strictly inside |z| < 1 for a real polynomial with nonzero deltas
    using the exact Schur transform Tf(z) = c_0 f(z) - c_d f*(z)."""
    f = list(coeffs)
    d = len(f) - 1
    if d == 0:
        return 0, []
    c0, cd = f[0], f[-1]
    delta = c0 * c0 - cd * cd
    fstar = list(reversed(f))
    tf = [c0 * f[k] - cd * fstar[k] for k in range(d)]
    sub_count, sub_deltas = schur_zero_count(tf)
    count = sub_count if delta > 0 else (d - sub_count)
    return count, [(d, delta)] + sub_deltas


def main():
    neg_mode = "--negative" in sys.argv[1:]
    errors = 0

    # 1. Exact cancellation identity for H(z) = (1 - z^2) h(z) up to n = 30
    cancel_ok = 0
    for n in range(3, 31):
        expected = Fraction(-4, n * n - 1)
        if H_coeff(n) == expected:
            cancel_ok += 1
        else:
            errors += 1
    # Check low-degree terms n = 0, 1, 2
    low_ok = (H_coeff(0) == Fraction(1)
              and H_coeff(1) == Fraction(-1)
              and H_coeff(2) == Fraction(-1, 3))
    if not low_ok:
        errors += 1
    print(f"H_LOW_TERMS={'PASS' if low_ok else 'FAIL'} H0={H_coeff(0)} H1={H_coeff(1)} H2={H_coeff(2)}")
    print(f"H_CANCEL_ID_CHECKS={cancel_ok}/28")

    # 2. Exact telescoping tail bound sum_{n=5}^{inf} 4/(n^2-1) = 9/10
    # Verify partial sum up to N=200 matches 9/10 - 2*(1/N + 1/(N+1)) exactly!
    N_check = 200
    part = sum(Fraction(4, n * n - 1) for n in range(5, N_check + 1))
    exact_tail = Fraction(9, 10)
    rem_exact = Fraction(2, N_check) + Fraction(2, N_check + 1)
    tail_ok = (part + rem_exact == exact_tail)
    if neg_mode:
        tail_ok = False
    if not tail_ok:
        errors += 1
    print(f"TELESCOPING_TAIL_IDENTITY={'PASS' if tail_ok else 'FAIL'} TAIL={exact_tail}")

    # 3. Exact degree-4 polynomial P_4(z) and modulus-squared polynomial Q(x)
    p4 = [H_coeff(n) for n in range(5)]
    c_cos = [Fraction(0)] * 5
    c_cos[0] = sum(x * x for x in p4)
    for j in range(5):
        for k in range(j + 1, 5):
            c_cos[k - j] += Fraction(2) * p4[j] * p4[k]

    T = [
        [Fraction(1)],
        [Fraction(0), Fraction(1)],
        [Fraction(-1), Fraction(0), Fraction(2)],
        [Fraction(0), Fraction(-3), Fraction(0), Fraction(4)],
        [Fraction(1), Fraction(0), Fraction(-8), Fraction(0), Fraction(8)],
    ]
    q_mod2 = [Fraction(0)] * 5
    for m in range(5):
        for deg, coef in enumerate(T[m]):
            q_mod2[deg] += c_cos[m] * coef

    q_diff = list(q_mod2)
    q_diff[0] -= exact_tail * exact_tail

    expected_q_diff = [
        Fraction(26, 45),
        Fraction(2, 3),
        Fraction(238, 45),
        Fraction(-28, 15),
        Fraction(-64, 15),
    ]
    q_ok = (q_diff == expected_q_diff)
    if not q_ok:
        errors += 1
    print(f"Q_POLY_MATCH={'PASS' if q_ok else 'FAIL'}")

    # 4. Exact Bernstein positivity on [-1, 0] and [0, 1]
    b_left = to_bernstein(shift_scale(q_diff, Fraction(1), Fraction(-1)))
    b_right = to_bernstein(shift_scale(q_diff, Fraction(1), Fraction(0)))
    left_ok = all(x > 0 for x in b_left)
    right_ok = all(x > 0 for x in b_right)
    if not (left_ok and right_ok):
        errors += 1
    print(f"BERNSTEIN_LEFT_MIN={min(b_left)} POS={left_ok}")
    print(f"BERNSTEIN_RIGHT_MIN={min(b_right)} POS={right_ok}")

    # 5. Exact Schur-Cohn zero count of P_4(z) inside |z| < 1
    zcount, deltas = schur_zero_count(p4)
    schur_ok = (zcount == 1 and all(d != 0 for _, d in deltas))
    if not schur_ok:
        errors += 1
    print(f"SCHUR_COHN_ZEROS={zcount} OK={schur_ok}")
    for deg, dval in deltas:
        sgn = "POS" if dval > 0 else "NEG"
        print(f"SCHUR_DELTA d={deg} sign={sgn}")

    # 6. Sanity check of H(u) sign at u = 6455/10000 and u = 6456/10000 (series truncation)
    def H_bracket(u, K=40):
        s = Fraction(1) - u - Fraction(1, 3) * u * u
        uk = u * u * u
        for n in range(3, K + 1):
            s -= Fraction(4, n * n - 1) * uk
            uk *= u
        # Remainder on 0 < u < 1 is strictly between 0 and uk * 2*(1/K + 1/(K+1))
        rem = uk * (Fraction(2, K) + Fraction(2, K + 1))
        return s - rem, s

    lo_val = H_bracket(Fraction(6455, 10000))[0]
    hi_val = H_bracket(Fraction(6456, 10000))[1]
    u_ok = (lo_val > 0 and hi_val < 0)
    if not u_ok:
        errors += 1
    print(f"REAL_ZERO_BRACKET_6455_6456={'PASS' if u_ok else 'FAIL'}")

    status = "PASS" if errors == 0 else "FAIL"
    print(f"TOTAL_ERRORS={errors}")
    print(f"STATUS={status}")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
