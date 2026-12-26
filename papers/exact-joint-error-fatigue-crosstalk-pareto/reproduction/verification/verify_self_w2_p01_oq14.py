import sys


def delta_cost(alpha_p, beta_p, x):
    return alpha_p + beta_p * (2 * x + 1)


def quad_cost(h, alpha, beta):
    total = 0
    for p in range(len(h)):
        x = h[p]
        total += alpha[p] * x + beta[p] * x * x
    return total


def axis_totals(h, axis_of):
    totals = {}
    for p, cnt in enumerate(h):
        ax = axis_of[p]
        totals[ax] = totals.get(ax, 0) + cnt
    return totals


def r_axis_min(h, axis_of):
    mu = sum(h)
    totals = axis_totals(h, axis_of)
    hmax = max(totals.values()) if totals else 0
    val = 2 * hmax - mu - 1
    return val if val > 0 else 0


def r_plaq_min(h):
    mu = sum(h)
    hmax = max(h) if h else 0
    val = 2 * hmax - mu - 1
    return val if val > 0 else 0


def cap_u(mu, r_budget):
    # floor((mu + r_budget + 1) / 2) without division operator
    q, _ = divmod(mu + r_budget + 1, 2)
    return q


def unconstrained_kkt(mu, alpha, beta):
    h = [0] * len(alpha)
    for _ in range(mu):
        p_best = min(range(len(alpha)), key=lambda p: (delta_cost(alpha[p], beta[p], h[p]), p))
        h[p_best] += 1
    return h


def two_block_kkt(mu, alpha, beta, axis_of, a_star, t_migrate):
    """Exact Theorem 1 construction: migrate t_migrate hits out of a_star."""
    h = unconstrained_kkt(mu, alpha, beta)
    in_star = [p for p in range(len(h)) if axis_of[p] == a_star]
    out_star = [p for p in range(len(h)) if axis_of[p] != a_star]
    deltas = []
    for _ in range(t_migrate):
        i_best = max(
            [p for p in in_star if h[p] > 0],
            key=lambda p: (delta_cost(alpha[p], beta[p], h[p] - 1), -p),
        )
        j_best = min(
            out_star,
            key=lambda p: (delta_cost(alpha[p], beta[p], h[p]), p),
        )
        step_delta = delta_cost(alpha[j_best], beta[j_best], h[j_best]) - delta_cost(
            alpha[i_best], beta[i_best], h[i_best] - 1
        )
        h[i_best] -= 1
        h[j_best] += 1
        deltas.append(step_delta)
    return h, deltas


def all_compositions(mu, num_parts):
    res = []

    def rec(rem, idx, cur):
        if idx == num_parts - 1:
            res.append(tuple(cur + [rem]))
            return
        for x in range(rem + 1):
            rec(rem - x, idx + 1, cur + [x])

    rec(mu, 0, [])
    return res


def exhaustive_pareto_cost(comps, alpha, beta, axis_of, r_budget):
    best_c = None
    best_h = None
    for h in comps:
        if r_axis_min(h, axis_of) <= r_budget:
            c = quad_cost(h, alpha, beta)
            if best_c is None or c < best_c:
                best_c = c
                best_h = h
    return best_c, best_h


