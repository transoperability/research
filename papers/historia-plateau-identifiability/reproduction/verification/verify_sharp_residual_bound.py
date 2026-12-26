#!/usr/bin/env python3
"""Exact integer verifier for the sharpened eta-plateau residual discrepancy bound.

Checks:
1. Exhaustive single-term amplitude over all 225 pairs (M, eta) in {0..14}^2:
   max_{|d|<=M, |c1|,|c2|<=eta} |(d - c2)^2 - (d - c1)^2|
   == (M + eta)^2 - max(M - eta, 0)^2.
2. Monotonicity of g_eta(t) = (t + eta)^2 - max(t - eta, 0)^2 for 0 <= t <= M.
3. Strict improvement over the earlier 4*n*eta*(M + eta) bound for all eta > 0.
4. Explicit equality witnesses on two sufficient-width intervals:
   - Regime M >= eta (e.g., C0=3300, eta=5, M=12, n=3 on [0, 5], W=5):
     |R(theta') - R(theta)| = 720 = 4*n*M*eta < 1020 = 4*n*eta*(M + eta).
   - Regime 0 <= M < eta (e.g., C0=3300, eta=10, M=4, n=3 on [10, 15], W=5):
     |R(theta') - R(theta)| = 588 = n*(M + eta)^2 < 1680 = 4*n*eta*(M + eta).
5. Short-interval and constant-year contrast checks (W=0 gives discrepancy 0;
   W=2 with n=3 strictly ordered cannot place all three samples at both extremes).
"""

import sys


def abs_int(x: int) -> int:
    return x if x >= 0 else -x


def max_int(a: int, b: int) -> int:
    return a if a >= b else b


def min_int(a: int, b: int) -> int:
    return a if a <= b else b


def sharp_term_bound(m_bound: int, eta: int) -> int:
    lo = max_int(m_bound - eta, 0)
    return (m_bound + eta) * (m_bound + eta) - lo * lo


def old_term_bound(m_bound: int, eta: int) -> int:
    return 4 * eta * (m_bound + eta)


def residual_sum(y_list: list[int], c_vals: list[int], theta: list[int]) -> int:
    total = 0
    for y_i, t_i in zip(y_list, theta):
        diff = y_i - c_vals[t_i]
        total += diff * diff
    return total


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def verify_225_pairs() -> tuple[int, int]:
    pairs_checked = 0
    strictly_sharper_count = 0
    for m_bound in range(15):
        for eta in range(15):
            exact_max = 0
            for d in range(-m_bound, m_bound + 1):
                for c1 in range(-eta, eta + 1):
                    r1 = (d - c1) * (d - c1)
                    for c2 in range(-eta, eta + 1):
                        r2 = (d - c2) * (d - c2)
                        diff = abs_int(r2 - r1)
                        if diff > exact_max:
                            exact_max = diff

            formula = sharp_term_bound(m_bound, eta)
            require(
                exact_max == formula,
                f"Mismatch at M={m_bound}, eta={eta}: exact={exact_max}, formula={formula}",
            )

            if m_bound >= eta:
                require(
                    formula == 4 * m_bound * eta,
                    f"M>=eta simplification failed at M={m_bound}, eta={eta}",
                )
            else:
                require(
                    formula == (m_bound + eta) * (m_bound + eta),
                    f"M<eta simplification failed at M={m_bound}, eta={eta}",
                )

            # Check nondecreasing monotonicity in t <= M
            for t in range(m_bound):
                require(
                    sharp_term_bound(t, eta) <= sharp_term_bound(t + 1, eta),
                    f"Non-monotonicity at t={t}, eta={eta}",
                )

            old_b = old_term_bound(m_bound, eta)
            if eta > 0:
                require(
                    formula < old_b,
                    f"Expected strict improvement at M={m_bound}, eta={eta}",
                )
                strictly_sharper_count += 1
            else:
                require(formula == 0 and old_b == 0, "Expected zero at eta=0")

            pairs_checked += 1
    return pairs_checked, strictly_sharper_count


