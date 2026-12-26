#!/usr/bin/env python3
"""
Exact rational verifier for Asymmetric-Mode Unimodal Mean-MAD Bounded-Support Risk Envelopes (v1.0.3).
"""

import ast
import sys
from fractions import Fraction


def frac_div(a, b):
    return a * Fraction(b.denominator, b.numerator)


def check_asymmetric_unimodal_params(mu, d, m0):
    if not (Fraction(0) < mu < Fraction(1)):
        raise ValueError("Mean out of (0, 1)")
    if not (Fraction(0) < m0 < mu):
        raise ValueError("Mode m0 out of (0, mu) for left-skewed branch")
    nu = Fraction(2) * mu - m0
    if not (Fraction(0) < nu < Fraction(1)):
        raise ValueError("Lifted mean nu = 2*mu - m0 out of (0, 1)")
    one_minus_mu = Fraction(1) - mu
    one_minus_m0 = Fraction(1) - m0
    d_min = frac_div(mu - m0, Fraction(2))
    d_max = frac_div(nu * one_minus_mu * one_minus_mu, one_minus_m0)
    d_crit = frac_div((mu - m0) * one_minus_mu, one_minus_m0)
    if not (d_min < d < d_max):
        raise ValueError("MAD out of strict interior (d_min, d_max)")
    return nu, d_min, d_crit, d_max


def psi_x(t, m0, x):
    if x >= m0:
        if t <= x:
            return Fraction(0)
        return frac_div((t - x) * (t - x), Fraction(2) * (t - m0))
    if t >= x:
        return (m0 - x) + frac_div(t - m0, Fraction(2))
    return frac_div((m0 - x) * (m0 - x), Fraction(2) * (m0 - t))


def psi_prime_x(t, m0, x):
    if x >= m0:
        if t <= x:
            return Fraction(0)
        return Fraction(1, 2) - frac_div((x - m0) * (x - m0), Fraction(2) * (t - m0) * (t - m0))
    if t >= x:
        return Fraction(1, 2)
    return frac_div((m0 - x) * (m0 - x), Fraction(2) * (m0 - t) * (m0 - t))


def verify_khinchine_asymmetric_moments(atoms_weights, mu, d, m0):
    total_p = Fraction(0)
    mean_y = Fraction(0)
    pos_excess = Fraction(0)
    for t, w in atoms_weights:
        if t < Fraction(0) or t > Fraction(1) or w < Fraction(0):
            raise ValueError("Invalid mixing atom or weight")
        total_p += w
        mean_y += w * (m0 + frac_div(t - m0, Fraction(2)))
        pos_excess += w * psi_x(t, m0, mu)
    if total_p != Fraction(1):
        raise ValueError("Mixing weights do not sum to 1")
    if mean_y != mu or Fraction(2) * pos_excess != d:
        raise ValueError("Asymmetric unimodal moments (mu, d) mismatch")


def stoploss_of_mixing(atoms_weights, m0, x):
    val = Fraction(0)
    for t, w in atoms_weights:
        val += w * psi_x(t, m0, x)
    return val


def verify_dual_majorant(eval_lambda, m0, x, test_grid):
    for t in test_grid:
        if eval_lambda(t) < psi_x(t, m0, x):
            raise ValueError("Dual majorant below psi_x(t)")


def verify_high_mad_invariance_witness():
    mu = Fraction(2, 5)
    m0 = Fraction(1, 5)
    d = Fraction(1, 5)
    nu, d_min, d_crit, d_max = check_asymmetric_unimodal_params(mu, d, m0)
    if nu != Fraction(3, 5) or d_min != Fraction(1, 10) or d_crit != Fraction(3, 20) or d_max != Fraction(27, 100):
        raise ValueError("Threshold mismatch")

    one_minus_mu = Fraction(1) - mu
    one_minus_m0 = Fraction(1) - m0
    p1 = frac_div(d * one_minus_m0, one_minus_mu * one_minus_mu)
    p0 = frac_div(mu - nu + p1 * one_minus_mu, mu)
    pmu = Fraction(1) - p0 - p1
    if pmu != frac_div(one_minus_m0 * (d_max - d), mu * one_minus_mu * one_minus_mu) or not (pmu > Fraction(0)):
        raise ValueError("High-MAD p_mu closed form mismatch")
    law = [(Fraction(0), p0), (mu, pmu), (Fraction(1), p1)]
    verify_khinchine_asymmetric_moments(law, mu, d, m0)

    x = Fraction(3, 4)
    primal = stoploss_of_mixing(law, m0, x)
    h12_formula = frac_div(d * (Fraction(1) - x) * (Fraction(1) - x), Fraction(2) * one_minus_mu * one_minus_mu)
    if primal != h12_formula or primal != Fraction(5, 288):
        raise ValueError("High-MAD invariance check failed")

    slope = frac_div(psi_x(Fraction(1), m0, x), psi_x(Fraction(1), m0, mu))
    verify_dual_majorant(lambda t: slope * psi_x(t, m0, mu), m0, x, [Fraction(k, 40) for k in range(41)])

    # Check CVaR boundary below beta = 1 - d/(1-mu) = 2/3 at beta = 3/5
    beta_low = Fraction(3, 5)
    cvar_tail = Fraction(1) - frac_div(one_minus_mu * one_minus_mu * (Fraction(1) - beta_low), Fraction(2) * d)
    cvar_mid = mu + frac_div(d, Fraction(2) * (Fraction(1) - beta_low))
    if cvar_tail != Fraction(16, 25) or cvar_mid != Fraction(13, 20) or not (cvar_mid > cvar_tail):
        raise ValueError("CVaR below 1 - d/(1-mu) check failed")


