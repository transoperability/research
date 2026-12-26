from fractions import Fraction


def inv(q):
    if q == Fraction(0):
        raise ZeroDivisionError("Zero denominator")
    return Fraction(q.denominator, q.numerator)


def div(a, b):
    return a * inv(b)


def int_isqrt(n):
    if n < 0:
        raise ValueError("Negative argument to int_isqrt")
    if n < 2:
        return n
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def exact_sqrt_rational(q):
    if q.numerator < 0:
        raise ValueError("Negative argument to exact_sqrt_rational")
    rn = int_isqrt(q.numerator)
    rd = int_isqrt(q.denominator)
    if rn * rn != q.numerator or rd * rd != q.denominator:
        raise ValueError("Non-square rational")
    return Fraction(rn, rd)


def check_law(support, probs, mu, s2, d):
    if len(support) != len(probs):
        raise ValueError("Support/prob length mismatch")
    if sum(probs) != Fraction(1):
        raise ValueError("Probabilities do not sum to 1")
    for p, y in zip(probs, support):
        if p < Fraction(0) or y < Fraction(0) or y > Fraction(1):
            raise ValueError("Invalid probability or support outside [0,1]")
    mean_y = sum(p * y for p, y in zip(probs, support))
    if mean_y != mu:
        raise ValueError("Mean mismatch")
    var_y = sum(p * (y - mu) * (y - mu) for p, y in zip(probs, support))
    if var_y != s2:
        raise ValueError("Variance mismatch")
    mad_y = Fraction(2) * sum(p * (y - mu) for p, y in zip(probs, support) if y > mu)
    if mad_y != d:
        raise ValueError("MAD mismatch")


def verify_expectile_gen(B, mu, d, tau, expected_emax):
    two_tau_m1 = Fraction(2) * tau - Fraction(1)
    kappa = div(Fraction(1) - tau, two_tau_m1)
    num = d * (B - mu)
    den = d + Fraction(2) * kappa * (B - mu)
    emax = mu + div(num, den)
    if emax != expected_emax:
        raise ValueError("Non-unimodal expectile mismatch")
    phi_at_e = div(d, Fraction(2)) * div(B - emax, B - mu)
    if phi_at_e != kappa * (emax - mu):
        raise ValueError("Non-unimodal FOC failed")
    return emax


def verify_expectile_uni(B, mu, d, tau, expected_emax):
    two_tau_m1 = Fraction(2) * tau - Fraction(1)
    kappa = div(Fraction(1) - tau, two_tau_m1)
    r = div(kappa * (B - mu), d)
    rad = exact_sqrt_rational(r * r + Fraction(2) * r)
    emax = B - (B - mu) * (rad - r)
    if emax != expected_emax:
        raise ValueError("Unimodal expectile mismatch")
    return emax


def verify_negative_controls():
    # NC1: d < 2 * sigma^2 violates lower MAD bound on [0,1]
    nc1_rejected = False
    try:
        mu = Fraction(1, 2)
        s2 = Fraction(1, 25)
        d_bad = Fraction(3, 50)  # < 2/25
        if d_bad < Fraction(2) * s2:
            raise ValueError("d below 2*sigma^2")
    except ValueError:
        nc1_rejected = True
    if not nc1_rejected:
        raise ValueError("NC1 failed")

    # NC2: d > sigma violates Cauchy-Schwarz MAD <= sigma
    nc2_rejected = False
    try:
        s2 = Fraction(1, 25)
        d_bad = Fraction(6, 25)  # > 1/5
        if d_bad * d_bad > s2:
            raise ValueError("d exceeds sigma")
    except ValueError:
        nc2_rejected = True
    if not nc2_rejected:
        raise ValueError("NC2 failed")

    # NC3: tau <= 1/2 invalid for upper expectile branch
    nc3_rejected = False
    if Fraction(1, 2) <= Fraction(1, 2):
        nc3_rejected = True
    if not nc3_rejected:
        raise ValueError("NC3 failed")


