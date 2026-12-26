#!/usr/bin/env python3
"""
Exact rational pure-rational verifier for Joint Mean-MAD-Variance Bounded-Support Risk Envelopes (1.0.1):
Joint Mean-MAD-Variance Bounded-Support Risk Envelopes.
"""

import ast
import sys
from fractions import Fraction


def frac_div(a, b):
    return a * Fraction(b.denominator, b.numerator)


def check_mmv_params(mu, d, sig2):
    if not (Fraction(0) < mu < Fraction(1)):
        raise ValueError("Mean out of (0, 1)")
    one_minus_mu = Fraction(1) - mu
    if not (Fraction(0) < d < Fraction(2) * mu * one_minus_mu):
        raise ValueError("MAD out of (0, 2*mu*(1-mu))")
    m = mu if mu <= one_minus_mu else one_minus_mu
    if d <= m:
        sig2_min = d * d
    else:
        sig2_min = frac_div(m * m * d, Fraction(2) * m - d)
    sig2_max = frac_div(d, Fraction(2))
    if not (sig2_min < sig2 < sig2_max):
        raise ValueError("Variance out of strict interior (sig2_min, d/2)")
    return sig2_min, sig2_max


def verify_law_moments(atoms_weights, mu, d, sig2):
    total_p = Fraction(0)
    mean_x = Fraction(0)
    mad_x = Fraction(0)
    var_x = Fraction(0)
    for t, w in atoms_weights:
        if t < Fraction(0) or t > Fraction(1):
            raise ValueError("Support point outside [0, 1]")
        if w < Fraction(0):
            raise ValueError("Negative weight")
        total_p += w
        diff = t - mu
        abs_diff = diff if diff >= Fraction(0) else -diff
        mean_x += w * t
        mad_x += w * abs_diff
        var_x += w * diff * diff
    if total_p != Fraction(1):
        raise ValueError("Weights do not sum to 1")
    if mean_x != mu or mad_x != d or var_x != sig2:
        raise ValueError("Moments (mu, d, sig2) mismatch")


def stoploss_of_law(atoms_weights, x):
    val = Fraction(0)
    for t, w in atoms_weights:
        if t > x:
            val += w * (t - x)
    return val


def verify_dual_majorant(eval_lambda, x, test_grid):
    for t in test_grid:
        payoff = t - x if t > x else Fraction(0)
        if eval_lambda(t) < payoff:
            raise ValueError("Dual majorant below (t - x)_+")


def verify_r2a_witness():
    # mu = 2/5, d = 3/10, sig2 = 169/1600, x = 3/5 in [mu, x1=361/480]
    mu = Fraction(2, 5)
    d = Fraction(3, 10)
    sig2 = Fraction(169, 1600)
    check_mmv_params(mu, d, sig2)

    p_plus = Fraction(4, 13)
    p_minus = Fraction(9, 13)
    a = Fraction(11, 60)
    b = Fraction(71, 80)
    law = [(a, p_minus), (b, p_plus)]
    verify_law_moments(law, mu, d, sig2)

    x = Fraction(3, 5)
    primal = stoploss_of_law(law, x)
    expected = frac_div(d, Fraction(2)) - p_plus * (x - mu)
    if primal != expected or primal != Fraction(23, 260):
        raise ValueError("R2a stop-loss mismatch")

    # Dual majorant: Lambda_L(t) = eta*(t-a)^2, Lambda_R(t) = (t-x) + eta*(t-b)^2
    eta = frac_div(x - mu, (b - mu) * (b - mu) - (mu - a) * (mu - a))

    def lam(t):
        if t <= mu:
            return eta * (t - a) * (t - a)
        return (t - x) + eta * (t - b) * (t - b)

    grid = [Fraction(k, 80) for k in range(81)] + [a, mu, b, x]
    verify_dual_majorant(lam, x, grid)
    dual_val = lam(a) * p_minus + lam(b) * p_plus
    if dual_val != primal:
        raise ValueError("R2a strong duality gap")


def verify_r2b_witness():
    # mu = 2/5, d = 3/10, sig2 = 169/1600, x = 127/160 in (361/480, 791/960)
    mu = Fraction(2, 5)
    d = Fraction(3, 10)
    sig2 = Fraction(169, 1600)
    check_mmv_params(mu, d, sig2)

    x = Fraction(127, 160)
    delta = Fraction(19, 80)
    a = mu - delta
    b = mu + delta
    c = Fraction(2) * x - b
    if not (Fraction(0) < a < mu < b < x < c < Fraction(1)):
        raise ValueError("R2b atom ordering violated")

    p_a = frac_div(d, Fraction(2) * delta)
    p_c = frac_div(d - delta, Fraction(2) * (x - mu - delta))
    p_b = Fraction(1) - p_a - p_c
    law = [(a, p_a), (b, p_b), (c, p_c)]
    verify_law_moments(law, mu, d, sig2)

    primal = stoploss_of_law(law, x)
    expected = frac_div(d - delta, Fraction(2))
    if primal != expected or primal != Fraction(1, 32):
        raise ValueError("R2b stop-loss mismatch")

    eta = frac_div(Fraction(1), Fraction(4) * (x - mu - delta))

    def lam(t):
        if t <= mu:
            return eta * (t - a) * (t - a)
        return eta * (t - b) * (t - b)

    grid = [Fraction(k, 80) for k in range(81)] + [a, mu, b, x, c]
    verify_dual_majorant(lam, x, grid)
    dual_val = p_a * lam(a) + p_b * lam(b) + p_c * lam(c)
    if dual_val != primal:
        raise ValueError("R2b strong duality gap")

    # Expectile witness: tau = 68/73 => E_max(tau) = 127/160
    tau = Fraction(68, 73)
    kappa = frac_div(Fraction(1) - tau, Fraction(2) * tau - Fraction(1))
    if primal != kappa * (x - mu):
        raise ValueError("R2b expectile FOC failed")


