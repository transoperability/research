"""Exact pure-integer/rational verifier for the total positivity and budget-monotonicity
theorems for the normalized defect function g_a(d) = W(d, a) / (d - 1), including the
Cauchy-Binet STP2 expansion, the binomial-determinant STP_infinity upgrade (orders 3 and 4
spot checks), non-symmetry counterexamples, and the two-sided decay of the star blow-up
defect ratio D_twin / D_block in both k and a_hat.

Zero floating-point arithmetic: uses only exact integers and fractions.Fraction.
Optimized-mode safe: uses check() helper throughout (no assert statements).
Dual-mode deterministic: byte-identical under `-I -S -B` and `-I -B -O`.
CLI modes:
  (no args)   run all exact checks and exit 0 with STATUS=PASS_ALL
  --negative  mutate one expected value and verify the check rejects it (exit 1)
  <other>     reject unknown argument (exit 2)
"""
import sys
from fractions import Fraction
from itertools import combinations
from math import comb, factorial


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def W(d, a_hat):
    return comb(a_hat + d - 1, d - 1) - d


def g(d, a_hat):
    check(d >= 2 and a_hat >= 2, "Invalid arguments to g")
    return Fraction(W(d, a_hat), d - 1)


def c_coeff(d, r):
    if r < 2 or r > d:
        return Fraction(0)
    return Fraction(d * comb(d - 2, r - 2), r * (r - 1))


def b_basis(a_hat, r):
    if r < 2 or r > a_hat:
        return 0
    return comb(a_hat - 1, r - 1)


