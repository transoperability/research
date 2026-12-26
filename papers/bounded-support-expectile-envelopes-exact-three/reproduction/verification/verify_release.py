from fractions import Fraction


def int_isqrt(n):
    if n < 0:
        raise ValueError("Negative argument to int_isqrt")
    if n < 2:
        return n
    x = n
    y = divmod(x + 1, 2)[0]
    while y < x:
        x = y
        y = divmod(x + divmod(n, x)[0], 2)[0]
    return x


def exact_sqrt_rational(q):
    if q.numerator < 0:
        raise ValueError("Negative argument to exact_sqrt_rational")
    rn = int_isqrt(q.numerator)
    rd = int_isqrt(q.denominator)
    if rn * rn != q.numerator or rd * rd != q.denominator:
        raise ValueError("Non-square rational")
    return Fraction(rn, rd)


def check_law(support, probs, mu, s2):
    if len(support) != len(probs):
        raise ValueError("Support/prob length mismatch")
    if sum(probs) != Fraction(1):
        raise ValueError("Probabilities do not sum to 1")
    for p, x in zip(probs, support):
        if p < Fraction(0) or x < Fraction(0) or x > Fraction(1):
            raise ValueError("Invalid probability or support outside [0,1]")
    mean = sum(p * x for p, x in zip(probs, support))
    if mean != mu:
        raise ValueError("Mean mismatch")
    var = sum(p * (x - mu) * (x - mu) for p, x in zip(probs, support))
    if var != s2:
        raise ValueError("Variance mismatch")


def stoploss_expectation(support, probs, x):
    return sum(p * (y - x if y > x else Fraction(0)) for p, y in zip(probs, support))


def verify_upper_expectile(mu, s2, tau):
    if not (Fraction(0) < mu < Fraction(1)):
        raise ValueError("Mean out of (0,1)")
    if not (Fraction(0) < s2 < mu * (Fraction(1) - mu)):
        raise ValueError("Variance out of (0, mu(1-mu))")
    if not (Fraction(1, 2) < tau < Fraction(1)):
        raise ValueError("tau out of (1/2, 1)")

    two_tau_minus_one = Fraction(2) * tau - Fraction(1)
    kappa = (Fraction(1) - tau) * Fraction(two_tau_minus_one.denominator, two_tau_minus_one.numerator)

    two_mu = Fraction(2) * mu
    x_minus = (mu * mu + s2) * Fraction(two_mu.denominator, two_mu.numerator)

    one_minus_mu = Fraction(1) - mu
    two_omm = Fraction(2) * one_minus_mu
    x_plus = Fraction(1) - (one_minus_mu * one_minus_mu + s2) * Fraction(two_omm.denominator, two_omm.numerator)

    denom_p1 = one_minus_mu * one_minus_mu + s2
    p1 = s2 * Fraction(denom_p1.denominator, denom_p1.numerator)

    phi_minus = mu * Fraction(1, 2)
    phi_plus = p1 * (Fraction(1) - x_plus)

    if s2 > mu * mu and kappa * (x_minus - mu) >= phi_minus:
        regime = "LEFT"
        denom_pb = mu * mu + s2
        pb = (mu * mu) * Fraction(denom_pb.denominator, denom_pb.numerator)
        p0 = s2 * Fraction(denom_pb.denominator, denom_pb.numerator)
        b = (mu * mu + s2) * Fraction(mu.denominator, mu.numerator)
        denom_e = kappa + pb
        emax = mu * (kappa + Fraction(1)) * Fraction(denom_e.denominator, denom_e.numerator)
        support = [Fraction(0), b]
        probs = [p0, pb]
    elif s2 >= one_minus_mu * one_minus_mu or kappa * (x_plus - mu) <= phi_plus:
        regime = "RIGHT"
        denom_e = p1 + kappa
        emax = (p1 + kappa * mu) * Fraction(denom_e.denominator, denom_e.numerator)
        pa = (one_minus_mu * one_minus_mu) * Fraction(denom_p1.denominator, denom_p1.numerator)
        a = mu - s2 * Fraction(one_minus_mu.denominator, one_minus_mu.numerator)
        support = [a, Fraction(1)]
        probs = [pa, p1]
    else:
        regime = "SCARF"
        sigma = exact_sqrt_rational(s2)
        sqrt_tp = exact_sqrt_rational(tau * (Fraction(1) - tau))
        two_sqrt_tp = Fraction(2) * sqrt_tp
        emax = mu + sigma * two_tau_minus_one * Fraction(two_sqrt_tp.denominator, two_sqrt_tp.numerator)
        a = mu - sigma * sqrt_tp * Fraction(tau.denominator, tau.numerator)
        one_minus_tau = Fraction(1) - tau
        b = mu + sigma * sqrt_tp * Fraction(one_minus_tau.denominator, one_minus_tau.numerator)
        support = [a, b]
        probs = [tau, one_minus_tau]

    check_law(support, probs, mu, s2)
    sl = stoploss_expectation(support, probs, emax)
    if sl != kappa * (emax - mu):
        raise ValueError("Expectile first-order condition failed")
    return regime, emax, support, probs


