import sys


def delta_cost(alpha_p, beta_p, x):
    return alpha_p + beta_p * (2 * x + 1)


def quad_cost(h, alpha, beta):
    total = 0
    for p in range(len(h)):
        x = h[p]
        total += alpha[p] * x + beta[p] * x * x
    return total


def group_totals(h, level_map):
    totals = {}
    for p, cnt in enumerate(h):
        g = level_map[p]
        totals[g] = totals.get(g, 0) + cnt
    return totals


def r_level_min(h, level_map):
    mu = sum(h)
    totals = group_totals(h, level_map)
    hmax = max(totals.values()) if totals else 0
    val = 2 * hmax - mu - 1
    return val if val > 0 else 0


def cap_u(mu, r_budget):
    q, _ = divmod(mu + r_budget + 1, 2)
    return q


def unconstrained_kkt(mu, alpha, beta):
    h = [0] * len(alpha)
    for _ in range(mu):
        p_best = min(range(len(alpha)), key=lambda p: (delta_cost(alpha[p], beta[p], h[p]), p))
        h[p_best] += 1
    return h


def is_refinement(fine_map, coarse_map):
    seen = {}
    for p in range(len(fine_map)):
        fg = fine_map[p]
        cg = coarse_map[p]
        if fg in seen and seen[fg] != cg:
            return False
        seen[fg] = cg
    return True


def laminar_chain_migrate(mu, alpha, beta, level_maps, budgets):
    """Bottom-up greedy migration along the unique nested dominant chain."""
    h = unconstrained_kkt(mu, alpha, beta)
    num_levels = len(level_maps)
    u_caps = [cap_u(mu, r) for r in budgets]

    # Collect violating nodes (level_idx, node_id, member_tuple, effective_cap)
    # Process strictly from coarsest (0) to finest (L-1) for top-down effective cap tightening,
    # then reverse to migrate strictly bottom-up (finest to coarsest).
    chain = []
    for lv in range(num_levels):
        totals = group_totals(h, level_maps[lv])
        g_star = max(totals.keys(), key=lambda g: (totals[g], -g))
        if totals[g_star] > u_caps[lv]:
            members = tuple(p for p in range(len(alpha)) if level_maps[lv][p] == g_star)
            chain.append((lv, g_star, members, u_caps[lv]))

    # Verify nestedness (Lemma 1 laminar chain property)
    for idx in range(len(chain) - 1):
        outer = set(chain[idx][2])
        inner = set(chain[idx + 1][2])
        if not inner.issubset(outer):
            return None, None, False

    # Effective caps tightened top-down: W_r = min_{s <= r} U_{i_s}
    tight_chain = []
    cur_min = None
    for lv, g_star, members, u_lv in chain:
        if cur_min is None or u_lv < cur_min:
            cur_min = u_lv
        tight_chain.append((lv, g_star, members, cur_min))

    # Migrate bottom-up (deepest node first)
    migrations = 0
    for lv, g_star, members, w_cap in reversed(tight_chain):
        in_set = set(members)
        out_list = [p for p in range(len(alpha)) if p not in in_set]
        while sum(h[p] for p in members) > w_cap:
            i_best = max(
                [p for p in members if h[p] > 0],
                key=lambda p: (delta_cost(alpha[p], beta[p], h[p] - 1), -p),
            )
            j_best = min(
                out_list,
                key=lambda p: (delta_cost(alpha[p], beta[p], h[p]), p),
            )
            h[i_best] -= 1
            h[j_best] += 1
            migrations += 1

    # Verify feasibility at every level
    feasible = True
    for lv in range(num_levels):
        if r_level_min(h, level_maps[lv]) > budgets[lv]:
            feasible = False
    return h, migrations, feasible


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


def exhaustive_laminar_opt(comps, alpha, beta, level_maps, budgets):
    best_c = None
    best_h = None
    for h in comps:
        ok = True
        for lv in range(len(level_maps)):
            if r_level_min(h, level_maps[lv]) > budgets[lv]:
                ok = False
                break
        if ok:
            c = quad_cost(h, alpha, beta)
            if best_c is None or c < best_c:
                best_c = c
                best_h = h
    return best_c, best_h


