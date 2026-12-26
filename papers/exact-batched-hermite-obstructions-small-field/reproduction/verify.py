#!/usr/bin/env python3
"""Exact pure-integer verifier for batched Hermite quotient checks and ring obstructions."""

import sys
from itertools import combinations


def trim(coefficients, modulus):
    values = [value % modulus for value in coefficients]
    while values and values[-1] == 0:
        values.pop()
    return values


def add(left, right, modulus):
    values = [0] * max(len(left), len(right))
    for coeffs in (left, right):
        for index, value in enumerate(coeffs):
            values[index] += value
    return trim(values, modulus)


def scale(poly, multiplier, modulus):
    return trim([multiplier * value for value in poly], modulus)


def mul(left, right, modulus):
    if not left or not right:
        return []
    values = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            values[i + j] += x * y
    return trim(values, modulus)


def evaluate(poly, point, modulus):
    value = 0
    for coefficient in reversed(poly):
        value = (value * point + coefficient) % modulus
    return value


def taylor_shift(poly, shift, modulus):
    """Compute P(shift + T) in R[T] using Horner expansion (exact Hasse derivatives)."""
    res = []
    for coeff in reversed(poly):
        res = add(mul(res, [shift, 1], modulus), [coeff], modulus)
    return res


def series_inv_mod_tm(poly_t, m, modulus):
    """Invert poly_t(T) modulo T^m given poly_t[0] is a unit mod modulus."""
    a0 = poly_t[0] % modulus if poly_t else 0
    if a0 == 0:
        raise ValueError("series not invertible mod T^m")
    inv_a0 = pow(a0, -1, modulus)
    inv = [inv_a0]
    for k in range(1, m):
        acc = 0
        for j in range(1, min(k + 1, len(poly_t))):
            acc = (acc + poly_t[j] * inv[k - j]) % modulus
        inv.append((-acc * inv_a0) % modulus)
    return trim(inv, modulus)


def lagrange(points, values, modulus):
    if len(set(points)) != len(points):
        raise ValueError("evaluation points must be distinct")
    remainder = []
    divisor = [1]
    for index, (point, value) in enumerate(zip(points, values)):
        basis = [1]
        for other_index, other in enumerate(points):
            if other_index != index:
                basis = mul(basis, [-other, 1], modulus)
        remainder = add(
            remainder,
            scale(basis, value * pow(evaluate(basis, point, modulus), -1, modulus), modulus),
            modulus,
        )
        divisor = mul(divisor, [-point, 1], modulus)
    return remainder, divisor


def divided_update(points, values, modulus):
    remainder, basis = [], [1]
    for point, value in zip(points, values):
        factor = (value - evaluate(remainder, point, modulus)) * pow(
            evaluate(basis, point, modulus), -1, modulus
        )
        remainder = add(remainder, scale(basis, factor, modulus), modulus)
        basis = mul(basis, [-point, 1], modulus)
    return remainder


def hermite_hasse(poly, specs, modulus):
    """Build unique R (deg < sum m_r) matching Hasse derivatives P^{[j]}(z_r) for 0 <= j < m_r."""
    pts = [z % modulus for z, _ in specs]
    if len(set(pts)) != len(pts):
        raise ValueError("base points in Hermite specs must be distinct")
    remainder = []
    divisor = [1]
    for z, m in specs:
        diff_t = taylor_shift(add(poly, scale(remainder, -1, modulus), modulus), z, modulus)[:m]
        div_t = taylor_shift(divisor, z, modulus)[:m]
        inv_div_t = series_inv_mod_tm(div_t, m, modulus)
        h_t = mul(diff_t, inv_div_t, modulus)[:m]
        h_x = taylor_shift(h_t, (-z) % modulus, modulus)
        remainder = add(remainder, mul(divisor, h_x, modulus), modulus)
        lin_m = [1]
        for _ in range(m):
            lin_m = mul(lin_m, [-z, 1], modulus)
        divisor = mul(divisor, lin_m, modulus)
    return remainder, divisor


def vanishing_from_specs(specs, modulus):
    divisor = [1]
    for z, m in specs:
        for _ in range(m):
            divisor = mul(divisor, [-z, 1], modulus)
    return divisor