def verify_r2c_and_cvar_witness():
    # mu = 2/5, d = 3/10, sig2 = 169/1600, x = 9/10 > x2 = 791/960
    mu = Fraction(2, 5)
    d = Fraction(3, 10)
    sig2 = Fraction(169, 1600)
    check_mmv_params(mu, d, sig2)

    one_minus_mu = Fraction(1) - mu
    delta2 = frac_div(d * one_minus_mu - sig2, one_minus_mu - d)
    if delta2 != Fraction(119, 480):
        raise ValueError("R2c delta2 mismatch")

    a = mu - delta2
    b = mu + delta2
    p_a = frac_div(d, Fraction(2) * delta2)
    p_1 = frac_div(d - delta2, one_minus_mu - delta2)
    p_b = Fraction(1) - p_a - p_1
    law = [(a, p_a), (b, p_b), (Fraction(1), p_1)]
    verify_law_moments(law, mu, d, sig2)

    x = Fraction(9, 10)
    primal = stoploss_of_law(law, x)
    if p_1 != Fraction(25, 169) or primal != p_1 * (Fraction(1) - x):
        raise ValueError("R2c stop-loss mismatch")

    eta = frac_div(Fraction(1) - x, (Fraction(1) - b) * (Fraction(1) - b))

    def lam(t):
        if t <= mu:
            return eta * (t - a) * (t - a)
        return eta * (t - b) * (t - b)

    grid = [Fraction(k, 80) for k in range(81)] + [a, mu, b, x, Fraction(1)]
    verify_dual_majorant(lam, x, grid)

    # CVaR witness at beta = 4/5: CVaR_max^MMV(4/5) = 19/20 < 1
    beta = Fraction(4, 5)
    # Using x* = 127/160 from R2b where s = Delta - d = 3/32 and ratio (s/sqrt(s^2+sig2-d^2)) = (3/32)/(5/32) = 3/5 = 2*beta-1
    x_star = Fraction(127, 160)
    cvar_mmv = x_star + frac_div(Fraction(1, 32), Fraction(1) - beta)
    if cvar_mmv != Fraction(19, 20):
        raise ValueError("CVaR witness mismatch")
    cvar_mad_uncapped = mu + frac_div(d, Fraction(2) * (Fraction(1) - beta))
    if not (cvar_mmv < Fraction(1) < cvar_mad_uncapped):
        raise ValueError("CVaR strict improvement over MAD failed")


def verify_clamped_regime_witness():
    # mu = 1/4, d = 3/10, sig2 = 1/10 (d > mu, sig2 < d - mu*(1-mu) = 9/80)
    mu = Fraction(1, 4)
    d = Fraction(3, 10)
    sig2 = Fraction(1, 10)
    check_mmv_params(mu, d, sig2)

    p0 = frac_div(d, Fraction(2) * mu)
    b = Fraction(7, 12)
    p1 = Fraction(1, 25)
    pb = Fraction(1) - p0 - p1
    law = [(Fraction(0), p0), (b, pb), (Fraction(1), p1)]
    verify_law_moments(law, mu, d, sig2)

    # Verify conditional mass, mean, and variance on (mu, 1] per Remark 2
    q = Fraction(1) - p0
    mu_plus = frac_div(mu, q)
    cond_var_1 = frac_div((sig2 + mu * mu) * q - mu * mu, q * q)
    cond_var_2 = frac_div(
        Fraction(2) * mu * (Fraction(2) * mu * sig2 - d * (mu * mu + sig2)),
        (Fraction(2) * mu - d) * (Fraction(2) * mu - d),
    )
    if q != Fraction(2, 5) or mu_plus != Fraction(5, 8):
        raise ValueError("Clamped-regime conditional mass/mean mismatch")
    if cond_var_1 != Fraction(1, 64) or cond_var_2 != Fraction(1, 64):
        raise ValueError("Clamped-regime conditional variance mismatch")

    x = Fraction(17, 20)
    primal = stoploss_of_law(law, x)
    if primal != Fraction(3, 500):
        raise ValueError("Clamped-regime stop-loss mismatch")


