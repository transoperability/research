from fractions import Fraction


def frac_div(a, b):
    return a * Fraction(b.denominator, b.numerator)


def check_unimodal_mad_params(mu, d):
    if not (Fraction(0) < mu < Fraction(1)):
        raise ValueError("Mean out of (0,1)")
    if not (Fraction(0) < d < mu * (Fraction(1) - mu)):
        raise ValueError("Unimodal MAD out of (0, mu*(1-mu))")


def unimodal_mixing_weights(mu, d):
    check_unimodal_mad_params(mu, d)
    one_minus_mu = Fraction(1) - mu
    p0_t = frac_div(d, mu)
    p1_t = frac_div(d, one_minus_mu)
    pmu_t = Fraction(1) - p0_t - p1_t
    if p0_t <= Fraction(0) or p1_t <= Fraction(0) or pmu_t <= Fraction(0):
        raise ValueError("Invalid mixing weights")
    mean_y = p0_t * frac_div(mu, Fraction(2)) + pmu_t * mu + p1_t * frac_div(mu + Fraction(1), Fraction(2))
    mad_y = p0_t * frac_div(mu, Fraction(2)) + p1_t * frac_div(one_minus_mu, Fraction(2))
    if mean_y != mu or mad_y != d:
        raise ValueError("Unimodal extremal law moments mismatch")
    return p0_t, pmu_t, p1_t


def stoploss_unimodal_mad(mu, d, x):
    p0_t, _, _ = unimodal_mixing_weights(mu, d)
    one_minus_mu = Fraction(1) - mu
    if x <= mu:
        diff = mu - x
        return mu - frac_div(d, Fraction(2)) - (Fraction(1) - p0_t) * x + frac_div(p0_t * diff * diff, Fraction(2) * mu)
    one_minus_x = Fraction(1) - x
    return frac_div(d * one_minus_x * one_minus_x, Fraction(2) * one_minus_mu * one_minus_mu)


def stoploss_general_mad(mu, d, x):
    one_minus_mu = Fraction(1) - mu
    if x <= mu:
        p0 = frac_div(d, Fraction(2) * mu)
        return mu - (Fraction(1) - p0) * x
    p1 = frac_div(d, Fraction(2) * one_minus_mu)
    return p1 * (Fraction(1) - x)


def verify_upper_expectile_root(mu, d, tau, x_cand):
    if not (Fraction(1, 2) < tau < Fraction(1)):
        raise ValueError("tau out of (1/2, 1)")
    unimodal_mixing_weights(mu, d)
    if not (mu < x_cand < Fraction(1)):
        raise ValueError("Candidate expectile out of (mu, 1)")
    kappa = frac_div(Fraction(1) - tau, Fraction(2) * tau - Fraction(1))
    lhs = stoploss_unimodal_mad(mu, d, x_cand)
    rhs = kappa * (x_cand - mu)
    if lhs != rhs:
        raise ValueError("Unimodal expectile FOC failed")
    return x_cand


def general_mad_upper_expectile(mu, d, tau):
    p1 = frac_div(d, Fraction(2) * (Fraction(1) - mu))
    kappa = frac_div(Fraction(1) - tau, Fraction(2) * tau - Fraction(1))
    return frac_div(p1 + kappa * mu, p1 + kappa)


def unimodal_mad_cvar(mu, d, beta):
    if not (Fraction(0) < beta < Fraction(1)):
        raise ValueError("beta out of (0,1)")
    p0_t, _, p1_t = unimodal_mixing_weights(mu, d)
    one_minus_mu = Fraction(1) - mu
    one_minus_beta = Fraction(1) - beta
    if beta < p0_t:
        x_star = frac_div(beta * mu, p0_t)
        phi = stoploss_unimodal_mad(mu, d, x_star)
        return x_star + frac_div(phi, one_minus_beta)
    if beta <= Fraction(1) - p1_t:
        return mu + frac_div(d, Fraction(2) * one_minus_beta)
    x_star = Fraction(1) - frac_div(one_minus_mu * one_minus_mu * one_minus_beta, d)
    phi = stoploss_unimodal_mad(mu, d, x_star)
    return x_star + frac_div(phi, one_minus_beta)


def general_mad_cvar(mu, d, beta):
    one_minus_mu = Fraction(1) - mu
    p0 = frac_div(d, Fraction(2) * mu)
    p1 = frac_div(d, Fraction(2) * one_minus_mu)
    one_minus_beta = Fraction(1) - beta
    if beta < p0:
        return frac_div(mu, one_minus_beta)
    if beta <= Fraction(1) - p1:
        return mu + frac_div(d, Fraction(2) * one_minus_beta)
    return Fraction(1)


