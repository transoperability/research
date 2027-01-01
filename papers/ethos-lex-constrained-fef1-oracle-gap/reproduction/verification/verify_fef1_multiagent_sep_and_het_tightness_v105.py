"""Pure-rational verifier for multi-agent m >= 6n + 1 separation and heterogeneous general-eta tightness."""
from fractions import Fraction


def ceil_div(num, den):
    q, r = divmod(num, den)
    return q + 1 if r > 0 else q


def check_multiagent_universal_separation():
    # Theorem 5: For every n >= 1 and m >= 6n + 1, k = m - 3n, eta = 1/m:
    # - Coupled Algorithm 1 (theta = 1 - 1/m) halts with every agent i holding {g_{i,1}}
    #   and FEF1 violation gap m^2 - (6n+1)m + 3n > 0 against Q.
    # - Decoupled Algorithm 1 (theta_dec = m(m-2)/(m-1)^2) adopts {g_{i,0}} for all i,
    #   halts, and satisfies FEF1 (margin 3*n*m > 0) and (1 - 1/(m-1))-FEFx.
    # - Sharp at m = 6n: gap = -3*n < 0.
    sep_cases = 0
    sharp_cases = 0
    for n in range(1, 6):
        m_sharp = 6 * n
        gap_sharp = m_sharp * m_sharp - (6 * n + 1) * m_sharp + 3 * n
        if gap_sharp != -3 * n or gap_sharp >= 0:
            raise ValueError(f"Sharpness failed at n={n}, m={m_sharp}")
        sharp_cases += 1

        for m in range(6 * n + 1, 6 * n + 7):
            k = m - 3 * n
            vq = m * m
            vk0 = k * m * (m - 1)
            vk1 = k * (m - 1) * (m - 1)
            vk2 = k * (m - 1) + 1

            # 1. Oracle offer {g_{i,1}, g_{i,2}} >= (1 - 1/m) * k * vq
            if (vk1 + vk2) * m < (m - 1) * k * vq:
                raise ValueError(f"Offer 1 invalid at n={n}, m={m}")

            # 2. Shrinking deletes g_{i,2} since vk2 < vk1
            if vk2 >= vk1:
                raise ValueError(f"Shrinking order invalid at n={n}, m={m}")

            # 3. OPT(Q U {g_{i,0}, g_{i,2}}) == k * vq
            #    Taking g_{i,0} (size 2k) gives vk0 < k*vq; taking g_{i,2} drops 1 good from Q
            if vk0 >= k * vq or vk2 >= vq:
                raise ValueError(f"OPT optimality failed at n={n}, m={m}")

            # 4. Coupled Algorithm 1 (theta = (m-1)/m) stalls at {g_{i,1}}: theta * vk0 <= vk1
            if (m - 1) * vk0 > m * vk1:
                raise ValueError(f"Coupled stall failed at n={n}, m={m}")

            # 5. Coupled FEF1 violation gap against Q: (k-1)*vq - vk1 == m^2 - (6n+1)m + 3n > 0
            coupled_gap = (k - 1) * vq - vk1
            expected_gap = m * m - (6 * n + 1) * m + 3 * n
            if coupled_gap != expected_gap or coupled_gap <= 0:
                raise ValueError(f"Coupled FEF1 gap mismatch at n={n}, m={m}")

            # 6. Decoupled Algorithm 1 (theta_dec = m(m-2)/(m-1)^2) adopts {g_{i,0}}
            theta_dec = Fraction(m * (m - 2), (m - 1) * (m - 1))
            if theta_dec * vk0 <= vk1:
                raise ValueError(f"Decoupled upgrade failed at n={n}, m={m}")

            # 7. Decoupled halts on charity Q U {g_{i,1}, g_{i,2}}
            if theta_dec * (vk1 + vk2) >= vk0:
                raise ValueError(f"Decoupled halt failed at n={n}, m={m}")

            # 8. Decoupled FEF1 margin == 3*n*m > 0 and (1 - 1/(m-1))-FEFx holds
            dec_margin = vk0 - (k - 1) * vq
            if dec_margin != 3 * n * m or dec_margin <= 0:
                raise ValueError(f"Decoupled FEF1 margin mismatch at n={n}, m={m}")
            if Fraction(vk0, 1) <= Fraction(m - 2, m - 1) * k * vq:
                raise ValueError(f"Decoupled FEFx failed at n={n}, m={m}")

            sep_cases += 1

    print(f"MULTIAGENT_SEP_PASS sep_cases={sep_cases} sharp_cases={sharp_cases}")