def poly_divmod(poly, divisor, modulus):
    dividend = poly[:]
    if not divisor:
        raise ValueError("zero divisor")
    inv_lead = pow(divisor[-1], -1, modulus)
    quotient = [0] * max(0, len(dividend) + 1 - len(divisor))
    while len(dividend) >= len(divisor):
        degree = len(dividend) - len(divisor)
        coeff = (dividend[-1] * inv_lead) % modulus
        quotient[degree] = coeff
        dividend = add(dividend, [0] * degree + scale(divisor, -coeff, modulus), modulus)
    return trim(quotient, modulus), dividend


def divide_exact(poly, divisor, modulus):
    q, rem = poly_divmod(poly, divisor, modulus)
    if rem:
        raise ValueError("nonzero division remainder")
    return q


def synthetic(poly, point, modulus):
    state = 0
    outputs = []
    for coefficient in reversed(poly):
        state = (coefficient + point * state) % modulus
        outputs.append(state)
    if outputs and outputs[-1] != 0:
        raise ValueError("nonzero synthetic remainder")
    return trim(list(reversed(outputs[:-1])), modulus)


def gcd_int(a, b):
    x = abs(a)
    y = abs(b)
    while y != 0:
        x, y = y, x % y
    return x


def run_negative_controls(p101, n15, z_cancel, p_cancel, r_tilde_101, z_full_101, comp_101, polys_101, honest_r_101, p_r15):
    neg_flags = []

    # Negative control 1: Dishonest batched claim at non-root gamma=1 rejected
    neg1 = False
    f_bad_1 = []
    g_pow = 1
    for p_l, rt_l in zip(p_cancel, r_tilde_101):
        f_bad_1 = add(f_bad_1, scale(add(p_l, scale(rt_l, -1, p101), p101), g_pow, p101), p101)
        g_pow = (g_pow * 1) % p101
    try:
        divide_exact(f_bad_1, z_cancel, p101)
    except ValueError:
        neg1 = True
    neg_flags.append(neg1)

    # Negative control 2: Insufficient complementary factor C_l fails Z_S divisibility
    neg2 = False
    c0_short = divide_exact(comp_101[0], [-4, 1], p101)
    f_short = mul(c0_short, add(polys_101[0], scale(honest_r_101[0], -1, p101), p101), p101)
    try:
        divide_exact(f_short, z_full_101, p101)
    except ValueError:
        neg2 = True
    neg_flags.append(neg2)

    # Negative control 3: Duplicate points rejected in distinct-point Lagrange mode
    neg3 = False
    try:
        lagrange([4, 4], [7, 7], p101)
    except ValueError:
        neg3 = True
    neg_flags.append(neg3)

    # Negative control 4: Zero-divisor difference (3 - 0) in Z/15Z fails Hermite series inversion
    neg4 = False
    try:
        hermite_hasse(p_r15, [(0, 1), (3, 1)], n15)
    except ValueError:
        neg4 = True
    neg_flags.append(neg4)

    return neg_flags


