"""Exact rational verifier for L-Lipschitz and concave cost bounds on Figure 6."""
from fractions import Fraction


def eval_optimal_lipschitz_ramp(s, eta, lip):
    """Evaluate g1*(s) = max(1 - s, eta - L * (1 - s)) exactly."""
    left_val = Fraction(1) - s
    right_val = eta - lip * (Fraction(1) - s)
    if left_val >= right_val:
        return left_val
    return right_val


def check_lipschitz_theorem():
    eps_list = [Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(1, 1)]
    lip_list = [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(5, 1), Fraction(10, 1)]
    opt = Fraction(1, 4)
    checked_pairs = 0
    grid_checks = 0

    for eps in eps_list:
        eta = Fraction(eps, 4)
        for lip in lip_list:
            delta = Fraction(eta, lip + Fraction(1, 1))
            knot = Fraction(1) - delta

            left_at_knot = Fraction(1) - knot
            right_at_knot = eta - lip * (Fraction(1) - knot)
            if left_at_knot != delta or right_at_knot != delta:
                raise RuntimeError("knot_continuity_failed")

            if eval_optimal_lipschitz_ramp(Fraction(1), eta, lip) != eta:
                raise RuntimeError("endpoint_welfare_failed")

            prev_s = Fraction(0)
            prev_val = eval_optimal_lipschitz_ramp(prev_s, eta, lip)
            if prev_val < delta:
                raise RuntimeError("positivity_failed")
            for idx in range(1, 21):
                cur_s = Fraction(idx, 20)
                cur_val = eval_optimal_lipschitz_ramp(cur_s, eta, lip)
                if cur_val < delta:
                    raise RuntimeError("positivity_failed")
                diff_val = cur_val - prev_val
                if diff_val < Fraction(0):
                    diff_val = -diff_val
                if diff_val > lip * (cur_s - prev_s):
                    raise RuntimeError("lipschitz_bound_failed")
                prev_s = cur_s
                prev_val = cur_val
                grid_checks += 1

            ramp_cost = Fraction(delta * eta, 2)
            expected_cost = Fraction(eps * eps, 32 * (lip + Fraction(1, 1)))
            expected_from_opt = Fraction(1, 8 * (lip + Fraction(1, 1))) * eps * eps * opt
            if ramp_cost != expected_cost or ramp_cost != expected_from_opt:
                raise RuntimeError("exact_cost_identity_failed")

            g2_side_triangle = Fraction(eta * eta, 2 * lip)
            if g2_side_triangle <= ramp_cost:
                raise RuntimeError("g2_alternative_lower_bound_failed")
            if Fraction(eta, lip) >= Fraction(1, 2):
                raise RuntimeError("half_interval_width_failed")

            checked_pairs += 1

    return checked_pairs, grid_checks


def check_concave_theorem():
    identity_points = 0
    for q in range(2, 21):
        for p in range(1, q + 1):
            t = Fraction(p, q)
            u_val = Fraction((Fraction(1) - t) * (Fraction(1) - t), t) + t
            lhs = (u_val + Fraction(2)) * (u_val + Fraction(2))
            rhs = Fraction(8) + Fraction(
                (Fraction(1) - Fraction(2) * t * t) * (Fraction(1) - Fraction(2) * t * t),
                t * t,
            )
            if lhs != rhs or lhs < Fraction(8):
                raise RuntimeError("concave_square_identity_failed")
            identity_points += 1

    r_upper = Fraction(1414214, 1000000)
    if r_upper * r_upper <= Fraction(2):
        raise RuntimeError("upper_convergent_invalid")

    eps_list = [Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(1, 1)]
    witness_count = 0
    for eps in eps_list:
        eta = Fraction(eps, 4)
        x_val = (r_upper - Fraction(1)) * eta
        a_val = Fraction(1) - x_val
        if a_val <= eta:
            raise RuntimeError("affine_intercept_order_failed")

        s_cross = Fraction(x_val, x_val + eta)
        left_area = Fraction(x_val * s_cross, 2)
        right_area = Fraction(eta * (Fraction(1) - s_cross), 2)
        total_cost = left_area + right_area
        expected_cost = Fraction(x_val * x_val + eta * eta, 2 * (x_val + eta))
        if total_cost != expected_cost:
            raise RuntimeError("affine_cost_formula_failed")

        ratio_to_eta = Fraction(total_cost, eta)
        sq_gap = (ratio_to_eta + Fraction(1)) * (ratio_to_eta + Fraction(1)) - Fraction(2)
        if sq_gap <= Fraction(0) or sq_gap >= Fraction(1, 1000000):
            raise RuntimeError("affine_witness_tightness_failed")

        witness_count += 1

    return identity_points, witness_count


def check_counterexamples():
    count = 0

    eps = Fraction(1, 10)
    eta = Fraction(eps, 4)
    lip = Fraction(2, 1)
    too_narrow = Fraction(eta, 2 * (lip + Fraction(1)))
    slope_too_steep = Fraction(eta - too_narrow, too_narrow)
    if slope_too_steep <= lip:
        raise RuntimeError("counterexample_1_failed")
    count += 1

    ramp_cost_l1 = Fraction(eta * eta, 4)
    concave_lower = Fraction(4, 10) * eta
    if ramp_cost_l1 >= concave_lower:
        raise RuntimeError("counterexample_2_failed")
    count += 1

    sub_lip = Fraction(1, 2)
    f1_drop = Fraction(1) - Fraction(0)
    if f1_drop <= sub_lip:
        raise RuntimeError("counterexample_3_failed")
    count += 1

    return count


def main():
    pairs, grid_checks = check_lipschitz_theorem()
    id_pts, witnesses = check_concave_theorem()
    cex = check_counterexamples()
    print(
        f"LIPSCHITZ_CONCAVE_FIG6_VERIFIED pairs={pairs} grid_checks={grid_checks} "
        f"identity_points={id_pts} witnesses={witnesses} counterexamples={cex}"
    )


if __name__ == "__main__":
    main()