def main():
    mu = Fraction(1, 2)
    d = Fraction(3, 16)

    # 1. Stop-loss shrinkage factor (1-x)/(1-mu) at x = 3/4
    x_test = Fraction(3, 4)
    phi_uni = stoploss_unimodal_mad(mu, d, x_test)
    phi_gen = stoploss_general_mad(mu, d, x_test)
    if phi_uni != Fraction(3, 128) or phi_gen != Fraction(3, 64):
        raise ValueError("Stop-loss value mismatch")
    if phi_uni != phi_gen * frac_div(Fraction(1) - x_test, Fraction(1) - mu):
        raise ValueError("Shrinkage factor mismatch")

    # 2. Exact rational expectile witness & unimodality gap at tau = 35/38
    tau = Fraction(35, 38)
    emax_uni = verify_upper_expectile_root(mu, d, tau, Fraction(3, 4))
    emax_gen = general_mad_upper_expectile(mu, d, tau)
    expectile_gap = emax_gen - emax_uni
    if emax_gen != Fraction(5, 6) or expectile_gap != Fraction(1, 12):
        raise ValueError("Expectile unimodality gap mismatch")

    # 3. Reflection duality for lower expectile at tau_low = 3/38
    tau_low = Fraction(1) - tau
    emax_refl = verify_upper_expectile_root(Fraction(1) - mu, d, Fraction(1) - tau_low, Fraction(3, 4))
    emin_uni = Fraction(1) - emax_refl
    if emin_uni != Fraction(1, 4):
        raise ValueError("Lower expectile reflection mismatch")
    # Check lower expectile FOC directly on Y*: (1 - tau_low)*E[(emin - Y*)_+] = tau_low*E[(Y* - emin)_+]
    # Since E[(emin - Y*)_+] = E[(Y* - emin)_+] + emin - mu:
    excess_low = stoploss_unimodal_mad(mu, d, emin_uni)
    shortfall_low = excess_low + emin_uni - mu
    if (Fraction(1) - tau_low) * shortfall_low != tau_low * excess_low:
        raise ValueError("Lower expectile direct FOC failed")

    # 4. Three-regime CVaR & unimodality gaps
    c1_uni = unimodal_mad_cvar(mu, d, Fraction(1, 4))
    c1_gen = general_mad_cvar(mu, d, Fraction(1, 4))
    c2_uni = unimodal_mad_cvar(mu, d, Fraction(1, 2))
    c2_gen = general_mad_cvar(mu, d, Fraction(1, 2))
    c3_uni = unimodal_mad_cvar(mu, d, Fraction(13, 16))
    c3_gen = general_mad_cvar(mu, d, Fraction(13, 16))

    if c1_uni != Fraction(11, 18) or c1_gen != Fraction(5, 8) or c1_gen - c1_uni != Fraction(1, 72):
        raise ValueError("Regime 1 CVaR mismatch")
    if c2_uni != Fraction(11, 16) or c2_gen != Fraction(11, 16) or c2_gen - c2_uni != Fraction(0):
        raise ValueError("Regime 2 CVaR mismatch")
    if c3_uni != Fraction(7, 8) or c3_gen != Fraction(1) or c3_gen - c3_uni != Fraction(1, 8):
        raise ValueError("Regime 3 CVaR mismatch")

    # 5. Negative controls (3 distinct checks)
    neg_ok = 0
    try:
        unimodal_mixing_weights(Fraction(1, 2), Fraction(1, 4))
    except ValueError:
        neg_ok += 1
    try:
        verify_upper_expectile_root(Fraction(1, 2), Fraction(3, 16), Fraction(1, 2), Fraction(3, 4))
    except ValueError:
        neg_ok += 1
    try:
        unimodal_mixing_weights(Fraction(1), Fraction(1, 10))
    except ValueError:
        neg_ok += 1
    if neg_ok != 3:
        raise ValueError("Negative controls failed")

    print(
        f"UNIMODAL_MAD_PASS phi_uni={phi_uni} emax_uni={emax_uni} emax_gap={expectile_gap} "
        f"emin_uni={emin_uni} cvar1={c1_uni} cvar2={c2_uni} cvar3={c3_uni} neg_ctrl={neg_ok}/3"
    )


if __name__ == "__main__":
    main()