def main() -> None:
    args = sys.argv[1:]
    if args not in ([], ["--negative"]):
        print("usage: verify.py [--negative]", file=sys.stderr)
        raise SystemExit(2)
    negative_only = (args == ["--negative"])

    p101 = 101
    p5 = 5
    p7 = 7
    p2 = 2
    n15 = 15

    full_specs_101 = [(1, 3), (2, 2), (4, 2)]
    z_full_101 = vanishing_from_specs(full_specs_101, p101)
    sub_specs_101 = [
        [(1, 3), (2, 1)],
        [(2, 2), (4, 2)],
        [(1, 2), (4, 1)],
    ]
    polys_101 = [
        [5, 11, 23, 37, 41, 59, 17, 3, 9],
        [12, 44, 7, 88, 19, 61, 2, 53],
        [99, 1, 2, 3, 4, 5, 6, 7],
    ]
    honest_r_101 = []
    honest_q_101 = []
    comp_101 = []
    for p_l, s_l in zip(polys_101, sub_specs_101):
        r_l, v_l = hermite_hasse(p_l, s_l, p101)
        c_l = divide_exact(z_full_101, v_l, p101)
        q_l = divide_exact(add(p_l, scale(r_l, -1, p101), p101), v_l, p101)
        honest_r_101.append(r_l)
        honest_q_101.append(q_l)
        comp_101.append(c_l)

    s_cancel = [(1, 1), (3, 1)]
    z_cancel = vanishing_from_specs(s_cancel, p101)
    p_cancel = [[2, 5, 11], [7, 13, 19], [3, 9, 27]]
    r_cancel = [hermite_hasse(p_l, s_cancel, p101)[0] for p_l in p_cancel]
    d_poly = [1]
    errs_101 = [32, 75, 1]
    r_tilde_101 = [add(r_l, scale(d_poly, -e_l, p101), p101) for r_l, e_l in zip(r_cancel, errs_101)]
    p_r15 = [2, 4, 7, 11, 13]

    if negative_only:
        neg_flags = run_negative_controls(
            p101, n15, z_cancel, p_cancel, r_tilde_101, z_full_101, comp_101, polys_101, honest_r_101, p_r15
        )
        caught = sum(1 for flag in neg_flags if flag)
        print(f"STATUS=REJECTED negative_controls={caught}/{len(neg_flags)}")
        raise SystemExit(1)

    # Baseline check 1: All 5,824 distinct-point cases over F_101
    cases = 0
    for length in range(8):
        for seed in range(13):
            polynomial = trim([(seed * (i + 1) ** 2 + i ** 3 - 4 * i) % p101 for i in range(length)], p101)
            for size in range(1, 5):
                for points in combinations(range(6), size):
                    values = [evaluate(polynomial, point, p101) for point in points]
                    remainder, divisor = lagrange(points, values, p101)
                    newton = divided_update(points, values, p101)
                    quotient = divide_exact(add(polynomial, scale(remainder, -1, p101), p101), divisor, p101)
                    second = add(polynomial, scale(newton, -1, p101), p101)
                    for point in points:
                        second = synthetic(second, point, p101)
                    if (
                        newton != remainder
                        or quotient != second
                        or len(remainder) > size
                        or add(remainder, mul(divisor, quotient, p101), p101) != polynomial
                        or [evaluate(remainder, point, p101) for point in points] != values
                    ):
                        raise SystemExit("baseline distinct disagreement")
                    cases += 1

    # Positive control 1: Multi-polynomial BDFG batched Hermite openings over F_101 and F_5
    batched_cases = 0
    for p_l, r_l, q_l, s_l in zip(polys_101, honest_r_101, honest_q_101, sub_specs_101):
        sec_l = add(p_l, scale(r_l, -1, p101), p101)
        for z_pt, m_pt in s_l:
            for _ in range(m_pt):
                sec_l = synthetic(sec_l, z_pt, p101)
        if q_l != sec_l:
            raise SystemExit("synthetic quotient mismatch in batched check")

    for gamma in (0, 1, 7, 19, 42, 100):
        f_gamma = []
        expected_q = []
        g_pow = 1
        for p_l, r_l, c_l, q_l in zip(polys_101, honest_r_101, comp_101, honest_q_101):
            term = mul(c_l, add(p_l, scale(r_l, -1, p101), p101), p101)
            f_gamma = add(f_gamma, scale(term, g_pow, p101), p101)
            expected_q = add(expected_q, scale(q_l, g_pow, p101), p101)
            g_pow = (g_pow * gamma) % p101
        q_gamma = divide_exact(f_gamma, z_full_101, p101)
        if q_gamma != expected_q:
            raise SystemExit("batched quotient mismatch over F_101")
        batched_cases += 1

    full_specs_5 = [(2, 6), (4, 2)]
    z_full_5 = vanishing_from_specs(full_specs_5, p5)
    sub_specs_5 = [[(2, 6)], [(2, 3), (4, 2)]]
    polys_5 = [[1, 2, 3, 4, 1, 3, 2, 4, 1], [4, 0, 3, 2, 1, 4, 2, 1]]
    honest_r_5, honest_q_5, comp_5 = [], [], []
    for p_l, s_l in zip(polys_5, sub_specs_5):
        r_l, v_l = hermite_hasse(p_l, s_l, p5)
        c_l = divide_exact(z_full_5, v_l, p5)
        q_l = divide_exact(add(p_l, scale(r_l, -1, p5), p5), v_l, p5)
        honest_r_5.append(r_l)
        honest_q_5.append(q_l)
        comp_5.append(c_l)
    for gamma in (1, 2, 3, 4):
        f_gamma, expected_q, g_pow = [], [], 1
        for p_l, r_l, c_l, q_l in zip(polys_5, honest_r_5, comp_5, honest_q_5):
            f_gamma = add(f_gamma, scale(mul(c_l, add(p_l, scale(r_l, -1, p5), p5), p5), g_pow, p5), p5)
            expected_q = add(expected_q, scale(q_l, g_pow, p5), p5)
            g_pow = (g_pow * gamma) % p5
        if divide_exact(f_gamma, z_full_5, p5) != expected_q:
            raise SystemExit("batched quotient mismatch over F_5")
        batched_cases += 1

    # Positive control 2: Exact batched obstruction & sharp (L-1)-root cancellation over F_101
    bad_gammas_101 = []
    for gamma in range(p101):
        f_claim = []
        g_pow = 1
        for p_l, rt_l in zip(p_cancel, r_tilde_101):
            f_claim = add(f_claim, scale(add(p_l, scale(rt_l, -1, p101), p101), g_pow, p101), p101)
            g_pow = (g_pow * gamma) % p101
        _, rem_claim = poly_divmod(f_claim, z_cancel, p101)
        expected_delta = scale(d_poly, ((gamma - 7) * (gamma - 19)) % p101, p101)
        if rem_claim != expected_delta:
            raise SystemExit("batched obstruction formula mismatch")
        if not rem_claim:
            bad_gammas_101.append(gamma)
    pos_cancel_101 = (bad_gammas_101 == [7, 19])

    # Positive control 3: Catastrophic L = q + 1 = 6 total collapse over F_5
    s_f5 = [(1, 1), (2, 1)]
    z_f5 = vanishing_from_specs(s_f5, p5)
    p_f5_list = [[1, 2, 3] for _ in range(6)]
    r_f5_list = [hermite_hasse(p_l, s_f5, p5)[0] for p_l in p_f5_list]
    errs_f5 = [0, 4, 0, 0, 0, 1]
    rt_f5_list = [add(r_l, scale([1], -e_l, p5), p5) for r_l, e_l in zip(r_f5_list, errs_f5)]
    f5_forged = 0
    for gamma in range(p5):
        f_claim = []
        g_pow = 1
        for p_l, rt_l in zip(p_f5_list, rt_f5_list):
            f_claim = add(f_claim, scale(add(p_l, scale(rt_l, -1, p5), p5), g_pow, p5), p5)
            g_pow = (g_pow * gamma) % p5
        _, rem_claim = poly_divmod(f_claim, z_f5, p5)
        if not rem_claim:
            f5_forged += 1
    pos_f5_collapse = (f5_forged == 5)

    # Positive control 4: Commutative ring Z/15Z unit regime, zero-divisor kernels, and 5*gamma counterexample
    r_unit, v_unit = hermite_hasse(p_r15, [(1, 2), (2, 1), (3, 1)], n15)
    q_unit = divide_exact(add(p_r15, scale(r_unit, -1, n15), n15), v_unit, n15)
    pos_ring_unit = (add(r_unit, mul(v_unit, q_unit, n15), n15) == p_r15)

    kern_03 = 0
    kern_05 = 0
    for a0 in range(n15):
        for a1 in range(n15):
            u_poly = trim([a0, a1], n15)
            if evaluate(u_poly, 0, n15) == 0 and evaluate(u_poly, 3, n15) == 0:
                kern_03 += 1
            if evaluate(u_poly, 0, n15) == 0 and evaluate(u_poly, 5, n15) == 0:
                kern_05 += 1
    ring_bad = [g for g in range(n15) if (5 * g) % n15 == 0]
    pos_ring_zd = (
        kern_03 == gcd_int(3 - 0, n15) == 3
        and kern_05 == gcd_int(5 - 0, n15) == 5
        and ring_bad == [0, 3, 6, 9, 12]
    )

    # Positive control 5: Post-release review scope checks
    # 5a: F_7, S={1,2,3}, L=3, S_l={l}: max bad challenges = 1 (< L-1=2)
    z_f7 = vanishing_from_specs([(1, 1), (2, 1), (3, 1)], p7)
    c_f7 = [divide_exact(z_f7, [-l, 1], p7) for l in (1, 2, 3)]
    max_bad_f7 = 0
    for d1 in range(p7):
        for d2 in range(p7):
            for d3 in range(p7):
                if (d1, d2, d3) == (0, 0, 0):
                    continue
                bad_cnt = 0
                for g in range(p7):
                    delta = []
                    gp = 1
                    for cl, dl in zip(c_f7, (d1, d2, d3)):
                        delta = add(delta, scale(cl, (gp * dl) % p7, p7), p7)
                        gp = (gp * g) % p7
                    if not delta:
                        bad_cnt += 1
                if bad_cnt > max_bad_f7:
                    max_bad_f7 = bad_cnt

    # 5b: F_2, L=3, S={0,1}, S_1={0}, S_2={1}, S_3={0}: no dishonest tuple vanishes on all of F_2
    z_f2 = vanishing_from_specs([(0, 1), (1, 1)], p2)
    c_f2 = [divide_exact(z_f2, [0, 1], p2), divide_exact(z_f2, [-1, 1], p2), divide_exact(z_f2, [0, 1], p2)]
    f2_total_found = False
    for d1 in range(p2):
        for d2 in range(p2):
            for d3 in range(p2):
                if (d1, d2, d3) == (0, 0, 0):
                    continue
                all_zero = True
                for g in range(p2):
                    delta = []
                    gp = 1
                    for cl, dl in zip(c_f2, (d1, d2, d3)):
                        delta = add(delta, scale(cl, (gp * dl) % p2, p2), p2)
                        gp = (gp * g) % p2
                    if delta:
                        all_zero = False
                if all_zero:
                    f2_total_found = True

    # 5c: Z/15Z lift of F_5 ({0,1,2,3,4}) has 2 roots of 5*gamma; smallest prime p=3 ({0,1,2}) has unit differences
    lift_p5_bad = [g for g in range(5) if (5 * g) % n15 == 0]
    lift_p3_units = all(gcd_int(b - a, n15) == 1 for a, b in combinations(range(3), 2))
    lift_p3_bad = [g for g in range(3) if (5 * g) % n15 == 0]

    pos_scope_checks = (
        max_bad_f7 == 1
        and (not f2_total_found)
        and lift_p5_bad == [0, 3]
        and lift_p3_units
        and lift_p3_bad == [0]
    )

    neg_flags = run_negative_controls(
        p101, n15, z_cancel, p_cancel, r_tilde_101, z_full_101, comp_101, polys_101, honest_r_101, p_r15
    )

    pos_flags = [
        batched_cases == 10,
        pos_cancel_101,
        pos_f5_collapse,
        pos_ring_unit and pos_ring_zd,
        pos_scope_checks,
    ]
    sharpness_count = sum(1 for flag in (pos_cancel_101, pos_f5_collapse) if flag)
    overall = (cases == 5824) and all(pos_flags) and all(neg_flags)
    if not overall:
        raise SystemExit(1)

    print(
        f"BATCHED_HERMITE_PASS baseline_distinct={cases} batched_cases={batched_cases} "
        f"cancel_101={bad_gammas_101} f5_total_collapse={f5_forged}/5 "
        f"ring_z15_kernels={kern_03},{kern_05} ring_bad={ring_bad} "
        f"het_f7_max={max_bad_f7} lift_p5_bad={lift_p5_bad} "
        f"positive_controls={sum(1 for x in pos_flags if x)} "
        f"negative_controls={sum(1 for x in neg_flags if x)} "
        f"sharpness={sharpness_count}"
    )


if __name__ == "__main__":
    main()
