import sys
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


def check_symmetric_law(law, sigma2):
    require(sum(w for _, w in law) == Fraction(1, 1), "total mass 1")
    require(all(Fraction(0, 1) <= x <= Fraction(1, 1) for x, _ in law), "support in [0,1]")
    require(moment(law, 1) == Fraction(1, 2), "mean 1/2")
    half = Fraction(1, 2)
    require(moment([(x - half, w) for x, w in law], 2) == sigma2, "variance sigma2")
    # Symmetry around 1/2: aggregate masses at x and 1-x must match
    masses = {}
    for x, w in law:
        masses[x] = masses.get(x, Fraction(0, 1)) + w
    for x, w in masses.items():
        require(masses.get(Fraction(1, 1) - x, Fraction(0, 1)) == w, f"symmetry at {x}")


def sym_upper_witness(sigma2, beta, s_rat=None, m_rat=None):
    # Returns (regime, witness_law, upper_cvar)
    half = Fraction(1, 2)
    tail = Fraction(1, 1) - beta
    b1 = 2 * sigma2
    b2 = Fraction(1, 1) - 2 * sigma2
    if beta <= b1:
        if beta == half:
            # Forces sigma2 == 1/4: Bernoulli law on {0, 1} with mass 1/2 each
            law = [(Fraction(0, 1), half), (Fraction(1, 1), half)]
        elif beta == b1:
            law = [
                (Fraction(0, 1), beta),
                (half, Fraction(1, 1) - 2 * beta),
                (Fraction(1, 1), beta),
            ]
        else:
            # Four-point symmetric law {0, 1/2 - m, 1/2 + m, 1} with P(0)=P(1)=beta
            # and (1 - 2*beta) * m^2 = sigma2 - beta/2
            require(m_rat is not None, "m_rat required in regime 1")
            require(m_rat * m_rat * (Fraction(1, 1) - 2 * beta) == sigma2 - rat_div(beta, Fraction(2, 1)), "m_rat^2 exactness")
            w_mid = half - beta
            law = [
                (Fraction(0, 1), beta),
                (half - m_rat, w_mid),
                (half + m_rat, w_mid),
                (Fraction(1, 1), beta),
            ]
        return 1, law, rat_div(half, tail)
    if beta <= half:
        # Three-point symmetric law {1/2 - s, 1/2, 1/2 + s} with P(1/2 +/- s) = beta each
        # and 2 * beta * s^2 = sigma2
        require(s_rat is not None, "s_rat required in regime 2")
        require(2 * beta * s_rat * s_rat == sigma2, "s_rat^2 exactness in regime 2")
        law = [
            (half - s_rat, beta),
            (half, Fraction(1, 1) - 2 * beta),
            (half + s_rat, beta),
        ]
        return 2, law, half + rat_div(beta * s_rat, tail)
    if beta <= b2:
        # Three-point symmetric law {1/2 - s, 1/2, 1/2 + s} with P(1/2 +/- s) = 1 - beta each
        # and 2 * (1 - beta) * s^2 = sigma2
        require(s_rat is not None, "s_rat required in regime 3")
        require(2 * tail * s_rat * s_rat == sigma2, "s_rat^2 exactness in regime 3")
        law = [
            (half - s_rat, tail),
            (half, Fraction(1, 1) - 2 * tail),
            (half + s_rat, tail),
        ]
        return 3, law, half + s_rat
    # Regime 4: {0, 1/2, 1} with P(0) = P(1) = 2*sigma2 each
    p_end = 2 * sigma2
    law = [
        (Fraction(0, 1), p_end),
        (half, Fraction(1, 1) - 2 * p_end),
        (Fraction(1, 1), p_end),
    ]
    return 4, law, Fraction(1, 1)


def sym_lower_witness(sigma, beta):
    sigma2 = sigma * sigma
    half = Fraction(1, 2)
    tail = Fraction(1, 1) - beta
    if beta <= sigma:
        law = [(half - sigma, half), (half + sigma, half)]
        return 1, law, half + rat_div(sigma * beta, tail)
    if beta <= Fraction(1, 1) - sigma:
        p_end = 2 * sigma2
        law = [(Fraction(0, 1), p_end), (half, Fraction(1, 1) - 2 * p_end), (Fraction(1, 1), p_end)]
        return 2, law, half + rat_div(sigma2, tail)
    law = [(half - sigma, half), (half + sigma, half)]
    return 3, law, half + sigma


def asym_envelopes_half(sigma2, beta, r_rat=None):
    # Asymmetric envelopes at mu = 1/2 for comparison
    half = Fraction(1, 2)
    tail = Fraction(1, 1) - beta
    b_minus = rat_div(sigma2, Fraction(1, 4) + sigma2)
    b_plus = rat_div(Fraction(1, 4), Fraction(1, 4) + sigma2)
    if beta <= b_minus:
        u_asym = rat_div(half, tail)
    elif beta >= b_plus:
        u_asym = Fraction(1, 1)
    else:
        require(r_rat is not None, "r_rat required for asymmetric upper")
        require(r_rat * r_rat == sigma2 * rat_div(beta, tail), "r_rat^2 exactness")
        u_asym = half + r_rat
    if beta <= half:
        l_asym = half + 2 * sigma2 * rat_div(beta, tail)
    else:
        l_asym = half + 2 * sigma2
    return u_asym, l_asym


