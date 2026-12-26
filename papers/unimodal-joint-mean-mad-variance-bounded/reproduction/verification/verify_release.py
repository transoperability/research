#!/usr/bin/env python3
"""
Exact rational 5-ZERO verifier for Unimodal Joint Mean-MAD-Variance Bounded-Support Risk Envelopes (1.0.0-rc2):
Unimodal Joint Mean-MAD-Variance Bounded-Support Risk Envelopes.
"""

import ast
import sys
from fractions import Fraction


def frac_div(a, b):
    return a * Fraction(b.denominator, b.numerator)


def check_unimodal_mmv_params(mu, d, sig2):
    if not (Fraction(0) < mu < Fraction(1)):
        raise ValueError("Mean out of (0, 1)")
    one_minus_mu = Fraction(1) - mu
    if not (Fraction(0) < d < mu * one_minus_mu):
        raise ValueError("Unimodal MAD out of (0, mu*(1-mu))")
    m = mu if mu <= one_minus_mu else one_minus_mu
    two_d = Fraction(2) * d
    if two_d <= m:
        sig2_min = frac_div(Fraction(4) * d * d, Fraction(3))
    else:
        sig2_min = frac_div(m * m * d, Fraction(3) * (m - d))
    sig2_max = frac_div(d, Fraction(3))
    if not (sig2_min < sig2 < sig2_max):
        raise ValueError("Unimodal variance out of strict interior (sig2_min, d/3)")
    return sig2_min, sig2_max


def verify_khinchine_law_moments(atoms_weights, mu, d, sig2):
    total_p = Fraction(0)
    mean_y = Fraction(0)
    mad_y = Fraction(0)
    var_y = Fraction(0)
    for t, w in atoms_weights:
        if t < Fraction(0) or t > Fraction(1):
            raise ValueError("Mixing atom outside [0, 1]")
        if w < Fraction(0):
            raise ValueError("Negative mixing weight")
        total_p += w
        diff = t - mu
        abs_diff = diff if diff >= Fraction(0) else -diff
        mean_y += w * (mu + frac_div(diff, Fraction(2)))
        mad_y += w * frac_div(abs_diff, Fraction(2))
        var_y += w * frac_div(diff * diff, Fraction(3))
    if total_p != Fraction(1):
        raise ValueError("Mixing weights do not sum to 1")
    if mean_y != mu or mad_y != d or var_y != sig2:
        raise ValueError("Unimodal moments (mu, d, sig2) mismatch")


def psi_x(t, mu, x):
    if t <= x:
        return Fraction(0)
    num = (t - x) * (t - x)
    den = Fraction(2) * (t - mu)
    return frac_div(num, den)


def stoploss_unimodal_of_mixing(atoms_weights, mu, x):
    val = Fraction(0)
    for t, w in atoms_weights:
        val += w * psi_x(t, mu, x)
    return val


def verify_dual_majorant(eval_lambda, mu, x, test_grid):
    for t in test_grid:
        if eval_lambda(t) < psi_x(t, mu, x):
            raise ValueError("Dual majorant below psi_x(t)")


def verify_u1_witness():
    # mu = 2/5, d = 3/20, sig2 = 169/4800 => 2d = 3/10, 3*sig2 = 169/1600
    mu = Fraction(2, 5)
    d = Fraction(3, 20)
    sig2 = Fraction(169, 4800)
    check_unimodal_mmv_params(mu, d, sig2)

    p_plus = Fraction(4, 13)
    p_minus = Fraction(9, 13)
    a0 = Fraction(11, 60)
    b0 = Fraction(71, 80)
    law = [(a0, p_minus), (b0, p_plus)]
    verify_khinchine_law_moments(law, mu, d, sig2)

    x = Fraction(1, 2)
    primal = stoploss_unimodal_of_mixing(law, mu, x)
    if primal != Fraction(961, 20280):
        raise ValueError("U1 stop-loss mismatch")

    # Dual majorant: Lambda_L(t) = eta*(t-a0)^2, Lambda_R(t) = psi_x(b0) + psi_x'(b0)*(t-b0) + eta*(t-b0)^2
    val_b0 = psi_x(b0, mu, x)
    slope_b0 = frac_div((b0 - mu) * (b0 - mu) - (x - mu) * (x - mu), Fraction(2) * (b0 - mu) * (b0 - mu))
    eta = frac_div(slope_b0 * (b0 - mu) - val_b0, (b0 - mu) * (b0 - mu) - (mu - a0) * (mu - a0))

    def lam(t):
        if t <= mu:
            return eta * (t - a0) * (t - a0)
        return val_b0 + slope_b0 * (t - b0) + eta * (t - b0) * (t - b0)

    grid = [Fraction(k, 80) for k in range(81)] + [a0, mu, x, b0]
    verify_dual_majorant(lam, mu, x, grid)
    dual_val = p_minus * lam(a0) + p_plus * lam(b0)
    if dual_val != primal:
        raise ValueError("U1 strong duality gap")