def main():
    args = sys.argv[1:]
    unknown = [a for a in args if a != "--negative"]
    if unknown:
        sys.stderr.write("ERROR: unrecognized argument(s): " + " ".join(unknown) + "\n")
        sys.exit(2)
    neg_mode = "--negative" in args

    # First 3 are the exact forced-repeat optima from the earlier cost-model benchmark.
    # Next 3 exercise heterogeneous (alpha, beta), tied unconstrained optima (delta_1=0),
    # and a 3-plaquette-in-one-axis case.
    cases = [
        ("oq10_hetero_a_5_4", 5, (1, 3, 6, 8), (1, 1, 1, 1), (0, 0, 1, 1)),
        ("oq10_skew_7_4", 7, (1, 10, 12, 15), (1, 1, 1, 1), (0, 0, 1, 1)),
        ("oq10_steep_6_4", 6, (2, 2, 2, 2), (1, 2, 4, 8), (0, 0, 0, 1)),
        ("hetero_ab_7_3", 7, (1, 2, 9), (1, 2, 1), (0, 0, 1)),
        ("hetero_ab_6_4_two_axes", 6, (0, 1, 7, 9), (2, 1, 1, 2), (0, 0, 1, 1)),
        ("hetero_ab_8_4_skew", 8, (0, 2, 10, 14), (1, 1, 2, 1), (0, 0, 0, 1)),
    ]

    passed = 0
    failed = 0
    total_comps = 0
    total_r_checks = 0

    for name, mu, alpha, beta, axis_of in cases:
        h0 = unconstrained_kkt(mu, alpha, beta)
        c0 = quad_cost(h0, alpha, beta)
        r0 = r_axis_min(h0, axis_of)
        totals0 = axis_totals(h0, axis_of)
        a_star = max(totals0.keys(), key=lambda a: (totals0[a], -a))
        h_star0 = totals0[a_star]
        u0 = cap_u(mu, 0)
        t0 = h_star0 - u0
        if t0 < 0:
            t0 = 0

        comps = all_compositions(mu, len(alpha))
        total_comps += len(comps)

        ok = True
        prev_delta = 0
        frontier = []
        for t in range(t0 + 1):
            ht, deltas = two_block_kkt(mu, alpha, beta, axis_of, a_star, t)
            ct = quad_cost(ht, alpha, beta)
            rt = r_axis_min(ht, axis_of)
            rpt = r_plaq_min(ht)
            d_last = deltas[-1] if t >= 1 else 0
            # Check discrete convexity: 0 <= delta_1 <= delta_2 <= ... <= delta_{t0}
            if t >= 1:
                if d_last < 0 or (t >= 2 and d_last < prev_delta):
                    ok = False
                prev_delta = d_last
            # Check 2-for-1 repeat drop: R_axis_min(h^(t)) == max(0, r0 - 2*t)
            expected_rt = r0 - 2 * t
            if expected_rt < 0:
                expected_rt = 0
            if neg_mode and name == "oq10_hetero_a_5_4" and t == 1:
                expected_rt = r0 - 1  # intentional wrong 1-for-1 claim
            if rt != expected_rt:
                ok = False
            frontier.append((t, ht, ct, rt, rpt, ct - c0, d_last))

        # Verify every integer repeat budget R in 0..r0 against exhaustive enumeration
        for r_budget in range(r0 + 1):
            total_r_checks += 1
            u_r = cap_u(mu, r_budget)
            t_req = h_star0 - u_r
            if t_req < 0:
                t_req = 0
            if neg_mode and name == "oq10_skew_7_4" and r_budget == 0:
                t_req = t0 - 1  # intentional under-migration negative control
            pred_c = frontier[t_req][2]
            exh_c, _ = exhaustive_pareto_cost(comps, alpha, beta, axis_of, r_budget)
            if pred_c != exh_c:
                ok = False

        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        else:
            failed += 1
        zero_pt = frontier[-1]
        sys.stdout.write(
            f"{status} {name} mu={mu} h0={tuple(h0)} C0={c0} R0={r0} "
            f"U0={u0} t0={t0} h_zero={tuple(zero_pt[1])} C_zero={zero_pt[2]} "
            f"dC_zero={zero_pt[5]} comps={len(comps)}\n"
        )
        for t, ht, ct, rt, rpt, dc, dl in frontier:
            sys.stdout.write(
                f"  STEP t={t} h={tuple(ht)} C={ct} dC={dc} jump={dl} R_axis={rt} R_plaq={rpt}\n"
            )

    sys.stdout.write(
        f"SUMMARY PASSED={passed} FAILED={failed} COMPOSITIONS={total_comps} R_CHECKS={total_r_checks}\n"
    )
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
