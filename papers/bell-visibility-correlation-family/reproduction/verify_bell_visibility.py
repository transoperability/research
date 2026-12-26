"""Exact rational verifier for CHSH visibility and correlation-family thresholds.

Pure Python standard library (fractions, sys). Read-and-print only: no file writes,
no directories, no environment switches, no floating-point arithmetic, no asserts.
Modes:
  python3 -I verify_bell_visibility.py            (standard exact check)
  python3 -I -O verify_bell_visibility.py         (identical output under -O)
  python3 -I verify_bell_visibility.py --negative (injects isotropic rule fault)
"""

from fractions import Fraction
import sys


def main():
    negative = "--negative" in sys.argv
    failures = []

    # 1. Phase-damped Bell state vs. isotropic (Werner) visibility rule
    # Isotropic: T = diag(V, -V, V) -> M_iso(V) = 2 * V^2
    # Phase-damped: T = diag(v, -v, 1) -> M_pd(v) = 1 + v^2
    v_test = Fraction(1, 2)
    m_pd = Fraction(1) + v_test * v_test
    m_iso = Fraction(2) * v_test * v_test
    if m_pd != Fraction(5, 4):
        failures.append("phase_damped_value")
    if m_iso != Fraction(1, 2):
        failures.append("isotropic_value")
    if not (m_pd > 1 and m_iso < 1):
        failures.append("counterexample_separation")

    # 2. Correlation-interpolating family T_t = diag(t*sqrt(q), -t*sqrt(q), z)
    # where z = 1 - (1 - t) * q, q = 4*p*(1-p) in [0, 1], t in [0, 1].
    # Exact spectrum ordering z >= t >= t*sqrt(q) gives M(t) = z^2 + t^2 * q.
    spectral_checked = 0
    for i in range(1, 101):
        q = Fraction(i, 100)
        for j in range(101):
            t = Fraction(j, 100)
            z = Fraction(1) - (Fraction(1) - t) * q
            m_val = z * z + t * t * q
            if negative:
                m_val = Fraction(2) * t * t * q
            g_val = t * t - Fraction(2) * (Fraction(1) - t) + (Fraction(1) - t) ** 2 * q
            if z < t or t * t < t * t * q or (m_val - Fraction(1)) != q * g_val:
                failures.append(f"spectral_identity_q{i}_t{j}")
                break
            if (m_val > Fraction(1)) != (g_val > Fraction(0)):
                failures.append(f"threshold_sign_q{i}_t{j}")
                break
            if t == Fraction(1, 2) and not (m_val < Fraction(1)):
                failures.append(f"midpoint_violation_q{i}")
                break
            if t == Fraction(1) and m_val != Fraction(1) + q:
                failures.append(f"endpoint_t1_q{i}")
                break
            spectral_checked += 1
        if failures:
            break

    # 3. Exact rational checks for q = 0 (product state) and q = 1 (Bell state)
    for j in range(101):
        t = Fraction(j, 100)
        z0 = Fraction(1)
        m0 = z0 * z0
        if m0 != Fraction(1):
            failures.append(f"product_state_q0_t{j}")
            break
    # At q = 1: M(t) = 2*t^2, recovering the isotropic threshold t^2 > 1/2
    if not (Fraction(7, 10) ** 2 * 2 < 1 and Fraction(71, 100) ** 2 * 2 > 1):
        failures.append("bell_limit_q1")

    # 4. Exact midpoint formula M(1/2) - 1 = q*(q - 3)/4 < 0 for all q in (0, 1]
    midpoint_checked = 0
    for i in range(1, 101):
        q = Fraction(i, 100)
        z_half = Fraction(1) - q / Fraction(2)
        m_half = z_half * z_half + q / Fraction(4)
        rhs = q * (q - Fraction(3)) / Fraction(4)
        if (m_half - Fraction(1)) != rhs or rhs >= Fraction(0):
            failures.append(f"midpoint_formula_q{i}")
            break
        midpoint_checked += 1

    # 5. Dimensionless objective U(t) = max(0, M(t) - 1) - c*(t - 1/2) on [1/2, 1]
    cost_checked = 0
    if not failures:
        for iq in range(1, 21):
            q = Fraction(iq, 20)
            for ic in range(1, 61):
                c = Fraction(ic, 20)

                def u_val(t_arg):
                    z_arg = Fraction(1) - (Fraction(1) - t_arg) * q
                    m_arg = z_arg * z_arg + t_arg * t_arg * q
                    return max(Fraction(0), m_arg - Fraction(1)) - c * (t_arg - Fraction(1, 2))

                u_half = u_val(Fraction(1, 2))
                u_one = u_val(Fraction(1))
                expected = max(Fraction(0), q - c / Fraction(2))
                if u_half != Fraction(0) or u_one != q - c / Fraction(2):
                    failures.append(f"cost_endpoints_q{iq}_c{ic}")
                    break
                if max(u_half, u_one) != expected:
                    failures.append(f"cost_max_q{iq}_c{ic}")
                    break
                for j in range(1, 20):
                    t_int = Fraction(1, 2) + Fraction(j, 40)
                    if u_val(t_int) >= expected:
                        failures.append(f"cost_interior_q{iq}_c{ic}_j{j}")
                        break
                if failures:
                    break
                cost_checked += 1
            if failures:
                break

    # 6. Exhaustive 16-strategy local hidden-variable bound for CHSH
    max_abs_s = 0
    strategies = 0
    for a0 in (-1, 1):
        for a1 in (-1, 1):
            for b0 in (-1, 1):
                for b1 in (-1, 1):
                    s = a0 * b0 + a0 * b1 + a1 * b0 - a1 * b1
                    if abs(s) > max_abs_s:
                        max_abs_s = abs(s)
                    strategies += 1
    if strategies != 16 or max_abs_s != 2:
        failures.append("chsh_lhv_bound")

    if failures:
        print(f"FAIL negative={negative} first_failure={failures[0]}")
        return 1

    print(
        f"PASS negative={negative} "
        f"phase_damped=5/4 isotropic=1/2 "
        f"spectral_checked={spectral_checked} "
        f"midpoint_checked={midpoint_checked} "
        f"cost_checked={cost_checked} "
        f"lhv_strategies={strategies} lhv_max={max_abs_s}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