def verify_u2_witness():
    # mu = 2/5, d = 3/20, sig2 = 169/4800, u = 1/2 => Delta = 231/818, x = 2791/4090
    mu = Fraction(2, 5)
    d = Fraction(3, 20)
    sig2 = Fraction(169, 4800)
    check_unimodal_mmv_params(mu, d, sig2)

    u = Fraction(1, 2)
    Delta = Fraction(231, 818)
    x = mu + Delta
    delta = Fraction(71, 320)
    a = mu - delta
    b = mu + delta
    c = mu + u
    if not (Fraction(0) < a < mu < b < x < c < Fraction(1)):
        raise ValueError("U2 atom ordering violated")

    p_a = frac_div(d, delta)
    p_c = frac_div(Fraction(2) * d - delta, u - delta)
    p_b = Fraction(1) - p_a - p_c
    law = [(a, p_a), (b, p_b), (c, p_c)]
    verify_khinchine_law_moments(law, mu, d, sig2)

    primal = stoploss_unimodal_of_mixing(law, mu, x)
    if primal != Fraction(2225, 167281):
        raise ValueError("U2 stop-loss mismatch")

    eta = frac_div(u * u - Delta * Delta, Fraction(4) * u * u * (u - delta))

    def lam(t):
        if t <= mu:
            return eta * (t - a) * (t - a)
        return eta * (t - b) * (t - b)

    grid = [Fraction(k, 80) for k in range(81)] + [a, mu, b, x, c]
    verify_dual_majorant(lam, mu, x, grid)
    dual_val = p_a * lam(a) + p_b * lam(b) + p_c * lam(c)
    if dual_val != primal:
        raise ValueError("U2 strong duality gap")


def verify_u3_expectile_and_cvar_witness():
    # mu = 2/5, d = 3/20, sig2 = 169/4800, x = 9/10 > x2 = 2711/3725
    mu = Fraction(2, 5)
    d = Fraction(3, 20)
    sig2 = Fraction(169, 4800)
    check_unimodal_mmv_params(mu, d, sig2)

    one_minus_mu = Fraction(1) - mu
    two_d = Fraction(2) * d
    three_sig2 = Fraction(3) * sig2
    delta2 = frac_div(two_d * one_minus_mu - three_sig2, one_minus_mu - two_d)
    a = mu - delta2
    b = mu + delta2
    p_a = frac_div(d, delta2)
    p_1 = frac_div(two_d - delta2, one_minus_mu - delta2)
    p_b = Fraction(1) - p_a - p_1
    law = [(a, p_a), (b, p_b), (Fraction(1), p_1)]
    verify_khinchine_law_moments(law, mu, d, sig2)

    x = Fraction(9, 10)
    primal = stoploss_unimodal_of_mixing(law, mu, x)
    if p_1 != Fraction(25, 169) or primal != Fraction(5, 4056):
        raise ValueError("U3 stop-loss mismatch")

    eta = frac_div(psi_x(Fraction(1), mu, x), (Fraction(1) - b) * (Fraction(1) - b))

    def lam(t):
        if t <= mu:
            return eta * (t - a) * (t - a)
        return eta * (t - b) * (t - b)

    grid = [Fraction(k, 80) for k in range(81)] + [a, mu, b, x, Fraction(1)]
    verify_dual_majorant(lam, mu, x, grid)

    # Expectile witness: tau = 2033/2038 => E_max^{MMV,uni}(tau) = 9/10
    tau = Fraction(2033, 2038)
    kappa = frac_div(Fraction(1) - tau, Fraction(2) * tau - Fraction(1))
    if primal != kappa * (x - mu):
        raise ValueError("U3 expectile FOC failed")

    # CVaR witness at beta = 19/20 in U3: CVaR_max^{MMV,uni}(19/20) = 4493/5000 < 47/50 (H12) < 1 (H11, H13)
    beta = Fraction(19, 20)
    cvar_uni_mmv = Fraction(1) - frac_div(one_minus_mu * (Fraction(1) - beta), Fraction(2) * p_1)
    p1_uni_mad = frac_div(d, one_minus_mu)
    cvar_uni_mad = Fraction(1) - frac_div(one_minus_mu * (Fraction(1) - beta), Fraction(2) * p1_uni_mad)
    if cvar_uni_mmv != Fraction(4493, 5000) or cvar_uni_mad != Fraction(47, 50):
        raise ValueError("U3 CVaR witness mismatch")
    if not (cvar_uni_mmv < cvar_uni_mad < Fraction(1)):
        raise ValueError("U3 CVaR strict ordering failed")


def run_negative_controls():
    # 1. Variance above d/3 must fail
    try:
        check_unimodal_mmv_params(Fraction(2, 5), Fraction(3, 20), Fraction(1, 15))
    except ValueError:
        pass
    else:
        raise ValueError("Negative control 1 failed: accepted sig2 > d/3")

    # 2. Variance below 4*d^2/3 must fail
    try:
        check_unimodal_mmv_params(Fraction(2, 5), Fraction(3, 20), Fraction(1, 50))
    except ValueError:
        pass
    else:
        raise ValueError("Negative control 2 failed: accepted sig2 < 4*d^2/3")

    # 3. Invalid dual majorant below psi_x(t) must fail
    try:
        verify_dual_majorant(lambda t: Fraction(0), Fraction(2, 5), Fraction(1, 2), [Fraction(1)])
    except ValueError:
        pass
    else:
        raise ValueError("Negative control 3 failed: accepted invalid majorant")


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
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("eval", "exec"):
            evals += 1
    if divs != 0 or floats != 0 or asserts != 0 or evals != 0:
        raise ValueError("5-ZERO AST audit failed")
    return divs, floats, asserts, evals


def main():
    divs, floats, asserts, evals = self_audit_ast()
    verify_u1_witness()
    verify_u2_witness()
    verify_u3_expectile_and_cvar_witness()
    run_negative_controls()
    sys.stdout.write(
        "ALL_CHECKS_PASSED divs=" + str(divs)
        + " floats=" + str(floats)
        + " asserts=" + str(asserts)
        + " evals=" + str(evals) + "\n"
    )


if __name__ == "__main__":
    main()