def det_exact(mat):
    """Exact determinant via Bareiss-free recursive expansion for small n (n <= 4)."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    total = Fraction(0)
    for j in range(n):
        minor = [[mat[i][c] for c in range(n) if c != j] for i in range(1, n)]
        sign = 1 if j % 2 == 0 else -1
        total += sign * mat[0][j] * det_exact(minor)
    return total


def cauchy_binet_det(k, s, a2, a1):
    """Theorem 1: exact 2x2 Cauchy-Binet expansion of g_{a2}(k)g_{a1}(s) - g_{a1}(k)g_{a2}(s)."""
    rmax = min(k, a2)
    total = Fraction(0)
    pos_count = 0
    for r1 in range(2, rmax + 1):
        for r2 in range(r1 + 1, rmax + 1):
            dc = c_coeff(k, r1) * c_coeff(s, r2) - c_coeff(k, r2) * c_coeff(s, r1)
            db = b_basis(a2, r1) * b_basis(a1, r2) - b_basis(a2, r2) * b_basis(a1, r1)
            term = dc * db
            check(dc <= 0, f"dc > 0 for k={k} s={s} r1={r1} r2={r2}")
            check(db <= 0, f"db > 0 for a2={a2} a1={a1} r1={r1} r2={r2}")
            check(term >= 0, f"term < 0 for k={k} s={s} a2={a2} a1={a1} r1={r1} r2={r2}")
            if term > 0:
                pos_count += 1
            total += term
    check(pos_count >= 1, f"Expected at least one strictly positive term for k={k} s={s} a2={a2} a1={a1}")
    return total


def run_all(mutate_expected=False):
    checks = 0

    # Verify basis representation and identity c_r(d) = C(d, r) / (d - 1)
    for d in range(2, 10):
        for r in range(2, d + 1):
            check(c_coeff(d, r) == Fraction(comb(d, r), d - 1), f"c_coeff identity fail d={d} r={r}")
            checks += 1
        for a_hat in range(2, 10):
            s_val = sum((c_coeff(d, r) * b_basis(a_hat, r) for r in range(2, min(d, a_hat) + 1)), Fraction(0))
            check(s_val == g(d, a_hat), f"Basis mismatch d={d} a={a_hat}")
            checks += 1

    # Theorem 1 & Corollary 2: STP2 determinant identity and strict budget monotonicity
    # Consecutive budgets a2 = a1 + 1, 2 <= a1 <= 6, 2 <= s < k <= 7
    for s in range(2, 6):
        for k in range(s + 1, 8):
            for a1 in range(2, 7):
                a2 = a1 + 1
                lhs = g(k, a2) * g(s, a1) - g(k, a1) * g(s, a2)
                rhs = cauchy_binet_det(k, s, a2, a1)
                check(lhs == rhs and lhs > 0, f"STP2 fail k={k} s={s} a1={a1} a2={a2}")
                check(g(s, a2) / g(k, a2) < g(s, a1) / g(k, a1), "Ratio not strictly decreasing")
                checks += 2

    # Check exact (r1, r2) = (2, 3) leading term for k=3, s=2, a1=2, a2=3
    det_32_32 = cauchy_binet_det(3, 2, 3, 2)
    expected_32_32 = Fraction(1, 3) if mutate_expected else Fraction(1, 2)
    check(det_32_32 == expected_32_32, f"Expected {expected_32_32}, got {det_32_32}")
    checks += 1

    # Non-symmetry counterexamples
    check(g(2, 3) == Fraction(2) and g(3, 2) == Fraction(3, 2) and g(2, 3) != g(3, 2), "g symmetry check fail")
    d_32_43 = cauchy_binet_det(3, 2, 4, 3)
    d_43_32 = cauchy_binet_det(4, 3, 3, 2)
    check(d_32_43 == Fraction(3, 2) and d_43_32 == Fraction(1), "Delta(3,2;4,3) counterexample fail")
    d_42_32 = cauchy_binet_det(4, 2, 3, 2)
    d_32_42 = cauchy_binet_det(3, 2, 4, 2)
    check(d_42_32 == Fraction(4, 3) and d_32_42 == Fraction(3, 2), f"Delta(4,2;3,2)={d_42_32}, Delta(3,2;4,2)={d_32_42}")
    checks += 3

    # Ratio sequence for K_{1,2}(3,1,1): g_a(2)/g_a(3) = 4 / (a+4)
    for a_hat in range(2, 12):
        check(g(2, a_hat) / g(3, a_hat) == Fraction(4, a_hat + 4), f"K1,2(3,1,1) closed form fail at a={a_hat}")
        checks += 1

    # Asymptotic leading constant for s=2, k=4: ((k-1)*(k-1)! / ((s-1)*(s-1)!)) * a^(s-k) = 18 * a^(-2)
    c_24 = Fraction((4 - 1) * factorial(3), (2 - 1) * factorial(1))
    check(c_24 == Fraction(18), f"Expected c_24=18, got {c_24}")
    r_50 = (g(2, 50) / g(4, 50)) * (50 ** 2)
    r_100 = (g(2, 100) / g(4, 100)) * (100 ** 2)
    check(r_50 < r_100 < c_24, f"Asymptotic approach fail: {r_50}, {r_100}")
    checks += 2

    # Theorem 3 (STP_infinity): verify all order-3 minors on 2 <= d, a_hat <= 8 are strictly positive
    min_n3 = None
    n3_count = 0
    for ds in combinations(range(2, 9), 3):
        for as_ in combinations(range(2, 9), 3):
            mat = [[g(d, a) for a in as_] for d in ds]
            val = det_exact(mat)
            check(val > 0, f"Order-3 minor <= 0 for ds={ds}, as={as_}: {val}")
            if min_n3 is None or val < min_n3:
                min_n3 = val
            n3_count += 1
    check(min_n3 == Fraction(1, 6), f"Expected min_n3=1/6, got {min_n3}")
    checks += 1

    # Order-4 minimum minor spot check on (2,3,4,5) x (2,3,4,5)
    mat4 = [[g(d, a) for a in (2, 3, 4, 5)] for d in (2, 3, 4, 5)]
    det4_min = det_exact(mat4)
    check(det4_min == Fraction(1, 24), f"Expected det4_min=1/24, got {det4_min}")
    checks += 1

    print(f"DET_32_32={det_32_32}")
    print(f"SYM_G23={g(2, 3)} SYM_G32={g(3, 2)}")
    print(f"SYM_D32_43={d_32_43} SYM_D43_32={d_43_32}")
    print(f"SYM_D42_32={d_42_32} SYM_D32_42={d_32_42}")
    print(f"RATIO_23_A2={g(2, 2) / g(3, 2)}")
    print(f"RATIO_23_A5={g(2, 5) / g(3, 5)}")
    print(f"RATIO_23_A10={g(2, 10) / g(3, 10)}")
    print(f"ASYMP_C24={c_24}")
    print(f"SCALED_24_A50={r_50}")
    print(f"STP3_MINORS={n3_count} STP3_MIN={min_n3}")
    print(f"STP4_BASE_DET={det4_min}")
    print(f"STP2_CHECKS={checks}")
    print("STATUS=PASS_ALL")


def main():
    args = sys.argv[1:]
    if not args:
        run_all(mutate_expected=False)
        return 0
    if args == ["--negative"]:
        try:
            run_all(mutate_expected=True)
        except AssertionError as exc:
            print(f"NEGATIVE_CHECK_MUTATION_CAUGHT=1 ({exc})")
            return 1
        print("NEGATIVE_CHECK_MUTATION_CAUGHT=0")
        return 0
    print(f"UNKNOWN_ARG={args}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