def verify_low_mad_shrinkage_witness():
    mu = Fraction(2, 5)
    m0 = Fraction(1, 5)
    d = Fraction(7, 60)
    nu, _, _, _ = check_asymmetric_unimodal_params(mu, d, m0)

    a_plus = Fraction(1, 2)
    p1 = Fraction(1, 5)
    law = [(a_plus, Fraction(4, 5)), (Fraction(1), p1)]
    verify_khinchine_asymmetric_moments(law, mu, d, m0)

    x = Fraction(3, 4)
    primal = stoploss_of_mixing(law, m0, x)
    h12_bound = frac_div(d * (Fraction(1) - x) * (Fraction(1) - x), Fraction(2) * (Fraction(1) - mu) * (Fraction(1) - mu))
    if primal != Fraction(1, 128) or not (primal < h12_bound):
        raise ValueError("Low-MAD strict shrinkage failed")

    psi_x_1 = psi_x(Fraction(1), m0, x)
    psi_mu_1 = psi_x(Fraction(1), m0, mu)
    psi_mu_a = psi_x(a_plus, m0, mu)
    psi_mu_prime_a = psi_prime_x(a_plus, m0, mu)
    denom = (psi_mu_1 - psi_mu_a) - (Fraction(1) - a_plus) * psi_mu_prime_a
    gamma = frac_div(psi_x_1, denom)

    # Closed-form gamma identity and concavity condition gamma * g^2 <= (x - m0)^2
    g = mu - m0
    denom_cf = frac_div(
        g * g * (Fraction(1) - a_plus) * (Fraction(1) - a_plus),
        Fraction(2) * (Fraction(1) - m0) * (a_plus - m0) * (a_plus - m0),
    )
    gamma_cf = frac_div(
        (Fraction(1) - x) * (Fraction(1) - x) * (a_plus - m0) * (a_plus - m0),
        g * g * (Fraction(1) - a_plus) * (Fraction(1) - a_plus),
    )
    if denom != denom_cf or gamma != gamma_cf or gamma * g * g > (x - m0) * (x - m0):
        raise ValueError("Low-MAD closed-form gamma identity failed")

    beta = -gamma * psi_mu_prime_a
    alpha = -beta * a_plus - gamma * psi_mu_a

    def lam(t):
        return alpha + beta * t + gamma * psi_x(t, m0, mu)

    grid = [Fraction(k, 40) for k in range(41)] + [a_plus, x, Fraction(1)]
    verify_dual_majorant(lam, m0, x, grid)

    # Low-MAD CVaR threshold ordering: 1 - p1*(1-a_+)/(1-m0) > 1 - d/(1-mu)
    beta_thresh_low = Fraction(1) - frac_div(p1 * (Fraction(1) - a_plus), Fraction(1) - m0)
    beta_thresh_sym = Fraction(1) - frac_div(d, Fraction(1) - mu)
    if not (beta_thresh_low > beta_thresh_sym):
        raise ValueError("Low-MAD CVaR threshold ordering failed")

    # Exact identity for (1 - a_+)*(d/(1-mu) - (nu-a_+)/(1-m0))
    lhs_id = (Fraction(1) - a_plus) * (frac_div(d, Fraction(1) - mu) - frac_div(nu - a_plus, Fraction(1) - m0))
    rhs_id = frac_div((Fraction(1) - nu) * (a_plus - mu) * (a_plus - mu), (Fraction(1) - mu) * (a_plus - m0)) + frac_div((nu - a_plus) * (a_plus - mu), Fraction(1) - m0)
    if lhs_id != rhs_id or not (lhs_id > Fraction(0)):
        raise ValueError("Low-MAD CVaR threshold identity failed")

    # CVaR witness at beta_cvar = 19/20: exact symmetric-mode bound is 323/350
    beta_cvar = Fraction(19, 20)
    cvar_h15 = Fraction(1) - frac_div((Fraction(1) - m0) * (Fraction(1) - beta_cvar), Fraction(2) * p1)
    p1_h12 = frac_div(d, Fraction(1) - mu)
    cvar_h12 = Fraction(1) - frac_div((Fraction(1) - mu) * (Fraction(1) - beta_cvar), Fraction(2) * p1_h12)
    if cvar_h15 != Fraction(9, 10) or cvar_h12 != Fraction(323, 350) or not (cvar_h15 < cvar_h12):
        raise ValueError("Low-MAD CVaR dominance failed")