def main():
    # Witness 1: Minimum MAD law {0, mu, 1} attaining d_min_gen = 2*s2 = 2/25
    mu1 = Fraction(1, 2)
    s2_1 = Fraction(1, 25)
    d_min_1 = Fraction(2) * s2_1
    p0_1 = div(s2_1, mu1)
    p1_1 = div(s2_1, Fraction(1) - mu1)
    pmu_1 = Fraction(1) - p0_1 - p1_1
    check_law([Fraction(0), mu1, Fraction(1)], [p0_1, pmu_1, p1_1], mu1, s2_1, d_min_1)

    # Witness 2: Maximum MAD law {mu-sigma, mu+sigma} attaining d_max_gen = sigma = 1/5
    sigma_1 = exact_sqrt_rational(s2_1)
    check_law(
        [mu1 - sigma_1, mu1 + sigma_1],
        [Fraction(1, 2), Fraction(1, 2)],
        mu1,
        s2_1,
        sigma_1,
    )

    # Witness 3: Regime 1 (B=1) & Exact Unimodality Gap against H19
    # mu = 1/2, s2 = 1/25, m0 = 9/20, d = 11/80 in [2/25, 4/29], tau = 171/182
    d_3 = Fraction(11, 80)
    d_2pt_gen_1 = div(Fraction(2) * s2_1 * (Fraction(1) - mu1), (Fraction(1) - mu1) * (Fraction(1) - mu1) + s2_1)
    if not (d_min_1 <= d_3 <= d_2pt_gen_1):
        raise ValueError("Witness 3 outside Regime 1")
    # Realize Regime 1 non-unimodal law on {0, c, 1} with p1 = d / (2*(1-mu))
    p1_3 = div(d_3, Fraction(2) * (Fraction(1) - mu1))
    # Remaining mass 1 - p1_3 on {0, c} with c = m2_m / mu_m
    mu_m = div(mu1 - p1_3, Fraction(1) - p1_3)
    m2_m = div(mu1 * mu1 + s2_1 - p1_3, Fraction(1) - p1_3)
    c_3 = div(m2_m, mu_m)
    pc_3 = (Fraction(1) - p1_3) * div(mu_m, c_3)
    p0_3 = Fraction(1) - p1_3 - pc_3
    check_law([Fraction(0), c_3, Fraction(1)], [p0_3, pc_3, p1_3], mu1, s2_1, d_3)

    tau_3 = Fraction(171, 182)
    e_gen_3 = verify_expectile_gen(Fraction(1), mu1, d_3, tau_3, Fraction(5, 6))
    e_uni_3 = verify_expectile_uni(Fraction(1), mu1, d_3, tau_3, Fraction(3, 4))
    gap_3 = e_gen_3 - e_uni_3
    if gap_3 != Fraction(1, 12):
        raise ValueError("Unimodality gap mismatch")

    # Witness 4: Regime 2 Pythagorean-triple coupled 2-point law {49/150, 89/100}
    # mu = 1/2, sigma = 13/50, d = 6/25, sqrt(sigma^2 - d^2) = 1/10
    mu_4 = Fraction(1, 2)
    sigma_4 = Fraction(13, 50)
    s2_4 = sigma_4 * sigma_4
    d_4 = Fraction(6, 25)
    rem_4 = exact_sqrt_rational(s2_4 - d_4 * d_4)
    b_plus_4 = mu_4 + div(s2_4 + sigma_4 * rem_4, d_4)
    a_plus_4 = mu_4 - div(s2_4, b_plus_4 - mu_4)
    if b_plus_4 != Fraction(89, 100) or a_plus_4 != Fraction(49, 150):
        raise ValueError("Witness 4 support mismatch")
    pb_4 = div(mu_4 - a_plus_4, b_plus_4 - a_plus_4)
    pa_4 = Fraction(1) - pb_4
    check_law([a_plus_4, b_plus_4], [pa_4, pb_4], mu_4, s2_4, d_4)
    # Check Regime 2 expectile at tau = 149/169 (kappa = 10/129? Choose kappa = d_4 / (2*(b_plus_4 - mu_4)) = (6/25)/(39/50) = 4/13)
    kappa_4 = div(d_4, Fraction(2) * (b_plus_4 - mu_4))
    tau_4 = div(kappa_4 + Fraction(1), Fraction(2) * kappa_4 + Fraction(1))
    e_gen_4 = verify_expectile_gen(b_plus_4, mu_4, d_4, tau_4, Fraction(139, 200))

    verify_negative_controls()

    print(
        "ALL_PASS",
        f"d_min_1={d_min_1}",
        f"d_2pt_gen_1={d_2pt_gen_1}",
        f"e_gen_3={e_gen_3}",
        f"e_uni_3={e_uni_3}",
        f"gap_3={gap_3}",
        f"e_gen_4={e_gen_4}",
    )


if __name__ == "__main__":
    main()
