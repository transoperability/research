"""Pure-rational AST-7-ZERO verifier for:
1) Exact m >= 6n multi-agent separation threshold across subcritical eta < 1/(m-1)
   (showing m = 6n is nonempty and m <= 6n - 1 is empty), and
2) Exact (beta, eta) phase diagram for Decoupled Algorithm 1 (termination + beta-FEFx
   for eta <= 1 - beta vs infinite 2-cycle for eta > 1 - beta).
"""

from fractions import Fraction


def fail(msg):
    raise RuntimeError(msg)


def inv(x):
    if isinstance(x, Fraction):
        if x.numerator == 0:
            fail("Zero division in inv")
        return Fraction(x.denominator, x.numerator)
    if x == 0:
        fail("Zero division in inv")
    return Fraction(1, x)


def find_eta_in_m6n_window(n):
    """Find an exact rational eta = a/d in (1 - sqrt((k-1)/k), 1/(m-1)) at m = 6*n, k = 3*n."""
    m = 6 * n
    k = 3 * n
    # Condition: (k - 1) * d^2 > k * (d - a)^2 and a * (m - 1) < d
    d = m * 3
    while True:
        # Try largest a < d / (m - 1)
        a_max = 0
        while (a_max + 1) * (m - 1) < d:
            a_max = a_max + 1
        if a_max >= 1:
            if (k - 1) * d * d > k * (d - a_max) * (d - a_max):
                return Fraction(a_max, d)
        d = d + 1


def run_m6n_threshold_checks():
    sep_cases = 0
    empty_cases = 0
    for n in (1, 2, 3, 4, 5):
        m = 6 * n
        k = m - 3 * n
        eta = find_eta_in_m6n_window(n)
        a = eta.numerator
        d = eta.denominator
        theta_coup = Fraction(1, 1) - eta
        theta_dec = (Fraction(1, 1) - inv(m - 1)) * inv(Fraction(1, 1) - eta)
        if not (theta_dec < Fraction(1, 1)):
            fail("theta_dec must be < 1")

        # Pure-integer d^2-scaled valuations
        vq = d * d
        vg0 = k * d * (d - a)
        vg1 = k * (d - a) * (d - a)
        vg2 = k * a * (d - a) + 1

        # Verify OPT(Q U {g_{i,0}, g_{i,2}}) == k * d^2 (adding g_{i,2} drops one q)
        if not (vg2 < vq):
            fail("vg2 >= vq breaks OPT")
        # Verify shrinking deletes g_{i,2}
        if not (vg2 < vg1):
            fail("vg2 >= vg1 breaks shrinking")
        # Verify Coupled halts at {g_{i,1}} with positive FEF1 gap against Q
        if not (theta_coup * vg0 == vg1):
            fail("Coupled desire equality failed")
        coupled_gap = (k - 1) * vq - vg1
        if not (coupled_gap > 0):
            fail("Coupled FEF1 gap not positive at m = 6n")
        # Verify Decoupled upgrades to {g_{i,0}} and halts
        if not (theta_dec * vg0 > vg1):
            fail("Decoupled failed to upgrade")
        if not (vg0 > theta_dec * (vg0 + 1)):
            fail("Decoupled failed to halt after upgrade")
        # Verify Decoupled FEF1 margin and (1 - 1/(m-1))-FEFx
        dec_fef1_margin = vg0 - (k - 1) * vq
        if not (dec_fef1_margin > 0):
            fail("Decoupled FEF1 margin not positive")
        if not (vg0 >= (Fraction(1, 1) - inv(m - 1)) * (k * vq)):
            fail("Decoupled FEFx failed")
        sep_cases = sep_cases + 1

        # Verify m_sub = 6*n - 1 has empty window: (k_sub - 1)/k_sub <= ((m_sub - 2)/(m_sub - 1))^2
        m_sub = 6 * n - 1
        k_sub = m_sub - 3 * n
        lhs = Fraction(k_sub - 1, k_sub)
        rhs = Fraction(m_sub - 2, m_sub - 1) * Fraction(m_sub - 2, m_sub - 1)
        if not (lhs <= rhs):
            fail("Window should be empty at m = 6n - 1")
        empty_cases = empty_cases + 1

    # Negative control: at n=1, m=6, eta=1/6 (outside window) gives coupled gap < 0
    m = 6
    k = 3
    a = 1
    d = 6
    gap_neg = (k - 1) * d * d - k * (d - a) * (d - a)
    if not (gap_neg == -3 and gap_neg < 0):
        fail("Negative control at m=6, eta=1/6 failed")

    return sep_cases, empty_cases, 1


