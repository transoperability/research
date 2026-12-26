from fractions import Fraction


def require(condition, label):
    if not condition:
        raise ValueError("Verification failed: " + str(label))


def moment(law, k):
    return sum(w * (x ** k) for x, w in law)


def rat_div(num, den):
    return num * Fraction(den.denominator, den.numerator)


def upper_tail(law, tail):
    mass = tail
    value = Fraction(0, 1)
    for x, p in sorted(law, reverse=True):
        accepted = min(mass, p)
        value += accepted * x
        mass -= accepted
    return rat_div(value, tail)


def threshold_objective(law, tail, c):
    excess = sum(p * max(Fraction(0, 1), x - c) for x, p in law)
    return c + rat_div(excess, tail)


def threshold_value(law, tail):
    return min(threshold_objective(law, tail, c) for c, _ in law)


def regime_thresholds(mu, sigma2):
    mu2 = mu * mu
    one_m_mu = Fraction(1, 1) - mu
    omm2 = one_m_mu * one_m_mu
    beta_minus = rat_div(sigma2, mu2 + sigma2)
    beta_star = one_m_mu
    beta_plus = rat_div(omm2, omm2 + sigma2)
    return beta_minus, beta_star, beta_plus


def lower_envelope_witness(mu, sigma2, beta):
    one_m_mu = Fraction(1, 1) - mu
    tail = Fraction(1, 1) - beta
    if beta <= one_m_mu:
        x1 = mu - rat_div(sigma2, one_m_mu)
        p1 = rat_div(one_m_mu * one_m_mu, one_m_mu * one_m_mu + sigma2)
        law = [(x1, p1), (Fraction(1, 1), Fraction(1, 1) - p1)]
        val = mu + rat_div(sigma2, one_m_mu) * rat_div(beta, tail)
        return 1, law, val
    x2 = mu + rat_div(sigma2, mu)
    p2 = rat_div(mu * mu, mu * mu + sigma2)
    law = [(Fraction(0, 1), Fraction(1, 1) - p2), (x2, p2)]
    val = mu + rat_div(sigma2, mu)
    return 2, law, val


def upper_envelope_exact(mu, sigma2, beta, r_rat=None):
    b_minus, _, b_plus = regime_thresholds(mu, sigma2)
    tail = Fraction(1, 1) - beta
    if beta <= b_minus:
        return 1, rat_div(mu, tail)
    if beta >= b_plus:
        return 3, Fraction(1, 1)
    require(r_rat is not None, "r_rat required in interior upper regime")
    require(r_rat * r_rat == sigma2 * rat_div(beta, tail), "r_rat^2 exactness")
    return 2, mu + r_rat


def spread_formula(mu, sigma2, beta, r_rat=None):
    b_minus, b_star, b_plus = regime_thresholds(mu, sigma2)
    tail = Fraction(1, 1) - beta
    one_m_mu = Fraction(1, 1) - mu
    gap = mu * one_m_mu - sigma2
    if beta <= b_minus:
        return 1, rat_div(beta, tail) * rat_div(gap, one_m_mu)
    if beta <= b_star:
        require(r_rat is not None, "r_rat required in spread regime 2")
        require(r_rat * r_rat == sigma2 * rat_div(beta, tail), "r_rat^2 exactness")
        return 2, r_rat - rat_div(sigma2, one_m_mu) * rat_div(beta, tail)
    if beta <= b_plus:
        require(r_rat is not None, "r_rat required in spread regime 3")
        require(r_rat * r_rat == sigma2 * rat_div(beta, tail), "r_rat^2 exactness")
        return 3, r_rat - rat_div(sigma2, mu)
    return 4, rat_div(gap, mu)