def check_heterogeneous_general_eta_tightness():
    # Proposition 2: For n >= 1, k >= 1, eta = a/d in [0, 1), and heterogeneous
    # rational spreads R_i = p_i / q_i >= 1 (p_i >= q_i >= 1):
    # v_i(g) = d * q_i on Z (and outside A_i), v_i(g) = d * p_i on A_i,
    # |A_i| = s_i = ceil((d - a) * q_i * k / (d * p_i)).
    # Verify:
    # - Global spread on M is exactly R_i = p_i / q_i
    # - v_i(A_i) >= (1 - eta) * v_i(Z)
    # - m = k + sum(s_i) < (1 + (1 - eta) * sum(1/R_i)) * k + n
    # - Exact equality when d * p_i divides (d - a) * q_i * k for all i
    # - Individual sharpness: s_i - 1 strictly violates v_i(A_i) >= (1 - eta) * v_i(Z)
    het_cases = 0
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
            for k in (1, 3, 6, 10, 15):
                sizes = []
                for r_i in rs:
                    p_i = r_i.numerator
                    q_i = r_i.denominator
                    s_i = ceil_div((d - a) * q_i * k, d * p_i)
                    sizes.append(s_i)

                    # Global spread check
                    v_min = d * q_i
                    v_max = d * p_i
                    if Fraction(v_max, v_min) != r_i:
                        raise ValueError("Global spread mismatch")

                    # Feasibility/conservation check: v_i(A_i) >= (1-eta)*v_i(Z)
                    vi_ai = s_i * v_max
                    vi_z = k * v_min
                    if Fraction(vi_ai, 1) < (1 - eta) * vi_z:
                        raise ValueError("Bundle value below (1-eta)*v_i(Z)")

                    # Individual sharpness: s_i - 1 fails
                    if s_i >= 1:
                        vi_ai_minus = (s_i - 1) * v_max
                        if Fraction(vi_ai_minus, 1) >= (1 - eta) * vi_z:
                            raise ValueError("Individual sharpness failed")

                m_total = k + sum(sizes)
                # Avoid '/' operator in AST: compute sum(q_i / p_i) using Fraction(r.denominator, r.numerator)
                inv_sum = sum(Fraction(r_i.denominator, r_i.numerator) for r_i in rs)
                lb = k * (1 + (1 - eta) * inv_sum)
                if Fraction(m_total, 1) < lb or Fraction(m_total, 1) >= lb + n:
                    raise ValueError("Total goods outside [lb, lb + n)")
                if Fraction(m_total, 1) == lb:
                    exact_eq_cases += 1
                het_cases += 1

    # Also verify exact equality family explicitly: k = lcm-aligned, eta = 1/4, R = (3/2, 3/1, 9/4)
    eta_ex = Fraction(1, 4)
    rs_ex = [Fraction(3, 2), Fraction(3, 1), Fraction(9, 4)]
    k_ex = 12
    a_ex, d_ex = eta_ex.numerator, eta_ex.denominator
    sizes_ex = [ceil_div((d_ex - a_ex) * r.denominator * k_ex, d_ex * r.numerator) for r in rs_ex]
    m_ex = k_ex + sum(sizes_ex)
    inv_sum_ex = sum(Fraction(r.denominator, r.numerator) for r in rs_ex)
    lb_ex = k_ex * (1 + (1 - eta_ex) * inv_sum_ex)
    if Fraction(m_ex, 1) != lb_ex:
        raise ValueError("Explicit exact equality family failed")
    exact_eq_cases += 1

    print(f"HET_TIGHTNESS_PASS het_cases={het_cases} exact_eq={exact_eq_cases}")


def check_negative_controls():
    # 1. m = 6n gives negative coupled FEF1 gap (-3n < 0) for n = 1, 2, 3
    for n in (1, 2, 3):
        m = 6 * n
        gap = m * m - (6 * n + 1) * m + 3 * n
        if gap >= 0:
            raise ValueError("neg_ctrl_m_6n failed")

    # 2. Reducing s_i by 1 in Proposition 2 violates v_i(A_i) >= (1-eta)*v_i(Z)
    eta = Fraction(1, 5)
    r_i = Fraction(5, 2)
    k = 7
    s_i = ceil_div((eta.denominator - eta.numerator) * r_i.denominator * k, eta.denominator * r_i.numerator)
    if Fraction((s_i - 1) * eta.denominator * r_i.numerator, 1) >= (1 - eta) * k * eta.denominator * r_i.denominator:
        raise ValueError("neg_ctrl_reduced_bundle failed")

    print("NEG_CTRL_V105_PASS count=2")


if __name__ == "__main__":
    check_multiagent_universal_separation()
    check_heterogeneous_general_eta_tightness()
    check_negative_controls()
    print("ALL_FEF1_V105_VERIFIED")
