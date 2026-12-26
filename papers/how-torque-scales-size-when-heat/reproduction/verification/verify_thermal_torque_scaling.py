#!/usr/bin/env python3
"""Exact rational verifier for conditional 7/2 thermal torque scaling.

Stdlib only (fractions.Fraction, itertools, sys).
Read-only: creates no directories, writes no files, uses zero floats and zero asserts.
Run:
  python3 -I -S -B -W error verification/verify_thermal_torque_scaling.py
  python3 -O -W error verification/verify_thermal_torque_scaling.py
  python3 -I -S -B -W error verification/verify_thermal_torque_scaling.py --negative
"""

from fractions import Fraction
from itertools import product
import sys


def compute_km_sq(s, B, mutated):
    """Squared motor constant K_M^2 = K_t^2 / R under isotropic scaling."""
    k_t = s * s
    r_inv = s  # R = 1/s
    if mutated:
        return B * s * s  # deliberate mutation: unjustified s^2 assumption
    return B * k_t * k_t * r_inv


def duty_max(s, A, B, C, x, mutated=False):
    """Allowed duty cycle under average copper-loss budget."""
    km_sq = compute_km_sq(s, B, mutated)
    tau_g = A * (s ** 4)
    q_allow = C * x * s * s
    return min(Fraction(1), km_sq * q_allow / (tau_g * tau_g))


def cost_obj(beta, x, c):
    """Dimensionless cooling-cost objective J(x) = 1 - min(1, beta*x) + c*(x - 1)."""
    return Fraction(1) - min(Fraction(1), beta * x) + c * (x - Fraction(1))


def cost_opt(beta, X, c):
    """Analytic global minimizer of J(x) on [1, X]."""
    z = max(Fraction(1), min(X, Fraction(1) / beta))
    if beta < Fraction(1) and c < beta:
        return z
    return Fraction(1)


def main():
    mutated = "--negative" in sys.argv
    failures = []

    # 1. Exact scaling identities: 5^5 = 3,125 rational parameter tuples
    n_scale = 0
    vals = tuple(Fraction(k) for k in (1, 2, 3, 4, 5))
    for s, A, B, C, x in product(vals, repeat=5):
        beta = (B * C) / (A * A * s)
        d_val = duty_max(s, A, B, C, x, mutated=mutated)
        d_ref = min(Fraction(1), beta * x)
        if d_val != d_ref:
            failures.append(
                f"scale identity mismatch at s={s},A={A},B={B},C={C},x={x}: {d_val} != {d_ref}"
            )
            if mutated:
                break
        tau_cont_sq = compute_km_sq(s, B, mutated) * (C * x * s * s)
        if tau_cont_sq != B * C * x * (s ** 7):
            failures.append(f"tau_cont^2 mismatch at s={s},B={B},C={C},x={x}")
            if mutated:
                break
        margin_sq = tau_cont_sq / ((A * (s ** 4)) ** 2)
        if margin_sq != (B * C * x) / (A * A * s):
            failures.append(f"margin^2 mismatch at s={s},A={A},B={B},C={C},x={x}")
            if mutated:
                break
        n_scale += 1

    # 2. Continuous cooling-cost optimization & exact argmin-set check: 25 * 5 * 24 = 3,000 cases
    n_cost = 0
    n_ties = 0
    if not failures:
        betas = [Fraction(i, j) for i in range(1, 6) for j in range(1, 6)]
        x_caps = [Fraction(k) for k in range(1, 6)]
        c_weights = [Fraction(k, 12) for k in range(1, 25)]
        for beta, X, c in product(betas, x_caps, c_weights):
            x_star = cost_opt(beta, X, c)
            j_star = cost_obj(beta, x_star, c)
            bp = max(Fraction(1), min(X, Fraction(1) / beta))
            pts = {Fraction(1), X, bp}
            for k in range(17):
                pts.add(Fraction(1) + (X - Fraction(1)) * Fraction(k, 16))
            is_tie = (beta < Fraction(1) and X > Fraction(1) and c == beta)
            if is_tie:
                n_ties += 1
            for xp in pts:
                j_xp = cost_obj(beta, xp, c)
                if j_star > j_xp:
                    failures.append(
                        f"cost optimum violation at beta={beta},X={X},c={c},x*={x_star},xp={xp}"
                    )
                    break
                if is_tie:
                    if xp <= bp and j_xp != j_star:
                        failures.append(
                            f"tie-interval equality violation at beta={beta},X={X},c={c},xp={xp}"
                        )
                        break
                    if xp > bp and j_xp <= j_star:
                        failures.append(
                            f"tie-interval strict-increase violation at beta={beta},X={X},c={c},xp={xp}"
                        )
                        break
                else:
                    if xp != x_star and j_xp <= j_star:
                        failures.append(
                            f"uniqueness violation at beta={beta},X={X},c={c},x*={x_star},xp={xp}"
                        )
                        break
            n_cost += 1

    # 3. Worked case s=4, A=B=C=1, P=4 and comparison with unjustified s^2 law
    worked_ok = False
    if not failures:
        s4 = Fraction(4)
        A1 = B1 = C1 = Fraction(1)
        P4 = Fraction(4)
        peak_ok = A1 * (s4 ** 4) <= P4 * (s4 ** 3)
        peak_fail = not (A1 * (Fraction(5) ** 4) <= P4 * (Fraction(5) ** 3))
        d_x1 = duty_max(s4, A1, B1, C1, Fraction(1), mutated=False)
        d_x4 = duty_max(s4, A1, B1, C1, Fraction(4), mutated=False)
        legacy_s2_duty = ((s4 * s4) / (s4 ** 4)) ** 2
        if peak_ok and peak_fail and d_x1 == Fraction(1, 4) and d_x4 == Fraction(1) and legacy_s2_duty == Fraction(1, 256):
            worked_ok = True
        else:
            failures.append("worked case s=4 mismatch")

    if failures:
        print(f"FAIL ({len(failures)} error(s)): {failures[0]}")
        sys.exit(1)

    print(
        f"PASS: scaling_identities={n_scale}/3125 "
        f"cost_cases={n_cost}/3000 ties={n_ties} "
        f"worked_s4={'OK' if worked_ok else 'FAIL'} "
        f"(duty_x1=1/4 duty_x4=1 legacy_s2=1/256)"
    )


if __name__ == "__main__":
    main()
