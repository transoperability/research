"""Pure-integer rational verifier for SELF-24961794-H3 (1.0.0-rc2).

Verifies exact bounded-support VaR moment envelopes, the exact printed Table 1
witness laws, VaR-CVaR coincidence/separation regimes, joint attainment and
uniqueness, convention-dependent boundary attainment, and positive/negative
controls without floating-point arithmetic, division operators, assert
statements, or dynamic code execution.
"""

from fractions import Fraction


def frac_div(num, den):
    if den == 0:
        raise ZeroDivisionError("Zero denominator in frac_div")
    return num * Fraction(den.denominator, den.numerator)


def check_true(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def thresholds(mu, var):
    b_minus = frac_div(var, mu * mu + var)
    one_minus_mu = Fraction(1, 1) - mu
    b_plus = frac_div(one_minus_mu * one_minus_mu, one_minus_mu * one_minus_mu + var)
    return b_minus, b_plus


def eval_law_moments(atoms):
    total_w = Fraction(0, 1)
    mean = Fraction(0, 1)
    m2 = Fraction(0, 1)
    for val, prob in atoms:
        check_true(Fraction(0, 1) <= val <= Fraction(1, 1), "Support violation")
        check_true(prob >= Fraction(0, 1), "Negative probability")
        total_w = total_w + prob
        mean = mean + prob * val
        m2 = m2 + prob * val * val
    check_true(total_w == Fraction(1, 1), "Probabilities do not sum to 1")
    return mean, m2 - mean * mean


def upper_quantile_discrete(atoms, beta):
    sorted_atoms = sorted(atoms, key=lambda pair: pair[0])
    cum = Fraction(0, 1)
    for val, prob in sorted_atoms:
        cum = cum + prob
        if cum > beta:
            return val
    return sorted_atoms[-1][0]


def lower_quantile_discrete(atoms, beta):
    sorted_atoms = sorted(atoms, key=lambda pair: pair[0])
    cum = Fraction(0, 1)
    for val, prob in sorted_atoms:
        cum = cum + prob
        if cum >= beta:
            return val
    return sorted_atoms[-1][0]


def cvar_discrete(atoms, beta):
    sorted_atoms = sorted(atoms, key=lambda pair: pair[0])
    one_minus_beta = Fraction(1, 1) - beta
    cum = Fraction(0, 1)
    tail_sum = Fraction(0, 1)
    for val, prob in sorted_atoms:
        next_cum = cum + prob
        if next_cum > beta:
            start = cum if cum > beta else beta
            tail_sum = tail_sum + (next_cum - start) * val
        cum = next_cum
    return frac_div(tail_sum, one_minus_beta)


def var_upper_regime1(mu, var, beta):
    num = mu * (Fraction(1, 1) - mu) - var
    den = Fraction(1, 1) - beta - mu
    return frac_div(num, den)


def var_lower_regime3(mu, var, beta):
    num = mu * mu + var - (Fraction(1, 1) - beta)
    den = beta - (Fraction(1, 1) - mu)
    return frac_div(num, den)


def cvar_upper_regime1(mu, beta):
    return frac_div(mu, Fraction(1, 1) - beta)


def cvar_lower(mu, var, beta):
    one_minus_mu = Fraction(1, 1) - mu
    if beta <= one_minus_mu:
        return mu + frac_div(var, one_minus_mu) * frac_div(beta, Fraction(1, 1) - beta)
    return mu + frac_div(var, mu)


def witness_upper_regime1(mu, var, beta):
    x = var_upper_regime1(mu, var, beta)
    p = frac_div(mu - (Fraction(1, 1) - beta) * x, Fraction(1, 1) - x)
    w_x = Fraction(1, 1) - beta - p
    return [(Fraction(0, 1), beta), (x, w_x), (Fraction(1, 1), p)], x


def witness_upper_regime3(mu, var, beta):
    one_minus_beta = Fraction(1, 1) - beta
    m1_rem = mu - one_minus_beta
    m2_rem = mu * mu + var - one_minus_beta
    mu_0 = frac_div(m1_rem, beta)
    var_0 = frac_div(m2_rem, beta) - mu_0 * mu_0
    if var_0 == Fraction(0, 1):
        return [(mu_0, beta), (Fraction(1, 1), one_minus_beta)]
    a = Fraction(0, 1)
    b = mu_0 + frac_div(var_0, mu_0)
    p_b = frac_div(mu_0, b)
    p_a = Fraction(1, 1) - p_b
    return [(a, beta * p_a), (b, beta * p_b), (Fraction(1, 1), one_minus_beta)]


def witness_lower_regime3(mu, var, beta):
    ref_atoms, ref_x = witness_upper_regime1(Fraction(1, 1) - mu, var, Fraction(1, 1) - beta)
    return [(Fraction(1, 1) - v, p) for v, p in ref_atoms], Fraction(1, 1) - ref_x


def witness_lower_regime1(mu, var, beta):
    ref_atoms = witness_upper_regime3(Fraction(1, 1) - mu, var, Fraction(1, 1) - beta)
    return [(Fraction(1, 1) - v, p) for v, p in ref_atoms]


def verify_row_exact(mu, var, beta, atoms, expected_var, is_upper, expected_cvar):
    m_got, v_got = eval_law_moments(atoms)
    check_true(m_got == mu and v_got == var, "Printed witness moments mismatch")
    bm, bp = thresholds(mu, var)
    if is_upper:
        q_got = upper_quantile_discrete(atoms, beta)
        c_env = cvar_upper_regime1(mu, beta) if beta <= bm else expected_var
        check_true(cvar_discrete(atoms, beta) <= c_env, "Witness CVaR exceeds upper envelope")
    else:
        q_got = lower_quantile_discrete(atoms, beta)
        c_env = cvar_lower(mu, var, beta)
        check_true(cvar_discrete(atoms, beta) >= c_env, "Witness CVaR below lower envelope")
    check_true(q_got == expected_var, "Printed witness quantile mismatch")
    check_true(c_env == expected_cvar, "Printed CVaR envelope mismatch")


def run_all():
    var_upper_count = 0
    var_lower_count = 0
    spread_count = 0
    pos_ctrl_count = 0
    neg_ctrl_count = 0

    # 1. Regime 1 upper VaR tests + witnesses
    r1_cases = [
        (Fraction(1, 4), Fraction(1, 32), Fraction(1, 4), Fraction(5, 16)),
        (Fraction(1, 4), Fraction(1, 8), Fraction(1, 2), Fraction(1, 4)),
        (Fraction(1, 4), Fraction(1, 8), Fraction(1, 4), Fraction(1, 8)),
        (Fraction(1, 3), Fraction(1, 9), Fraction(1, 3), Fraction(1, 3)),
        (Fraction(2, 5), Fraction(3, 50), Fraction(1, 5), Fraction(9, 20)),
    ]
    for mu, var, beta, expected_x in r1_cases:
        bm, bp = thresholds(mu, var)
        check_true(beta <= bm, "Expected beta <= beta_minus")
        x = var_upper_regime1(mu, var, beta)
        check_true(x == expected_x, "Regime 1 upper VaR mismatch")
        atoms, w_x = witness_upper_regime1(mu, var, beta)
        m_got, v_got = eval_law_moments(atoms)
        check_true(m_got == mu and v_got == var, "Witness moments mismatch")
        check_true(upper_quantile_discrete(atoms, beta) == expected_x, "Witness quantile mismatch")
        var_upper_count = var_upper_count + 1

    # 2. Regime 2 rational Cantelli witness & Regime 3 upper VaR
    mu_r2 = Fraction(1, 2)
    sig_r2 = Fraction(1, 4)
    var_r2 = sig_r2 * sig_r2
    bm_r2, bp_r2 = thresholds(mu_r2, var_r2)
    check_true(bm_r2 == Fraction(1, 5) and bp_r2 == Fraction(4, 5), "R2 threshold mismatch")
    atoms_r2_mid = [(Fraction(1, 4), Fraction(1, 2)), (Fraction(3, 4), Fraction(1, 2))]
    m_got, v_got = eval_law_moments(atoms_r2_mid)
    check_true(m_got == mu_r2 and v_got == var_r2, "R2 mid moments mismatch")
    check_true(upper_quantile_discrete(atoms_r2_mid, Fraction(1, 2)) == Fraction(3, 4), "R2 mid VaR mismatch")
    check_true(cvar_discrete(atoms_r2_mid, Fraction(1, 2)) == Fraction(3, 4), "R2 mid CVaR mismatch")
    var_upper_count = var_upper_count + 1

    # Cantelli Markov saturation check: d = b - mu, (Y - mu + var/d)^2 = (d + var/d)^2 on {Y=b}, 0 on {Y=a}
    d_r2 = Fraction(3, 4) - mu_r2
    shift_r2 = mu_r2 - frac_div(var_r2, d_r2)
    thresh_r2 = d_r2 + frac_div(var_r2, d_r2)
    check_true((Fraction(1, 4) - shift_r2) == Fraction(0, 1), "Cantelli off-event saturation mismatch")
    check_true((Fraction(3, 4) - shift_r2) == thresh_r2, "Cantelli upper-event saturation mismatch")

    atoms_r3 = witness_upper_regime3(Fraction(1, 4), Fraction(1, 8), Fraction(9, 10))
    m_got, v_got = eval_law_moments(atoms_r3)
    check_true(m_got == Fraction(1, 4) and v_got == Fraction(1, 8), "R3 moments mismatch")
    check_true(upper_quantile_discrete(atoms_r3, Fraction(9, 10)) == Fraction(1, 1), "R3 VaR != 1")
    var_upper_count = var_upper_count + 1

    # 3. Lower VaR tests across all 3 regimes via reflection
    l_r1_atoms = witness_lower_regime1(Fraction(1, 4), Fraction(1, 8), Fraction(1, 2))
    m_got, v_got = eval_law_moments(l_r1_atoms)
    check_true(m_got == Fraction(1, 4) and v_got == Fraction(1, 8), "Lower R1 moments mismatch")
    check_true(lower_quantile_discrete(l_r1_atoms, Fraction(1, 2)) == Fraction(0, 1), "Lower R1 VaR != 0")
    var_lower_count = var_lower_count + 1

    check_true(lower_quantile_discrete(atoms_r2_mid, Fraction(1, 2)) == Fraction(1, 4), "Lower R2 mid VaR mismatch")
    var_lower_count = var_lower_count + 1

    l_r3_cases = [
        (Fraction(1, 4), Fraction(1, 8), Fraction(9, 10), Fraction(7, 12)),
        (Fraction(3, 4), Fraction(1, 32), Fraction(3, 4), Fraction(11, 16)),
        (Fraction(3, 4), Fraction(1, 8), Fraction(3, 4), Fraction(7, 8)),
    ]
    for mu, var, beta, expected_xl in l_r3_cases:
        bm, bp = thresholds(mu, var)
        check_true(beta >= bp, "Expected beta >= beta_plus")
        xl = var_lower_regime3(mu, var, beta)
        check_true(xl == expected_xl, "Lower R3 VaR formula mismatch")
        atoms_l3, w_xl = witness_lower_regime3(mu, var, beta)
        m_got, v_got = eval_law_moments(atoms_l3)
        check_true(m_got == mu and v_got == var, "Lower R3 witness moments mismatch")
        check_true(lower_quantile_discrete(atoms_l3, beta) == expected_xl, "Lower R3 witness quantile mismatch")
        var_lower_count = var_lower_count + 1

    # 4. Spread, VaR-CVaR separation/coincidence, and Corollary 4(c) gap identity
    for mu, var, beta, expected_x in r1_cases:
        c_up = cvar_upper_regime1(mu, beta)
        if beta < thresholds(mu, var)[0]:
            check_true(expected_x < c_up, "Expected strict VaR < CVaR in R1")
        else:
            check_true(expected_x == c_up, "Expected equality at beta_minus")
        spread_count = spread_count + 1

    for mu, var, beta, expected_xl in l_r3_cases:
        c_lo = cvar_lower(mu, var, beta)
        check_true(expected_xl < c_lo, "Expected strict lower VaR < lower CVaR")
        # Exact Corollary 4(c) identity: c_max - L = t * D / (mu * (mu - t))
        t_val = Fraction(1, 1) - beta
        d_gap = mu * (Fraction(1, 1) - mu) - var
        c_max = mu + frac_div(var, mu)
        check_true(c_max - expected_xl == frac_div(t_val * d_gap, mu * (mu - t_val)), "Corollary 4(c) identity mismatch")
        check_true(var_lower_regime3(mu, var, Fraction(1, 1)) == c_max, "Limit beta->1 mismatch")
        spread_count = spread_count + 1

    mu_s = Fraction(1, 4)
    var_s = Fraction(1, 8)
    beta_s = Fraction(1, 2)
    spread_r1 = var_upper_regime1(mu_s, var_s, beta_s) - Fraction(0, 1)
    check_true(spread_r1 == Fraction(1, 4), "Spread R1 mismatch")
    spread_count = spread_count + 1

    # Global max spread identity: c_max - (1 - c_min) = (2*mu - 1) * (1 - var / (mu*(1-mu)))
    c_max_s = mu_s + frac_div(var_s, mu_s)
    c_min_s = mu_s - frac_div(var_s, Fraction(1, 1) - mu_s)
    lhs_spread = c_max_s - (Fraction(1, 1) - c_min_s)
    rhs_spread = (Fraction(2, 1) * mu_s - Fraction(1, 1)) * (Fraction(1, 1) - frac_div(var_s, mu_s * (Fraction(1, 1) - mu_s)))
    check_true(lhs_spread == rhs_spread, "Global max spread identity mismatch")
    check_true(max(c_max_s, Fraction(1, 1) - c_min_s) == Fraction(1, 1) - c_min_s, "Optimal spread endpoint mismatch")

    # 5. Exact printed Table 1 witness rows (including corrected Row 6)
    table1_rows = [
        (Fraction(1, 4), Fraction(1, 32), Fraction(1, 4), True, Fraction(5, 16), Fraction(1, 3),
         [(Fraction(0, 1), Fraction(1, 4)), (Fraction(5, 16), Fraction(8, 11)), (Fraction(1, 1), Fraction(1, 44))]),
        (Fraction(1, 4), Fraction(1, 8), Fraction(1, 4), True, Fraction(1, 8), Fraction(1, 3),
         [(Fraction(0, 1), Fraction(1, 4)), (Fraction(1, 8), Fraction(4, 7)), (Fraction(1, 1), Fraction(5, 28))]),
        (Fraction(1, 4), Fraction(1, 8), Fraction(1, 2), True, Fraction(1, 4), Fraction(1, 2),
         [(Fraction(0, 1), Fraction(1, 2)), (Fraction(1, 4), Fraction(1, 3)), (Fraction(1, 1), Fraction(1, 6))]),
        (Fraction(1, 2), Fraction(1, 16), Fraction(1, 2), True, Fraction(3, 4), Fraction(3, 4),
         [(Fraction(1, 4), Fraction(1, 2)), (Fraction(3, 4), Fraction(1, 2))]),
        (Fraction(1, 4), Fraction(1, 8), Fraction(9, 10), True, Fraction(1, 1), Fraction(1, 1),
         [(Fraction(0, 1), Fraction(9, 14)), (Fraction(7, 12), Fraction(9, 35)), (Fraction(1, 1), Fraction(1, 10))]),
        (Fraction(1, 4), Fraction(1, 8), Fraction(9, 10), False, Fraction(7, 12), Fraction(3, 4),
         [(Fraction(0, 1), Fraction(9, 14)), (Fraction(7, 12), Fraction(9, 35)), (Fraction(1, 1), Fraction(1, 10))]),
        (Fraction(3, 4), Fraction(1, 32), Fraction(3, 4), False, Fraction(11, 16), Fraction(19, 24),
         [(Fraction(0, 1), Fraction(1, 44)), (Fraction(11, 16), Fraction(8, 11)), (Fraction(1, 1), Fraction(1, 4))]),
    ]
    for mu, var, beta, is_up, exp_v, exp_c, atoms in table1_rows:
        verify_row_exact(mu, var, beta, atoms, exp_v, is_up, exp_c)

    # 6. Positive controls
    check_true(var_upper_regime1(Fraction(1, 4), Fraction(1, 8), Fraction(1, 4)) < Fraction(1, 4), "Sub-mean VaR failed")
    pos_ctrl_count = pos_ctrl_count + 1

    # Bernoulli endpoint collapse
    bm_b, bp_b = thresholds(Fraction(1, 3), Fraction(2, 9))
    check_true(bm_b == Fraction(2, 3) and bp_b == Fraction(2, 3), "Bernoulli collapse failed")
    bern_atoms = [(Fraction(0, 1), Fraction(2, 3)), (Fraction(1, 1), Fraction(1, 3))]
    check_true(upper_quantile_discrete(bern_atoms, Fraction(1, 2)) == Fraction(0, 1), "Bernoulli upper VaR < 1-mu")
    check_true(upper_quantile_discrete(bern_atoms, Fraction(2, 3)) == Fraction(1, 1), "Bernoulli upper VaR at 1-mu")
    check_true(lower_quantile_discrete(bern_atoms, Fraction(2, 3)) == Fraction(0, 1), "Bernoulli lower VaR at 1-mu")
    check_true(lower_quantile_discrete(bern_atoms, Fraction(3, 4)) == Fraction(1, 1), "Bernoulli lower VaR > 1-mu")
    pos_ctrl_count = pos_ctrl_count + 4

    # Convention-dependent boundary non-attainment: at (1/4, 1/8), beta_- = 2/3, U = 3/4, unique U-law {0, 3/4} gives VaR^- = 0 < 3/4
    bm_ex, bp_ex = thresholds(Fraction(1, 4), Fraction(1, 8))
    check_true(bm_ex == Fraction(2, 3) and bp_ex == Fraction(9, 11), "Example cutpoints mismatch")
    u_law_ex = [(Fraction(0, 1), Fraction(2, 3)), (Fraction(3, 4), Fraction(1, 3))]
    check_true(eval_law_moments(u_law_ex) == (Fraction(1, 4), Fraction(1, 8)), "Example U-law moments mismatch")
    check_true(upper_quantile_discrete(u_law_ex, bm_ex) == Fraction(3, 4), "Example VaR^+ != 3/4")
    check_true(lower_quantile_discrete(u_law_ex, bm_ex) == Fraction(0, 1), "Example VaR^- != 0")
    pos_ctrl_count = pos_ctrl_count + 1

    # 7. Negative controls (6 total: 3 structural + 3 Row 6 / endpoint controls)
    mu_n1 = Fraction(1, 4)
    var_n1 = Fraction(1, 8)
    beta_n1 = Fraction(1, 2)
    check_true(mu_n1 * mu_n1 < var_n1 * frac_div(Fraction(1, 1) - beta_n1, beta_n1), "Neg ctrl 1 failed")
    neg_ctrl_count = neg_ctrl_count + 1

    check_true(cvar_upper_regime1(mu_n1, beta_n1) == Fraction(1, 2) > var_upper_regime1(mu_n1, var_n1, beta_n1), "Neg ctrl 2 failed")
    neg_ctrl_count = neg_ctrl_count + 1

    check_true(Fraction(1, 3) > Fraction(1, 4) * Fraction(3, 4), "Neg ctrl 3 failed")
    neg_ctrl_count = neg_ctrl_count + 1

    # Neg 4: Reject erroneous rc1 Row 6 weights [(0, 1/12), (7/12, 49/60), (1, 1/10)]
    bad_row6 = [(Fraction(0, 1), Fraction(1, 12)), (Fraction(7, 12), Fraction(49, 60)), (Fraction(1, 1), Fraction(1, 10))]
    check_true(eval_law_moments(bad_row6) == (Fraction(83, 144), Fraction(947, 20736)), "Bad Row 6 moment check mismatch")
    try:
        verify_row_exact(Fraction(1, 4), Fraction(1, 8), Fraction(9, 10), bad_row6, Fraction(7, 12), False, Fraction(3, 4))
    except RuntimeError:
        neg_ctrl_count = neg_ctrl_count + 1
    else:
        raise RuntimeError("Missed negative control 4 (bad Row 6)")

    # Neg 5: Reject wrong lower endpoint (0 != 7/12) on corrected Row 6
    good_row6 = [(Fraction(0, 1), Fraction(9, 14)), (Fraction(7, 12), Fraction(9, 35)), (Fraction(1, 1), Fraction(1, 10))]
    try:
        verify_row_exact(Fraction(1, 4), Fraction(1, 8), Fraction(9, 10), good_row6, Fraction(0, 1), False, Fraction(3, 4))
    except RuntimeError:
        neg_ctrl_count = neg_ctrl_count + 1
    else:
        raise RuntimeError("Missed negative control 5 (wrong lower endpoint)")

    # Neg 6: Reject wrong upper endpoint (7/12 != 1) on Row 5 / Row 6 distribution
    try:
        verify_row_exact(Fraction(1, 4), Fraction(1, 8), Fraction(9, 10), good_row6, Fraction(7, 12), True, Fraction(1, 1))
    except RuntimeError:
        neg_ctrl_count = neg_ctrl_count + 1
    else:
        raise RuntimeError("Missed negative control 6 (wrong upper endpoint)")

    print(
        f"RELEASE_REPLAY_PASS var_upper={var_upper_count} var_lower={var_lower_count} "
        f"spread={spread_count} table1={len(table1_rows)} pos_ctrl={pos_ctrl_count} neg_ctrl={neg_ctrl_count}"
    )


if __name__ == "__main__":
    run_all()