def main():
    # 1. Three-regime witnesses
    r_left, e_left, sup_l, pr_l = verify_upper_expectile(Fraction(1, 5), Fraction(2, 25), Fraction(11, 20))
    if r_left != "LEFT" or e_left != Fraction(33, 145):
        raise ValueError("LEFT regime mismatch")

    r_scarf, e_scarf, sup_s, pr_s = verify_upper_expectile(Fraction(1, 2), Fraction(1, 25), Fraction(4, 5))
    if r_scarf != "SCARF" or e_scarf != Fraction(13, 20):
        raise ValueError("SCARF regime mismatch")

    r_right, e_right, sup_r, pr_r = verify_upper_expectile(Fraction(4, 5), Fraction(2, 25), Fraction(4, 5))
    if r_right != "RIGHT" or e_right != Fraction(14, 15):
        raise ValueError("RIGHT regime mismatch")

    # 2. Reflection duality for E_min(tau; mu, s2) = 1 - E_max(1-tau; 1-mu, s2)
    tau_min = Fraction(1, 5)
    mu_min = Fraction(1, 5)
    s2_min = Fraction(2, 25)
    _, e_refl_upper, sup_ru, pr_ru = verify_upper_expectile(Fraction(1) - mu_min, s2_min, Fraction(1) - tau_min)
    e_min = Fraction(1) - e_refl_upper
    if e_min != Fraction(1, 15):
        raise ValueError("Reflection E_min mismatch")
    sup_min = [Fraction(1) - y for y in sup_ru]
    check_law(sup_min, pr_ru, mu_min, s2_min)
    shortfall = sum(p * (e_min - y if y < e_min else Fraction(0)) for p, y in zip(pr_ru, sup_min))
    excess = stoploss_expectation(sup_min, pr_ru, e_min)
    if (Fraction(1) - tau_min) * shortfall != tau_min * excess:
        raise ValueError("Lower expectile FOC failed")

    # 3. Symmetric envelope and Symmetry Gap
    mu_sym = Fraction(1, 2)
    s2_sym = Fraction(1, 16)
    tau_sym = Fraction(11, 12)
    _, e_gen_sym, _, _ = verify_upper_expectile(mu_sym, s2_sym, tau_sym)
    kappa_sym = Fraction(1, 10)
    denom_sym = kappa_sym + Fraction(2) * s2_sym
    e_sym = Fraction(1, 2) + s2_sym * Fraction(denom_sym.denominator, denom_sym.numerator)
    if e_gen_sym != Fraction(5, 6) or e_sym != Fraction(7, 9):
        raise ValueError("Symmetric gap expectile mismatch")
    sym_law_sup = [Fraction(0), Fraction(1, 2), Fraction(1)]
    sym_law_pr = [Fraction(2) * s2_sym, Fraction(1) - Fraction(4) * s2_sym, Fraction(2) * s2_sym]
    check_law(sym_law_sup, sym_law_pr, mu_sym, s2_sym)
    if stoploss_expectation(sym_law_sup, sym_law_pr, e_sym) != kappa_sym * (e_sym - mu_sym):
        raise ValueError("Symmetric witness FOC failed")
    delta_e_sym = e_gen_sym - e_sym
    if delta_e_sym != Fraction(1, 18):
        raise ValueError("Delta_E^sym mismatch")

    phi_gen_34 = stoploss_expectation([Fraction(3, 8), Fraction(1)], [Fraction(4, 5), Fraction(1, 5)], Fraction(3, 4))
    phi_sym_34 = stoploss_expectation([Fraction(0), Fraction(1, 2), Fraction(1)], [Fraction(1, 8), Fraction(3, 4), Fraction(1, 8)], Fraction(3, 4))
    if phi_gen_34 != Fraction(1, 20) or phi_sym_34 != Fraction(1, 32):
        raise ValueError("Stop-loss symmetry gap mismatch")

    # 4. Unimodality Gap vs fixed-mode unimodal bound (m0=1/4, mu=2/5, s2=39/800, tau=1273/1328 -> E_max^uni = 3/4)
    mu_uni = Fraction(2, 5)
    s2_uni = Fraction(39, 800)
    omm_uni = Fraction(1) - mu_uni
    a_uni = mu_uni - s2_uni * Fraction(omm_uni.denominator, omm_uni.numerator)
    if a_uni != Fraction(51, 160):
        raise ValueError("Unimodality witness support atom mismatch")
    check_law([a_uni, Fraction(1)], [Fraction(96, 109), Fraction(13, 109)], mu_uni, s2_uni)
    _, e_gen_uni, _, _ = verify_upper_expectile(mu_uni, s2_uni, Fraction(1273, 1328))
    e_uni_fixed_mode = Fraction(3, 4)
    delta_e_uni = e_gen_uni - e_uni_fixed_mode
    if e_gen_uni != Fraction(18232, 21829) or delta_e_uni != Fraction(7441, 87316):
        raise ValueError("Unimodality gap mismatch")

    # 5. Negative controls (3 distinct functional checks)
    neg_ok = 0
    # Control 1: Infeasible variance s2 > mu(1-mu)
    try:
        verify_upper_expectile(Fraction(1, 2), Fraction(3, 10), Fraction(4, 5))
    except ValueError:
        neg_ok += 1
    # Control 2: Support outside [0, 1] rejected by check_law
    try:
        check_law([Fraction(14, 25), Fraction(29, 25)], [Fraction(4, 5), Fraction(1, 5)], Fraction(4, 5), Fraction(2, 25))
    except ValueError:
        neg_ok += 1
    # Control 3: Non-square rational rejected by exact_sqrt_rational
    try:
        exact_sqrt_rational(Fraction(2))
    except ValueError:
        neg_ok += 1

    if neg_ok != 3:
        raise ValueError("Negative controls failed")

    print(
        f"BOUNDED_EXPECTILE_PASS left={e_left} scarf={e_scarf} right={e_right} "
        f"emin_refl={e_min} sym_gap={delta_e_sym} uni_gap={delta_e_uni} neg_ctrl={neg_ok}/3"
    )


if __name__ == "__main__":
    main()
