#!/usr/bin/env python3
"""
Exact rational and modular verifier for:
  "Exact Mod-81 Closed Form, Refutation of the Empirical Kummer-Type
   Valuation Law, and Breaking of Block Constancy in the Odd-Cycle
   Luce-Mixture Laurent Tower"

Certifies (assuming the Hensel factorization identity (2) and
y == gamma (mod 27) from prior notes) to order N = 1000 (0 <= k <= 999):
  (1) Exact Hensel recursion coefficients S_2 = -9/2, S_3 = 69/4, S_4 = -683/8
      from Q(X,t) = X^4 + (4t-20)X^3 + (2t^2+16t+4)X^2 - 4t^2(t+1)X + t^4
      (P(0)=20, R(0)=4, HenselHalf doi:10.5281/zenodo.25404958)
      in Z[1/2], proving the all-order mod-81 identity
        y(s)^2 == 1 + s/2 - 27*s^2 + 27*s^3 + 27*s^4 (mod 81);
  (2) Exact Frobenius closed form for delta(s) mod 3:
        delta(s) == (s^2 - s^3 - s^4)*(1 + s/2)^(-1/2)
                 == (s^2 + s^3 + s^5) * sum_m C(2m,m) * s^(3m) (mod 3),
      verified identically against direct mod-81 square-root extraction for
      all 0 <= k < 400;
  (3) Independent high-precision mod-3^10 Hensel recursion check for
      0 <= k < 200 confirming:
        - Exact Kummer valuation law holds for ALL 0 <= k <= 122 (123/123);
        - First counterexamples occur at k = 123 and k = 125 (m = 41),
          where v_3(3^k * r_k^(b)) = 3 < 4 = v_3(C(82, 41)), while k = 124
          has v_3(3^124 * r_124^(b)) >= 4 (breaking length-3 block constancy);
  (4) Exact mod-81 check of the infinite family m = 81*q' + 41 (q' in {0,1}_3^*)
      for m = 41, 122, 284 (k in {123,125, 366,368, 852,854}), and exact
      mod-81 scan of 0 <= k < 1000 confirming 0 exc=3 cancellations and 6 drops
      from exc >= 4 to 3;
  (5) Full mod-3^14 Hensel recursion across 0 <= k < 1000 certifying all
      18 mismatches between v_3(y_k) and v_3(C(2*floor(k/3), floor(k/3))):
        - 6 drops from exc >= 4 to 3 predicted by Theorem 2 (q' = 0, 1, 3);
        - 2 drops from exc = 5 to 4 at m = 203 (k = 609, 611);
        - 10 rises above the Kummer excess (first at m = 68, k = 204, 206);
        - 0 excess-3 cancellations across 0 <= k < 1000.

Zero floating-point operations, zero assertions, zero filesystem writes.
Standard library only: fractions, sys. Python 3.9+.
"""

from fractions import Fraction
import sys


def v3_int(x, cap):
    if x == 0:
        return cap
    v = 0
    while x % 3 == 0:
        x //= 3
        v += 1
    return v


def v3_fact(n):
    s = 0
    while n > 0:
        n //= 3
        s += n
    return s


def kummer_exc(k):
    m = k // 3
    return v3_fact(2 * m) - 2 * v3_fact(m)


def binom_2m_m_mod3(m):
    if m < 0:
        return 0
    ones = 0
    while m > 0:
        r = m % 3
        if r == 2:
            return 0
        if r == 1:
            ones += 1
        m //= 3
    return pow(2, ones, 3)


def gamma_mod81(k):
    num = 1
    for j in range(k):
        num *= 1 - 2 * j
    den = 1
    for j in range(1, k + 1):
        den *= j
    den *= 4 ** k
    v3n = 0
    t = abs(num)
    while t > 0 and t % 3 == 0:
        t //= 3
        v3n += 1
    v3d = 0
    t = den
    while t > 0 and t % 3 == 0:
        t //= 3
        v3d += 1
    exc = v3n - v3d
    if exc >= 4:
        return 0
    num //= 3 ** v3n
    den //= 3 ** v3d
    return ((3 ** exc) * num * pow(den, -1, 81)) % 81