def check_witness_moments(law, mu, sigma2):
    require(sum(w for _, w in law) == Fraction(1, 1), "total mass 1")
    require(all(Fraction(0, 1) <= x <= Fraction(1, 1) for x, _ in law), "support in [0,1]")
    require(moment(law, 1) == mu, "mean mu")
    require(moment([(x - mu, w) for x, w in law], 2) == sigma2, "variance sigma2")


def main():
    mu = Fraction(1, 4)
    sigma2 = Fraction(1, 8)
    b_minus, b_star, b_plus = regime_thresholds(mu, sigma2)
    require(b_minus == Fraction(2, 3), "beta_minus == 2/3")
    require(b_star == Fraction(3, 4), "beta_star == 3/4")
    require(b_plus == Fraction(9, 11), "beta_plus == 9/11")
    require(b_minus < b_star < b_plus, "strict threshold ordering")

    # 1. Exact lower-envelope & four-regime spread checks across 7 rational confidence levels
    cases = [
        (Fraction(1, 2), None, 1, 1, Fraction(5, 12), Fraction(1, 12)),
        (Fraction(2, 3), Fraction(1, 2), 1, 1, Fraction(7, 12), Fraction(1, 6)),
        (Fraction(72, 97), Fraction(3, 5), 1, 2, Fraction(73, 100), Fraction(3, 25)),
        (Fraction(3, 4), None, 1, 2, Fraction(3, 4), None),
        (Fraction(25, 33), Fraction(5, 8), 2, 3, Fraction(3, 4), Fraction(1, 8)),
        (Fraction(9, 11), Fraction(3, 4), 2, 3, Fraction(3, 4), Fraction(1, 4)),
        (Fraction(7, 8), None, 2, 4, Fraction(3, 4), Fraction(1, 4)),
    ]

    lower_checks = 0
    spread_checks = 0
    for beta, r_rat, exp_low_reg, exp_sp_reg, exp_low_val, exp_sp_val in cases:
        tail = Fraction(1, 1) - beta
        l_reg, wlaw, l_val = lower_envelope_witness(mu, sigma2, beta)
        require(l_reg == exp_low_reg, f"lower regime at beta={beta}")
        require(l_val == exp_low_val, f"lower value at beta={beta}")
        check_witness_moments(wlaw, mu, sigma2)
        require(upper_tail(wlaw, tail) == exp_low_val, f"upper_tail attainment at beta={beta}")
        require(threshold_value(wlaw, tail) == exp_low_val, f"threshold_value attainment at beta={beta}")
        lower_checks += 1

        if exp_sp_val is not None:
            _, u_val = upper_envelope_exact(mu, sigma2, beta, r_rat)
            s_reg, s_val = spread_formula(mu, sigma2, beta, r_rat)
            require(s_reg == exp_sp_reg, f"spread regime at beta={beta}")
            require(s_val == exp_sp_val, f"spread value at beta={beta}")
            require(u_val - l_val == s_val, f"spread identity at beta={beta}")
            spread_checks += 1

    # 2. Additional parameter pair (mu=1/3, sigma2=1/9): beta_minus=1/2, beta_star=2/3, beta_plus=4/5
    mu2 = Fraction(1, 3)
    s2_2 = Fraction(1, 9)
    bm2, bs2, bp2 = regime_thresholds(mu2, s2_2)
    require(bm2 == Fraction(1, 2) and bs2 == Fraction(2, 3) and bp2 == Fraction(4, 5), "second pair thresholds")
    extra_cases = [
        (Fraction(1, 3), None, Fraction(5, 12), Fraction(1, 12)),
        (Fraction(1, 2), Fraction(1, 3), Fraction(1, 2), Fraction(1, 6)),
        (Fraction(4, 5), Fraction(2, 3), Fraction(2, 3), Fraction(1, 3)),
    ]
    for beta, r_rat, exp_low, exp_sp in extra_cases:
        tail = Fraction(1, 1) - beta
        _, wlaw, l_val = lower_envelope_witness(mu2, s2_2, beta)
        require(l_val == exp_low, f"extra lower at beta={beta}")
        check_witness_moments(wlaw, mu2, s2_2)
        require(upper_tail(wlaw, tail) == exp_low, f"extra upper_tail at beta={beta}")
        _, u_val = upper_envelope_exact(mu2, s2_2, beta, r_rat)
        _, s_val = spread_formula(mu2, s2_2, beta, r_rat)
        require(s_val == exp_sp and u_val - l_val == s_val, f"extra spread at beta={beta}")
        lower_checks += 1
        spread_checks += 1

    # 3. Positive controls: three-point admissible laws on {0, c, 1} lie >= lower envelope and <= upper envelope
    pos_controls = 0
    c_mid = Fraction(1, 2)
    # Solve p0 + pc + p1 = 1, pc*(1/2) + p1 = 1/4, pc*(1/4) + p1 = 3/16
    p1_3pt = rat_div(mu * mu + sigma2 - c_mid * mu, Fraction(1, 1) - c_mid)
    pc_3pt = rat_div(mu * (Fraction(1, 1) - mu) - sigma2, c_mid * (Fraction(1, 1) - c_mid))
    p0_3pt = Fraction(1, 1) - pc_3pt - p1_3pt
    law_3pt = [(Fraction(0, 1), p0_3pt), (c_mid, pc_3pt), (Fraction(1, 1), p1_3pt)]
    check_witness_moments(law_3pt, mu, sigma2)
    for beta, r_rat, _, _, exp_low_val, _ in cases:
        if beta == Fraction(3, 4):
            continue
        tail = Fraction(1, 1) - beta
        cvar_3pt = upper_tail(law_3pt, tail)
        _, u_val = upper_envelope_exact(mu, sigma2, beta, r_rat)
        require(exp_low_val <= cvar_3pt <= u_val, f"3pt bracket at beta={beta}")
        pos_controls += 1

    # 4. Bernoulli endpoint collapse: sigma2 = mu(1-mu) => spread = 0
    mu_b = Fraction(1, 4)
    s2_b = Fraction(3, 16)
    bm_b, bs_b, bp_b = regime_thresholds(mu_b, s2_b)
    require(bm_b == bs_b == bp_b == Fraction(3, 4), "Bernoulli collapse thresholds")
    for beta in (Fraction(1, 2), Fraction(3, 4), Fraction(7, 8)):
        _, s_val = spread_formula(mu_b, s2_b, beta)
        require(s_val == Fraction(0, 1), f"Bernoulli zero spread at beta={beta}")
        pos_controls += 1

    # 5. Negative controls:
    # (a) Unbounded lower infimum mu = 1/4 strictly below bounded lower envelope
    _, _, low_half = lower_envelope_witness(mu, sigma2, Fraction(1, 2))
    require(mu < low_half, "unbounded infimum strictly below bounded lower envelope")
    # (b) Two-point witness on {x1, 1} is suboptimal in Regime 2 (beta = 25/33 > 3/4)
    _, y_plus, _ = lower_envelope_witness(mu, sigma2, Fraction(1, 2))
    _, _, low_reg2 = lower_envelope_witness(mu, sigma2, Fraction(25, 33))
    require(upper_tail(y_plus, Fraction(8, 33)) > low_reg2, "Y_+^* strictly suboptimal for beta > 1-mu")
    # (c) Two-point witness on {0, x2} is suboptimal in Regime 1 (beta = 1/2 < 3/4)
    _, y_minus, _ = lower_envelope_witness(mu, sigma2, Fraction(7, 8))
    require(upper_tail(y_minus, Fraction(1, 2)) > low_half, "Y_-^* strictly suboptimal for beta < 1-mu")

    print(
        f"RELEASE_REPLAY_PASS lower={lower_checks} spread={spread_checks} "
        f"pos_ctrl={pos_controls} neg_ctrl=3"
    )


if __name__ == "__main__":
    main()