def run_negative_controls():
    # 1. Variance above d/2 must fail
    try:
        check_mmv_params(Fraction(2, 5), Fraction(3, 10), Fraction(1, 5))
    except ValueError:
        pass
    else:
        raise ValueError("Negative control 1 failed: accepted sig2 > d/2")

    # 2. Variance below sig2_min must fail
    try:
        check_mmv_params(Fraction(2, 5), Fraction(3, 10), Fraction(2, 25))
    except ValueError:
        pass
    else:
        raise ValueError("Negative control 2 failed: accepted sig2 < sig2_min")

    # 3. Perturbed dual majorant below (t - x)_+ must fail
    try:
        verify_dual_majorant(lambda t: Fraction(0), Fraction(1, 2), [Fraction(1)])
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
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("eval", "exec"):
            evals += 1
    if divs != 0 or floats != 0 or asserts != 0 or evals != 0:
        raise ValueError("pure-rational AST audit failed")
    return divs, floats, asserts, evals




def verify_boundary_and_branch_witnesses():
    # 1. Remark 1 witness: mu=1/2, sigma=1/10 -> law {2/5: 1/2, 3/5: 1/2} has d=1/10 > 1/26
    mu1 = Fraction(1, 2)
    sig2_1 = Fraction(1, 100)
    d1 = Fraction(1, 10)
    verify_law_moments([(Fraction(2, 5), Fraction(1, 2)), (Fraction(3, 5), Fraction(1, 2))], mu1, d1, sig2_1)
    m1 = mu1
    bad_upper = frac_div(Fraction(2) * m1 * sig2_1, m1 * m1 + sig2_1)
    if not (bad_upper == Fraction(1, 26) and d1 > bad_upper):
        raise ValueError("Remark 1 witness check failed")

    # 2. Theorem 2 Regime 2 vertex check: (2/5, 3/10, 169/1600), x=9/20
    mu = Fraction(2, 5)
    d = Fraction(3, 10)
    p_plus = Fraction(4, 13)
    a0 = mu - frac_div(d, Fraction(2) * (Fraction(1) - p_plus))
    b0 = mu + frac_div(d, Fraction(2) * p_plus)
    x = Fraction(9, 20)
    eta = frac_div(x - mu, (b0 - mu) * (b0 - mu) - (mu - a0) * (mu - a0))
    t_star = b0 - frac_div(Fraction(1), Fraction(2) * eta)
    lam_r_mu = (mu - x) + eta * (mu - b0) * (mu - b0)
    if not (t_star < mu and lam_r_mu == Fraction(4, 325) and lam_r_mu > Fraction(0)):
        raise ValueError("Theorem 2 Regime 2 vertex witness failed")

    # 3. Theorem 2 Regime 3 derivative check: x=9/10, delta2=119/480, b=311/480
    delta2 = Fraction(119, 480)
    b = mu + delta2
    x3 = Fraction(9, 10)
    eta3 = frac_div(Fraction(1) - x3, (Fraction(1) - b) * (Fraction(1) - b))
    slope_at_1 = Fraction(2) * eta3 * (Fraction(1) - b)
    if not (slope_at_1 == Fraction(96, 169) and slope_at_1 <= Fraction(1)):
        raise ValueError("Theorem 2 Regime 3 slope witness failed")

    # 4. Theorem 3 first branch: mu=1/4, d=3/10, sig2=3/25, beta=1/2 -> CVaR_{1/2} = 1/2
    mu4 = Fraction(1, 4)
    d4 = Fraction(3, 10)
    sig2_4 = Fraction(3, 25)
    check_mmv_params(mu4, d4, sig2_4)
    law4 = [(Fraction(0), Fraction(3, 5)), (Fraction(9, 20), Fraction(3, 11)), (Fraction(1), Fraction(7, 55))]
    verify_law_moments(law4, mu4, d4, sig2_4)
    beta4 = Fraction(1, 2)
    cvar4 = frac_div(stoploss_of_law(law4, Fraction(0)), Fraction(1) - beta4)
    old_formula = mu4 + frac_div(d4, Fraction(2) * (Fraction(1) - beta4))
    new_branch = frac_div(mu4, Fraction(1) - beta4)
    if not (cvar4 == Fraction(1, 2) and cvar4 == new_branch and old_formula == Fraction(11, 20) and new_branch < old_formula):
        raise ValueError("Theorem 3 first-branch witness failed")


def main():
    divs, floats, asserts, evals = self_audit_ast()
    verify_r2a_witness()
    verify_r2b_witness()
    verify_r2c_and_cvar_witness()
    verify_clamped_regime_witness()
    verify_boundary_and_branch_witnesses()
    run_negative_controls()
    sys.stdout.write(
        "ALL_CHECKS_PASSED thm2_lam_mu=4/325 thm2_slope1=96/169 thm3_cvar0=1/2 divs=" + str(divs)
        + " floats=" + str(floats)
        + " asserts=" + str(asserts)
        + " evals=" + str(evals) + "\n"
    )


if __name__ == "__main__":
    main()