def delta_mod3(k, shift5=5):
    res = 0
    if k >= 2 and (k - 2) % 3 == 0:
        res += binom_2m_m_mod3((k - 2) // 3)
    if k >= 3 and (k - 3) % 3 == 0:
        res += binom_2m_m_mod3((k - 3) // 3)
    if k >= shift5 and (k - shift5) % 3 == 0:
        res += binom_2m_m_mod3((k - shift5) // 3)
    return res % 3


def compute_exact_S0_to_4():
    N = 5
    p0 = [Fraction(0)] * N
    r0 = [Fraction(0)] * N
    P = [Fraction(20)] + [Fraction(0)] * (N - 1)
    R = [Fraction(4)] + [Fraction(0)] * (N - 1)
    c3 = {1: Fraction(4)}
    c2 = {1: Fraction(16), 2: Fraction(2)}
    c1 = {2: Fraction(-4), 3: Fraction(-4)}
    c0 = {4: Fraction(1)}
    for k in range(1, N):
        rhs0 = c0.get(k, Fraction(0)) - sum(r0[i] * R[k - i] for i in range(1, k))
        r0[k] = rhs0 / 4
        rhs1 = c1.get(k, Fraction(0)) - sum(
            p0[i] * R[k - i] - r0[i] * P[k - i] for i in range(1, k)
        )
        p0[k] = (rhs1 + 20 * r0[k]) / 4
        P[k] = p0[k] - c3.get(k, Fraction(0))
        rhs2 = c2.get(k, Fraction(0)) + sum(p0[i] * P[k - i] for i in range(1, k))
        R[k] = rhs2 - r0[k] + 20 * p0[k]
    rho = [Fraction(2)] + [Fraction(0)] * (N - 1)
    for k in range(1, N):
        s = sum(rho[i] * rho[k - i] for i in range(1, k))
        rho[k] = (R[k] - s) / 4
    S = [(P[k] + 2 * rho[k]) / 4 for k in range(N)]
    return S


def compute_hensel_y_mod3(N, D):
    M = 3 ** (D + 2)
    inv2 = pow(2, -1, M)
    inv4 = pow(4, -1, M)
    p0 = [0] * N
    r0 = [0] * N
    P = [20 % M] + [0] * (N - 1)
    R = [4 % M] + [0] * (N - 1)
    c3 = {1: 4}
    c2 = {1: 16, 2: 2}
    c1 = {2: -4, 3: -4}
    c0 = {4: 1}
    for k in range(1, N):
        rhs0 = (c0.get(k, 0) - sum(r0[i] * R[k - i] for i in range(1, k))) % M
        r0[k] = (rhs0 * inv4) % M
        rhs1 = (
            c1.get(k, 0)
            - sum(p0[i] * R[k - i] - r0[i] * P[k - i] for i in range(1, k))
        ) % M
        p0[k] = ((rhs1 + 20 * r0[k]) * inv4) % M
        P[k] = (p0[k] - c3.get(k, 0)) % M
        rhs2 = (c2.get(k, 0) + sum(p0[i] * P[k - i] for i in range(1, k))) % M
        R[k] = (rhs2 - r0[k] + 20 * p0[k]) % M
    rho = [2 % M] + [0] * (N - 1)
    for k in range(1, N):
        s = sum(rho[i] * rho[k - i] for i in range(1, k)) % M
        rho[k] = ((R[k] - s) * inv4) % M
    S = [((P[k] + 2 * rho[k]) * inv4) % M for k in range(N)]
    y2 = [1] + [((S[k] * pow(3, k - 1, M) * inv2) % M) for k in range(1, N)]
    y = [1] + [0] * (N - 1)
    for k in range(1, N):
        s = sum(y[i] * y[k - i] for i in range(1, k)) % M
        y[k] = ((y2[k] - s) * inv2) % M
    MD = 3 ** D
    return [x % MD for x in y], [x % MD for x in y2]


def run_suite(mutate=0, quiet=False):
    # mutate=0: normal exact verification
    # mutate=1: perturb -27*sigma^2 coefficient to -54
    # mutate=2: perturb sigma^5 shift (k-5 -> k-6) in delta_mod3
    # mutate=3: perturb expected (609, 4, 5) to (609, 6, 5)
    passed = 0
    total = 0

    def check(label, cond):
        nonlocal passed, total
        total += 1
        if cond:
            passed += 1
        elif not quiet:
            print("FAIL:", label)

    # -----------------------------------------------------------------------
    # 1. Exact S_0..4 -> all-order mod-81 polynomial identity
    # -----------------------------------------------------------------------
    S = compute_exact_S0_to_4()
    check("S_0_eq_6", S[0] == Fraction(6))
    check("S_1_eq_1", S[1] == Fraction(1))
    check("S_2_eq_neg9_2", S[2] == Fraction(-9, 2))
    check("S_3_eq_69_4", S[3] == Fraction(69, 4))
    check("S_4_eq_neg683_8", S[4] == Fraction(-683, 8))

    def frac_mod81(q):
        return (q.numerator * pow(q.denominator, -1, 81)) % 81

    check("y2_coeff_2_mod81", frac_mod81(3 * S[2] / 2) == (-27) % 81)
    check("y2_coeff_3_mod81", frac_mod81(9 * S[3] / 2) == 27)
    check("y2_coeff_4_mod81", frac_mod81(27 * S[4] / 2) == 27)

    # -----------------------------------------------------------------------
    # 2. Exact Frobenius closed form mod 81 for all 0 <= k < 400
    # -----------------------------------------------------------------------
    N400 = 400
    inv2_81 = pow(2, -1, 81)
    c2_81 = (-54) % 81 if mutate == 1 else (-27) % 81
    y2_81 = [1, inv2_81, c2_81, 27, 27] + [0] * (N400 - 5)
    y_sqrt81 = [1] + [0] * (N400 - 1)
    for k in range(1, N400):
        s = sum(y_sqrt81[i] * y_sqrt81[k - i] for i in range(1, k)) % 81
        y_sqrt81[k] = ((y2_81[k] - s) * inv2_81) % 81

    for k in range(N400):
        gk = gamma_mod81(k)
        dk = delta_mod3(k, shift5=6 if mutate == 2 else 5)
        check(f"closed_form_mod81_{k}", y_sqrt81[k] == (gk + 27 * dk) % 81)

    # -----------------------------------------------------------------------
    # 3. Independent full Hensel recursion mod 3^10 for 0 <= k < 200
    # -----------------------------------------------------------------------
    N200 = 200
    D = 10
    y_full, y2_full = compute_hensel_y_mod3(N200, D)

    check("y2_full_matches_poly_mod81", all((y2_full[k] - y2_81[k]) % 81 == 0 for k in range(N200)))
    check("y_full_matches_sqrt_mod81", all((y_full[k] - y_sqrt81[k]) % 81 == 0 for k in range(N200)))

    kummer_ok_122 = all(v3_int(y_full[k], D) == kummer_exc(k) for k in range(123))
    check("kummer_holds_0_to_122", kummer_ok_122)

    check("exc_123_is_4", kummer_exc(123) == 4)
    check("exc_124_is_4", kummer_exc(124) == 4)
    check("exc_125_is_4", kummer_exc(125) == 4)
    check("v3_y_123_is_3", v3_int(y_full[123], D) == 3)
    check("v3_y_124_ge_4", v3_int(y_full[124], D) >= 4)
    check("v3_y_125_is_3", v3_int(y_full[125], D) == 3)
    check("y_123_mod81_eq_27", y_full[123] % 81 == 27)
    check("y_124_mod81_eq_0", y_full[124] % 81 == 0)
    check("y_125_mod81_eq_27", y_full[125] % 81 == 27)

    mismatches_200 = [
        (k, v3_int(y_full[k], D), kummer_exc(k))
        for k in range(N200)
        if v3_int(y_full[k], D) != kummer_exc(k)
    ]
    check("mismatches_200_exact", mismatches_200 == [(123, 3, 4), (125, 3, 4)])

    # -----------------------------------------------------------------------
    # 4. Scan 0 <= k < 1000 via exact mod-81 closed form (drops to 3 only)
    # -----------------------------------------------------------------------
    N1000 = 1000
    exc3_cancels = []
    exc4_drops = []
    for k in range(N1000):
        ex = kummer_exc(k)
        gk = gamma_mod81(k)
        dk = delta_mod3(k)
        yk = (gk + 27 * dk) % 81
        if ex == 3 and yk == 0:
            exc3_cancels.append(k)
        elif ex >= 4 and dk != 0:
            exc4_drops.append((k, k // 3, ex, dk))

    check("exc3_cancels_0_to_999_empty", exc3_cancels == [])
    check(
        "exc4_drops_0_to_999_exact",
        exc4_drops == [
            (123, 41, 4, 1),
            (125, 41, 4, 1),
            (366, 122, 5, 2),
            (368, 122, 5, 2),
            (852, 284, 4, 2),
            (854, 284, 4, 2),
        ],
    )

    # -----------------------------------------------------------------------
    # 5. Full mod-3^14 Hensel recursion across 0 <= k < 1000 (all 18 mismatches)
    # -----------------------------------------------------------------------
    D14 = 14
    y_1000, _ = compute_hensel_y_mod3(N1000, D14)
    mismatches_1000 = []
    drops_to_3 = []
    drops_above_3 = []
    rises_1000 = []
    exc3_cancels_full = []
    for k in range(N1000):
        vk = v3_int(y_1000[k], D14)
        ex = kummer_exc(k)
        if ex == 3 and vk > 3:
            exc3_cancels_full.append((k, vk, ex))
        if vk != ex:
            mismatches_1000.append((k, vk, ex))
            if vk < ex:
                if vk == 3:
                    drops_to_3.append((k, vk, ex))
                else:
                    drops_above_3.append((k, vk, ex))
            else:
                rises_1000.append((k, vk, ex))

    expected_mismatches = [
        (123, 3, 4), (125, 3, 4), (204, 5, 4), (206, 5, 4),
        (366, 3, 5), (367, 6, 5), (368, 3, 5), (369, 5, 4),
        (447, 7, 5), (449, 6, 5), (609, 6 if mutate == 3 else 4, 5), (611, 4, 5),
        (690, 6, 5), (692, 9, 5), (852, 3, 4), (854, 3, 4),
        (933, 5, 4), (935, 5, 4),
    ]
    check("mismatches_1000_exact", mismatches_1000 == expected_mismatches)
    check("drops_to_3_count_6", len(drops_to_3) == 6)
    check("drops_above_3_exact", drops_above_3 == [(609, 4, 5), (611, 4, 5)])
    check("rises_1000_count_10", len(rises_1000) == 10)
    check("exc3_cancels_full_empty", exc3_cancels_full == [])
    check(
        "m68_block_204_206_v3",
        [v3_int(y_1000[k], D14) for k in (204, 205, 206)] == [5, 4, 5],
    )
    check(
        "m68_block_204_206_mod81",
        [y_1000[k] % 81 for k in (204, 205, 206)] == [0, 0, 0],
    )

    if not quiet:
        print(f"CHECKS_PASSED: {passed}/{total}")
        print(f"MISMATCHES_0_199: {mismatches_200}")
        print(f"EXC3_CANCELS_0_999: {len(exc3_cancels)}")
        print(f"EXC4_DROPS_TO_3_MOD81_0_999: {exc4_drops}")
        print(f"FULL_MISMATCHES_0_999_COUNT: {len(mismatches_1000)}")
        print(f"FULL_DROPS_TO_3_0_999: {drops_to_3}")
        print(f"FULL_DROPS_ABOVE_3_0_999: {drops_above_3}")
        print(f"FULL_RISES_0_999: {rises_1000}")
        print(f"M41_BLOCK_123_125_V3: {[v3_int(y_full[k], D) for k in (123, 124, 125)]}")
        print(f"M41_BLOCK_123_125_MOD81: {[y_full[k] % 81 for k in (123, 124, 125)]}")
        print(f"M41_BLOCK_123_125_MOD729: {[y_full[k] % 729 for k in (123, 124, 125)]}")
        print(f"M68_BLOCK_204_206_V3: {[v3_int(y_1000[k], D14) for k in (204, 205, 206)]}")
    return passed, total


def main(negative=False):
    if not negative:
        passed, total = run_suite(mutate=0)
        sys.exit(0 if passed == total else 1)
    all_caught = True
    for m_id, desc in [
        (1, "coeff_-27_to_-54"),
        (2, "shift_k-5_to_k-6"),
        (3, "expect_609_4_5_to_609_6_5"),
    ]:
        p, t = run_suite(mutate=m_id, quiet=True)
        caught = (p < t)
        print(f"NEGCTRL_{m_id} ({desc}): {p}/{t} CAUGHT={caught}")
        if not caught:
            all_caught = False
    print(f"NEGATIVE_CONTROLS_CAUGHT: {3 if all_caught else 0}/3")
    sys.exit(1 if all_caught else 0)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--negative"]):
        print("usage: verify_mod81_refute.py [--negative]", file=sys.stderr)
        sys.exit(2)
    main(negative=(sys.argv[1:] == ["--negative"]))