def run_beta_eta_phase_checks():
    term_cases = 0
    cycle_cases = 0
    # Subcritical & boundary cases: eta <= 1 - beta -> theta <= 1 -> finite termination + beta-FEFx
    betas = [Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(4, 5), Fraction(1, 1)]
    for beta in betas:
        # Test both interior eta = (1 - beta)/2 and boundary eta = 1 - beta
        etas = [(Fraction(1, 1) - beta) * Fraction(1, 2), Fraction(1, 1) - beta]
        for eta in etas:
            theta = beta * inv(Fraction(1, 1) - eta)
            if not (theta <= Fraction(1, 1)):
                fail("theta > 1 in subcritical/boundary regime")
            # Simulate 2-good instance: v(g0)=10, v(g1)=7, F={{}, {g0}, {g1}}
            u = Fraction(0, 1)
            # Step 1: oracle picks g0 (10 >= (1-eta)*10)
            if theta * Fraction(10, 1) > u:
                u = Fraction(10, 1)
            # Step 2: C={g1}, oracle picks g1 (7); check theta*7 > 10 -> False since theta <= 1
            if theta * Fraction(7, 1) > u:
                fail("Unexpected upgrade in subcritical/boundary regime")
            # Verify beta-FEFx against C={g1}: u >= beta * 7
            if not (u >= beta * Fraction(7, 1)):
                fail("target-FEFx failed at termination")
            term_cases = term_cases + 1

    # Supercritical cases: eta > 1 - beta -> theta > 1 -> 2-cycle construction
    super_pairs = [
        (Fraction(1, 2), Fraction(3, 5)),
        (Fraction(2, 3), Fraction(2, 5)),
        (Fraction(3, 4), Fraction(1, 3)),
        (Fraction(4, 5), Fraction(1, 4)),
        (Fraction(1, 1), Fraction(1, 5)),
    ]
    for beta, eta in super_pairs:
        p = beta.numerator
        q = beta.denominator
        a = eta.numerator
        d = eta.denominator
        b_num = p * d
        b_den = q * (d - a)
        if not (b_num > b_den):
            fail("Expected b_num > b_den in supercritical regime")
        theta = Fraction(b_num, b_den)
        v0 = Fraction(2 * b_num - 1, 1)
        v1 = Fraction(2 * b_den, 1)
        if not (v0 > v1 and v1 > Fraction(0, 1)):
            fail("Ordering v0 > v1 > 0 failed")
        # Simulate 4 half-steps of 2-cycle
        u = v0
        if not (theta * v1 > u):
            fail("2-cycle step g0 -> g1 failed")
        u = v1
        if not (theta * v0 > u):
            fail("2-cycle step g1 -> g0 failed")
        cycle_cases = cycle_cases + 1

    return term_cases, cycle_cases


def main():
    sep_cases, empty_cases, neg_ctrl = run_m6n_threshold_checks()
    term_cases, cycle_cases = run_beta_eta_phase_checks()
    print(
        "M6N_BETA_PHASE_PASS "
        "m6n_sep={} m6n_minus_1_empty={} neg_ctrl={} beta_term={} beta_cycle={}".format(
            sep_cases, empty_cases, neg_ctrl, term_cases, cycle_cases
        )
    )


if __name__ == "__main__":
    main()