def main():
    neg_mode = "--negative" in sys.argv[1:]

    # Laminar hierarchies ordered coarsest (level 0) -> finest (level L-1)
    instances = [
        # L=2: 2 axes -> 4 plaquettes (OQ12/OQ13 style)
        (
            "l2_hetero_a_5_4",
            5,
            (1, 3, 6, 8),
            (1, 1, 1, 1),
            ((0, 0, 1, 1), (0, 1, 2, 3)),
            ((0, 0), (1, 0), (2, 0), (3, 0), (4, 0)),
        ),
        (
            "l2_skew_7_4",
            7,
            (1, 10, 12, 15),
            (1, 1, 1, 1),
            ((0, 0, 1, 1), (0, 1, 2, 3)),
            ((0, 0), (2, 0), (2, 2), (4, 0), (4, 2), (6, 4)),
        ),
        # L=3: 2 super-axes -> 3 sub-axes -> 4 plaquettes
        (
            "l3_chain_6_4",
            6,
            (1, 2, 8, 12),
            (1, 2, 1, 2),
            ((0, 0, 1, 1), (0, 1, 2, 2), (0, 1, 2, 3)),
            ((0, 0, 0), (1, 0, 0), (2, 0, 0), (3, 1, 0), (0, 1, 0), (2, 2, 1)),
        ),
        (
            "l3_tied_7_4",
            7,
            (0, 1, 7, 9),
            (2, 1, 1, 2),
            ((0, 0, 0, 1), (0, 0, 1, 2), (0, 1, 2, 3)),
            ((0, 0, 0), (2, 0, 0), (4, 2, 0), (4, 0, 0), (6, 4, 2), (0, 2, 0)),
        ),
        # L=3: 2 super-axes -> 3 sub-axes -> 5 plaquettes (mu=5)
        (
            "l3_five_plaq_5_5",
            5,
            (1, 2, 3, 9, 11),
            (1, 2, 1, 1, 2),
            ((0, 0, 0, 1, 1), (0, 0, 1, 2, 2), (0, 1, 2, 3, 4)),
            ((0, 0, 0), (1, 0, 0), (2, 1, 0), (0, 2, 0), (4, 2, 0)),
        ),
    ]

    passed = 0
    failed = 0
    total_comps = 0
    total_budget_checks = 0

    for name, mu, alpha, beta, level_maps, budget_list in instances:
        # Validate strict refinement chain (finest -> coarsest)
        ok = True
        for lv in range(len(level_maps) - 1):
            if not is_refinement(level_maps[lv + 1], level_maps[lv]):
                ok = False

        h0 = unconstrained_kkt(mu, alpha, beta)
        c0 = quad_cost(h0, alpha, beta)
        r0_vec = tuple(r_level_min(h0, lm) for lm in level_maps)

        comps = all_compositions(mu, len(alpha))
        total_comps += len(comps)

        results = []
        for budgets in budget_list:
            total_budget_checks += 1
            eff_budgets = budgets
            if neg_mode and name == "l3_chain_6_4" and budgets == (0, 0, 0):
                # Intentional defect: drop coarsest-level constraint (use unconstrained)
                pred_h = h0
                mig = 0
                feas = all(r_level_min(h0, level_maps[lv]) <= budgets[lv] for lv in range(len(level_maps)))
            elif neg_mode and name == "l2_skew_7_4" and budgets == (2, 0):
                # Intentional defect: use non-tightened wrong top-down order (ignore child cap)
                pred_h, mig, _ = laminar_chain_migrate(mu, alpha, beta, (level_maps[0],), (budgets[0],))
                feas = all(r_level_min(pred_h, level_maps[lv]) <= budgets[lv] for lv in range(len(level_maps)))
            else:
                pred_h, mig, feas = laminar_chain_migrate(mu, alpha, beta, level_maps, eff_budgets)

            exh_c, exh_h = exhaustive_laminar_opt(comps, alpha, beta, level_maps, budgets)
            if pred_h is None or not feas:
                ok = False
                pred_c = -1
            else:
                pred_c = quad_cost(pred_h, alpha, beta)
                if pred_c != exh_c:
                    ok = False
            results.append((budgets, pred_h, pred_c, pred_c - c0 if pred_c >= 0 else -1, mig, exh_c))

        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        else:
            failed += 1
        sys.stdout.write(
            f"{status} {name} mu={mu} L={len(level_maps)} h0={tuple(h0)} C0={c0} R0={r0_vec} comps={len(comps)}\n"
        )
        for b, ph, pc, dc, mig, ec in results:
            sys.stdout.write(
                f"  BUDGET R={b} h={tuple(ph) if ph else None} C={pc} dC={dc} mig={mig} exh_C={ec}\n"
            )

    sys.stdout.write(
        f"SUMMARY PASSED={passed} FAILED={failed} COMPOSITIONS={total_comps} BUDGET_CHECKS={total_budget_checks}\n"
    )
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