def verify_lower_half_two_point_witness():
    mu = Fraction(2, 5)
    m0 = Fraction(1, 5)
    d = Fraction(1, 5)
    check_asymmetric_unimodal_params(mu, d, m0)

    b_minus = Fraction(4, 5)
    law = [(Fraction(0), Fraction(1, 4)), (b_minus, Fraction(3, 4))]
    verify_khinchine_asymmetric_moments(law, mu, d, m0)

    x = Fraction(3, 10)
    primal = stoploss_of_mixing(law, m0, x)
    if primal != Fraction(5, 32):
        raise ValueError("Lower-half stop-loss mismatch")

    beta = Fraction(1, 8)
    gamma = Fraction(13, 16)
    verify_dual_majorant(lambda t: beta * t + gamma * psi_x(t, m0, mu), m0, x, [Fraction(k, 40) for k in range(41)])


def verify_theorem3_gamma_gt_one_case():
    # Instance where gamma > 1 yet the corrected h(z)/g_z^2 monotonicity proof holds
    mu = Fraction(17, 20)
    m0 = Fraction(4, 5)
    b_minus = Fraction(91, 100)
    d = Fraction(162, 5005)
    nu, d_min, _, d_max = check_asymmetric_unimodal_params(mu, d, m0)
    if not (d_min < d < d_max):
        raise ValueError("Theorem 3 instance out of bounds")
    x = m0
    h_x = b_minus * psi_prime_x(b_minus, m0, x) - psi_x(b_minus, m0, x)
    h_mu = b_minus * psi_prime_x(b_minus, m0, mu) - psi_x(b_minus, m0, mu)
    if not (h_x > frac_div(Fraction(3) * m0, Fraction(8))) or not (h_mu > frac_div(Fraction(3) * m0, Fraction(8)) + frac_div(mu - m0, Fraction(2))):
        raise ValueError("Theorem 3 h(z) lower bound failed")
    gamma = frac_div(h_x, h_mu)
    beta = frac_div(psi_x(b_minus, m0, x) - gamma * psi_x(b_minus, m0, mu), b_minus)
    if gamma != Fraction(484, 417) or beta != Fraction(11, 278) or not (gamma > Fraction(1)):
        raise ValueError("Theorem 3 gamma > 1 witness mismatch")
    verify_dual_majorant(lambda t: beta * t + gamma * psi_x(t, m0, mu), m0, x, [Fraction(k, 40) for k in range(41)] + [b_minus])


def run_negative_controls():
    passed = 0
    try:
        check_asymmetric_unimodal_params(Fraction(2, 5), Fraction(1, 20), Fraction(1, 5))
    except ValueError:
        passed += 1
    else:
        raise ValueError("Negative control 1 failed: accepted d < d_min")

    try:
        check_asymmetric_unimodal_params(Fraction(2, 5), Fraction(1, 5), Fraction(9, 10))
    except ValueError:
        passed += 1
    else:
        raise ValueError("Negative control 2 failed: accepted infeasible mode")

    try:
        verify_dual_majorant(lambda t: Fraction(0), Fraction(1, 5), Fraction(3, 4), [Fraction(1)])
    except ValueError:
        passed += 1
    else:
        raise ValueError("Negative control 3 failed: accepted invalid majorant")
    return passed


def self_audit_ast():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    divs = 0
    floats = 0
    asserts = 0
    evals = 0
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            divs += 1
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("eval", "exec"):
            evals += 1
    if divs != 0 or floats != 0 or asserts != 0 or evals != 0:
        raise ValueError("AST purity audit failed")
    return divs, floats, asserts, evals


def main():
    divs, floats, asserts, evals = self_audit_ast()
    verify_high_mad_invariance_witness()
    verify_low_mad_shrinkage_witness()
    verify_lower_half_two_point_witness()
    verify_theorem3_gamma_gt_one_case()
    neg_passed = run_negative_controls()
    sys.stdout.write(
        "ALL_CHECKS_PASSED cvar_h12=323/350 cvar_mid=13/20 thm3_gamma=484/417"
        + " negative_controls=" + str(neg_passed) + "/3"
        + " divs=" + str(divs)
        + " floats=" + str(floats)
        + " asserts=" + str(asserts)
        + " evals=" + str(evals) + "\n"
    )


if __name__ == "__main__":
    main()