def main(argv):
    if len(argv) != 1:
        sys.stderr.write("Usage: python3 verification/verify_release.py\n")
        return 2

    # Primary example: sigma = 1/4, sigma2 = 1/16 on [0,1] symmetric around 1/2
    # Symmetric upper thresholds: 2*sigma2 = 1/8, 1/2, 1 - 2*sigma2 = 7/8
    # Symmetric lower thresholds: sigma = 1/4, 1 - sigma = 3/4
    sigma = Fraction(1, 4)
    sigma2 = sigma * sigma

    upper_cases = [
        (Fraction(1, 10), None, Fraction(1, 8), 1, Fraction(5, 9)),
        (Fraction(1, 8), None, Fraction(0, 1), 1, Fraction(4, 7)),
        (Fraction(9, 32), Fraction(1, 3), None, 2, Fraction(29, 46)),
        (Fraction(1, 2), Fraction(1, 4), None, 2, Fraction(3, 4)),
        (Fraction(23, 32), Fraction(1, 3), None, 3, Fraction(5, 6)),
        (Fraction(7, 8), Fraction(1, 2), None, 3, Fraction(1, 1)),
        (Fraction(15, 16), None, None, 4, Fraction(1, 1)),
    ]

    upper_checks = 0
    for beta, s_rat, m_rat, exp_reg, exp_val in upper_cases:
        tail = Fraction(1, 1) - beta
        reg, wlaw, u_val = sym_upper_witness(sigma2, beta, s_rat, m_rat)
        require(reg == exp_reg, f"sym upper regime at beta={beta}")
        require(u_val == exp_val, f"sym upper val at beta={beta}")
        check_symmetric_law(wlaw, sigma2)
        require(upper_tail(wlaw, tail) == exp_val, f"sym upper attainment at beta={beta}")
        upper_checks += 1

    lower_cases = [
        (Fraction(1, 8), 1, Fraction(15, 28)),
        (Fraction(1, 4), 1, Fraction(7, 12)),
        (Fraction(3, 8), 2, Fraction(3, 5)),
        (Fraction(1, 2), 2, Fraction(5, 8)),
        (Fraction(5, 8), 2, Fraction(2, 3)),
        (Fraction(3, 4), 2, Fraction(3, 4)),
        (Fraction(7, 8), 3, Fraction(3, 4)),
    ]

    lower_checks = 0
    for beta, exp_reg, exp_val in lower_cases:
        tail = Fraction(1, 1) - beta
        reg, wlaw, l_val = sym_lower_witness(sigma, beta)
        require(reg == exp_reg, f"sym lower regime at beta={beta}")
        require(l_val == exp_val, f"sym lower val at beta={beta}")
        check_symmetric_law(wlaw, sigma2)
        require(upper_tail(wlaw, tail) == exp_val, f"sym lower attainment at beta={beta}")
        lower_checks += 1

    # Positive controls:
    # 1. Symmetric four-point law {1/6, 1/3, 2/3, 5/6} with masses (5/24, 7/24, 7/24, 5/24)
    p_ctrl = Fraction(5, 24)
    w_ctrl_mid = Fraction(1, 2) - p_ctrl
    law_ctrl = [
        (Fraction(1, 6), p_ctrl),
        (Fraction(1, 3), w_ctrl_mid),
        (Fraction(2, 3), w_ctrl_mid),
        (Fraction(5, 6), p_ctrl),
    ]
    check_symmetric_law(law_ctrl, sigma2)

    pos_controls = 0
    for beta, s_rat, m_rat, _, exp_u in upper_cases:
        tail = Fraction(1, 1) - beta
        _, _, l_val = sym_lower_witness(sigma, beta)
        c_val = upper_tail(law_ctrl, tail)
        require(l_val <= c_val <= exp_u, f"4-pt control bracket at beta={beta}")
        pos_controls += 1

    # 2. Bernoulli collapse at sigma = 1/2 (sigma2 = 1/4)
    sigma_b = Fraction(1, 2)
    s2_b = Fraction(1, 4)
    for beta in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        tail = Fraction(1, 1) - beta
        _, uwlaw, ub = sym_upper_witness(s2_b, beta, Fraction(1, 2), Fraction(1, 2))
        _, lwlaw, lb = sym_lower_witness(sigma_b, beta)
        check_symmetric_law(uwlaw, s2_b)
        check_symmetric_law(lwlaw, s2_b)
        bern = min(Fraction(1, 1), rat_div(Fraction(1, 2), tail))
        require(ub == lb == bern, f"Bernoulli collapse at beta={beta}")
        pos_controls += 1

    # Negative controls:
    # 1. Asymmetric upper envelope strictly exceeds symmetric upper envelope at beta = 4/5
    u_asym_45, _ = asym_envelopes_half(sigma2, Fraction(4, 5), Fraction(1, 2))
    require(u_asym_45 == Fraction(1, 1) and rat_div(sigma2, 2 * Fraction(1, 5)) < Fraction(1, 4), "asym > sym upper at beta=4/5")

    # 2. Asymmetric lower envelope strictly below symmetric lower envelope at beta = 4/5
    _, l_asym_45 = asym_envelopes_half(sigma2, Fraction(4, 5), Fraction(1, 2))
    _, _, l_sym_45 = sym_lower_witness(sigma, Fraction(4, 5))
    require(l_asym_45 < l_sym_45, "asym < sym lower at beta=4/5")

    # 3. Asymmetric 2-point lower witness Y_+^* = {(3/8, 4/5), (1, 1/5)} MUST be rejected by check_symmetric_law
    asym_witness = [(Fraction(3, 8), Fraction(4, 5)), (Fraction(1, 1), Fraction(1, 5))]
    rejected = False
    try:
        check_symmetric_law(asym_witness, sigma2)
    except ValueError:
        rejected = True
    require(rejected, "asymmetric witness rejected by check_symmetric_law")

    print(
        f"RELEASE_REPLAY_PASS sym_upper={upper_checks} sym_lower={lower_checks} "
        f"pos_ctrl={pos_controls} neg_ctrl=3"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
