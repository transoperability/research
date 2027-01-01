"""Pure-rational verifier for exact eta = 1/(m-1) termination threshold and agent-targeted spread tightness."""

from fractions import Fraction


def ceil_div(num, den):
    q, r = divmod(num, den)
    return q + 1 if r > 0 else q


def check_endpoint_eta_equality():
    endpoint_cases = 0
    for m in range(3, 15):
        eta = Fraction(1, m - 1)
        one_minus_eta = 1 - eta
        target_beta = Fraction(m - 2, m - 1)
        theta = target_beta * Fraction(one_minus_eta.denominator, one_minus_eta.numerator)
        if theta != Fraction(1, 1):
            raise ValueError(f"Endpoint theta != 1 at m={m}")
        if theta * one_minus_eta != target_beta:
            raise ValueError(f"Endpoint target mismatch at m={m}")
        for u_k in (0, 1, 7, 100):
            for v_t in (u_k + 1, u_k + 5):
                if not (theta * v_t > u_k and v_t > u_k):
                    raise ValueError("Strict increase failed at theta=1")
        endpoint_cases += 1
    print(f"ENDPOINT_ETA_PASS cases={endpoint_cases}")


def check_supercritical_nontermination():
    cycle_cases = 0
    test_etas = [
        (3, Fraction(2, 3)),
        (3, Fraction(3, 5)),
        (4, Fraction(2, 5)),
        (5, Fraction(1, 3)),
        (6, Fraction(2, 9)),
        (7, Fraction(1, 5)),
        (8, Fraction(1, 6)),
        (10, Fraction(3, 20)),
    ]
    for m, eta in test_etas:
        a = eta.numerator
        d = eta.denominator
        if a * (m - 1) <= d:
            raise ValueError(f"Test eta={eta} not supercritical for m={m}")
        b_num = d * (m - 2)
        b_den = (m - 1) * (d - a)
        theta = Fraction(b_num, b_den)
        if theta <= Fraction(1, 1):
            raise ValueError(f"Theta not > 1 at m={m}, eta={eta}")
        v0 = 2 * b_num - 1
        v1 = 2 * b_den
        if v0 <= v1:
            raise ValueError(f"Ordering v0 > v1 failed at m={m}, eta={eta}")
        if theta * v1 <= v0:
            raise ValueError(f"2-cycle upgrade v1 -> v0 failed at m={m}, eta={eta}")
        if theta * v0 <= v1:
            raise ValueError(f"2-cycle upgrade v0 -> v1 failed at m={m}, eta={eta}")
        u = v0
        for step in range(1, 7):
            if step % 2 == 1:
                if theta * v1 <= u:
                    raise ValueError("Odd cycle step stalled")
                u = v1
            else:
                if theta * v0 <= u:
                    raise ValueError("Even cycle step stalled")
                u = v0
        cycle_cases += 1
    print(f"SUPERCRITICAL_CYCLE_PASS cases={cycle_cases}")


def check_agent_targeted_spread_tightness():
    target_cases = 0
    exact_eq_cases = 0
    etas = [Fraction(0, 1), Fraction(1, 5), Fraction(1, 3), Fraction(2, 7)]
    spread_profiles = [
        [Fraction(1, 1), Fraction(3, 2), Fraction(5, 2)],
        [Fraction(4, 3), Fraction(2, 1), Fraction(7, 4), Fraction(3, 1)],
        [Fraction(5, 2), Fraction(5, 2)],
        [Fraction(3, 1), Fraction(6, 5), Fraction(9, 4)],
    ]
    for eta in etas:
        a = eta.numerator
        d = eta.denominator
        for rs in spread_profiles:
            n = len(rs)
            for j in range(n):
                for k in (1, 3, 6, 12):
                    sizes = {}
                    for i in range(n):
                        if i == j:
                            sizes[i] = k
                        else:
                            p_i = rs[i].numerator
                            q_i = rs[i].denominator
                            sizes[i] = ceil_div((d - a) * q_i * k, d * p_i)
                    m_total = k + sum(sizes[i] for i in range(n) if i != j)
                    for i in range(n):
                        p_i = rs[i].numerator
                        q_i = rs[i].denominator
                        v_min = d * q_i
                        v_max = d * p_i
                        if Fraction(v_max, v_min) != rs[i]:
                            raise ValueError("Global spread mismatch")
                        if i != j:
                            vi_ai = sizes[i] * v_max
                            vi_aj = k * v_min
                            if Fraction(vi_ai, 1) < (1 - eta) * vi_aj:
                                raise ValueError("Agent target envy bound violated")
                            if sizes[i] >= 1 and Fraction((sizes[i] - 1) * v_max, 1) >= (1 - eta) * vi_aj:
                                raise ValueError("Individual sharpness violated")
                    inv_sum = sum(Fraction(rs[i].denominator, rs[i].numerator) for i in range(n) if i != j)
                    lb = k * (1 + (1 - eta) * inv_sum)
                    if Fraction(m_total, 1) < lb or Fraction(m_total, 1) >= lb + (n - 1):
                        raise ValueError("Total goods outside [lb, lb + n - 1)")
                    if Fraction(m_total, 1) == lb:
                        exact_eq_cases += 1
                    target_cases += 1
    print(f"AGENT_TARGET_TIGHTNESS_PASS cases={target_cases} exact_eq={exact_eq_cases}")


def check_negative_controls():
    m = 6
    eta_sub = Fraction(1, 6)
    theta_sub = Fraction(m - 2, m - 1) * Fraction(1, 1 - eta_sub)
    if theta_sub >= Fraction(1, 1):
        raise ValueError("neg_ctrl_subcritical failed")
    eta = Fraction(1, 5)
    r_i = Fraction(5, 2)
    k = 7
    s_i = ceil_div((eta.denominator - eta.numerator) * r_i.denominator * k, eta.denominator * r_i.numerator)
    if Fraction((s_i - 1) * eta.denominator * r_i.numerator, 1) >= (1 - eta) * k * eta.denominator * r_i.denominator:
        raise ValueError("neg_ctrl_target_reduced failed")
    print("NEG_CTRL_V107_PASS count=2")


if __name__ == "__main__":
    check_endpoint_eta_equality()
    check_supercritical_nontermination()
    check_agent_targeted_spread_tightness()
    check_negative_controls()
    print("ALL_FEF1_V107_VERIFIED")
