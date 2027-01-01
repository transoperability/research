#!/usr/bin/env python3
"""Pure-rational exact verifier for beta-FEFx and FEF1 spread conservation and exact FEF1 vs (1 - 1/(m-1))-FEFx separation."""

from fractions import Fraction


def ceil_frac(q):
    quot, rem = divmod(q.numerator, q.denominator)
    return quot + (1 if rem > 0 else 0)


def check_beta_fefx_spread(n, k, spreads, beta):
    # Verify m >= k + sum ceil(beta * k / R_i) >= (1 + beta * sum 1/R_i) * k
    # and pure-integer tightness construction
    s_list = [ceil_frac(beta * k * Fraction(q_i, p_i)) for p_i, q_i in spreads]
    m = k + sum(s_list)
    rhs = (1 + beta * sum(Fraction(q_i, p_i) for p_i, q_i in spreads)) * k
    if Fraction(m) < rhs:
        raise ValueError(f"target-FEFx spread bound failed: m={m} < rhs={rhs}")

    # Pure-integer scaling by beta.denominator
    den = beta.denominator
    num = beta.numerator
    for idx, (p_i, q_i) in enumerate(spreads):
        v_a = s_list[idx] * den * p_i
        v_z = k * den * q_i
        if v_a < beta * v_z:
            raise ValueError(f"Agent {idx}: v_a={v_a} < target*v_z={beta * v_z}")
        if s_list[idx] >= 1:
            v_a_minus = (s_list[idx] - 1) * den * p_i
            if v_a_minus >= beta * v_z:
                raise ValueError(f"Agent {idx}: s_i={s_list[idx]} not sharp")
    return m


def check_fef1_vs_fefx_separation(n, k, spreads):
    # FEF1 spread construction: s_i = ceil((k - 1) * q_i / p_i)
    s_list = [ceil_frac(Fraction((k - 1) * q_i, p_i)) for p_i, q_i in spreads]
    m = k + sum(s_list)
    if m <= 2:
        raise ValueError(f"Need m >= 3, got {m}")
    beta_dec = Fraction(m - 2, m - 1)

    fef1_ok = 0
    fefx_fail = 0
    for idx, (p_i, q_i) in enumerate(spreads):
        v_a = s_list[idx] * p_i
        v_z_minus_max = (k - 1) * q_i
        v_z = k * q_i
        if v_a < v_z_minus_max:
            raise ValueError(f"Agent {idx}: FEF1 failed: {v_a} < {v_z_minus_max}")
        if s_list[idx] >= 1 and (s_list[idx] - 1) * p_i >= v_z_minus_max:
            raise ValueError(f"Agent {idx}: FEF1 bundle size {s_list[idx]} not sharp")
        fef1_ok += 1
        if v_a < beta_dec * v_z:
            fefx_fail += 1

    if k < m - 1 and fefx_fail == 0:
        raise ValueError(f"Expected at least one (1-1/(m-1))-FEFx failure when k={k} < m-1={m-1}")
    return m, fef1_ok, fefx_fail


def check_boundary_equality_case():
    # At k = m - 1 (e.g., n=1, k=3, R=2 -> s_0 = ceil(2/2) = 1, m = 4 = k+1):
    # (1 - 1/(m-1)) * k = (2/3)*3 = 2 = k - 1, so FEF1 and (1-1/(m-1))-FEFx coincide!
    s_0 = ceil_frac(Fraction(2, 2))
    m = 3 + s_0
    if m != 4:
        raise ValueError(f"Expected m=4, got {m}")
    v_a = s_0 * 2
    v_z = 3 * 1
    beta_dec = Fraction(m - 2, m - 1)
    if v_a != (3 - 1) * 1 or v_a != beta_dec * v_z:
        raise ValueError("Boundary k=m-1 equality check failed")
    return 1


def main():
    beta_cases = 0
    for k in (3, 5, 8):
        for beta in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(5, 6)):
            for spreads in (
                [(1, 1)],
                [(2, 1), (3, 2)],
                [(1, 1), (3, 2), (5, 3)],
                [(4, 1), (5, 2), (7, 3), (3, 1)],
            ):
                check_beta_fefx_spread(len(spreads), k, spreads, beta)
                beta_cases += 1

    sep_cases = 0
    total_fefx_failures = 0
    sep_configs = [
        (1, 3, [(1, 1)]),
        (1, 4, [(1, 1)]),
        (1, 5, [(2, 1)]),
        (1, 7, [(3, 2)]),
        (2, 4, [(1, 1), (3, 2)]),
        (2, 5, [(2, 1), (2, 1)]),
        (3, 4, [(1, 1), (1, 1), (3, 2)]),
        (3, 7, [(3, 1), (2, 1), (3, 2)]),
        (4, 6, [(1, 1), (5, 2), (5, 3), (2, 1)]),
        (4, 9, [(2, 1), (4, 1), (3, 2), (5, 2)]),
    ]
    for n, k, spreads in sep_configs:
        _, _, f_cnt = check_fef1_vs_fefx_separation(n, k, spreads)
        sep_cases += 1
        total_fefx_failures += f_cnt

    eq_ctrl = check_boundary_equality_case()
    print(
        f"SPREAD_VS_FEFX_PASS beta_cases={beta_cases} "
        f"sep_cases={sep_cases} fefx_failures={total_fefx_failures} eq_ctrl={eq_ctrl}"
    )


if __name__ == "__main__":
    main()