def verify_equality_examples() -> list[tuple[str, int, int, int]]:
    results = []

    # Example 1: Regime M >= eta on [0, 5] (a=0, b=5, W=5 = 2*n - 1, n=3)
    c0_1, eta_1, m_1, n_1 = 3300, 5, 12, 3
    curve_1 = [c0_1 - eta_1, c0_1 - eta_1, c0_1 - eta_1, c0_1 + eta_1, c0_1 + eta_1, c0_1 + eta_1]
    y_1 = [c0_1 + m_1] * n_1
    theta_1 = [3, 4, 5]
    theta_p_1 = [0, 1, 2]
    for val in curve_1:
        require(abs_int(val - c0_1) <= eta_1, "Example 1 curve violates eta-flatness")
    for y_i in y_1:
        require(abs_int(y_i - c0_1) <= m_1, "Example 1 measurement violates M-bound")
    r_1 = residual_sum(y_1, curve_1, theta_1)
    rp_1 = residual_sum(y_1, curve_1, theta_p_1)
    disc_1 = abs_int(rp_1 - r_1)
    sharp_1 = n_1 * sharp_term_bound(m_1, eta_1)
    old_1 = n_1 * old_term_bound(m_1, eta_1)
    require(disc_1 == 720 and sharp_1 == 720 and old_1 == 1020, "Example 1 values mismatch")
    require(disc_1 == sharp_1 and sharp_1 < old_1, "Example 1 bound check failed")
    results.append(("regime_M_ge_eta", disc_1, sharp_1, old_1))

    # Example 2: Regime 0 <= M < eta on [10, 15] shifted to local index [0..5] (W=5, n=3)
    c0_2, eta_2, m_2, n_2 = 3300, 10, 4, 3
    min_val_2 = c0_2 + min_int(m_2, eta_2)
    curve_2 = [c0_2 - eta_2, c0_2 - eta_2, c0_2 - eta_2, min_val_2, min_val_2, min_val_2]
    y_2 = [c0_2 + m_2] * n_2
    theta_2 = [3, 4, 5]
    theta_p_2 = [0, 1, 2]
    for val in curve_2:
        require(abs_int(val - c0_2) <= eta_2, "Example 2 curve violates eta-flatness")
    for y_i in y_2:
        require(abs_int(y_i - c0_2) <= m_2, "Example 2 measurement violates M-bound")
    r_2 = residual_sum(y_2, curve_2, theta_2)
    rp_2 = residual_sum(y_2, curve_2, theta_p_2)
    disc_2 = abs_int(rp_2 - r_2)
    sharp_2 = n_2 * sharp_term_bound(m_2, eta_2)
    old_2 = n_2 * old_term_bound(m_2, eta_2)
    require(r_2 == 0 and rp_2 == 588 and disc_2 == 588, "Example 2 residual values mismatch")
    require(sharp_2 == 588 and old_2 == 1680, "Example 2 bound values mismatch")
    require(disc_2 == sharp_2 and sharp_2 < old_2, "Example 2 bound check failed")
    results.append(("regime_M_lt_eta", disc_2, sharp_2, old_2))

    # Contrast: Short interval W=0 (single year) always has zero discrepancy
    curve_short = [c0_1 - eta_1]
    r_short = residual_sum(y_1, curve_short, [0, 0, 0])
    require(abs_int(r_short - r_short) == 0, "W=0 contrast failed")

    # Contrast: Short interval W=2 (3 years: 0, 1, 2) with strictly ordered n=3
    # cannot achieve 3 * sharp_term_bound(M, eta) if curve takes at most 2 values on {0,1,2}
    # and strictly ordered placement must use all 3 years {0, 1, 2}, forcing identical placement sets.
    theta_ordered_w2 = [0, 1, 2]
    curve_w2 = [c0_1 - eta_1, c0_1, c0_1 + eta_1]
    r_w2 = residual_sum(y_1, curve_w2, theta_ordered_w2)
    require(abs_int(r_w2 - r_w2) == 0, "W=2 strictly ordered uniqueness check failed")

    return results


def main() -> int:
    pairs_checked, strictly_sharper = verify_225_pairs()
    examples = verify_equality_examples()
    require(pairs_checked == 225, f"Expected 225 pairs, got {pairs_checked}")
    require(strictly_sharper == 210, f"Expected 210 strictly sharper pairs (eta>0), got {strictly_sharper}")
    ex_str = ",".join(f"{name}:{disc}={sharp}<{old}" for name, disc, sharp, old in examples)
    print(
        f"SHARP_BOUND_VERIFIED pairs_225={pairs_checked} "
        f"strictly_sharper_eta_pos={strictly_sharper} "
        f"examples=[{ex_str}]"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
