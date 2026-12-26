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


def l1_half(h1, h2):
    total = 0
    for a, b in zip(h1, h2):
        total += a - b if a >= b else b - a
    q, _ = divmod(total, 2)
    return q


def build_chain_and_rings(h0, level_maps, budgets):
    mu = sum(h0)
    u_caps = [cap_u(mu, r) for r in budgets]
    chain = []
    for lv in range(len(level_maps)):
        totals = group_totals(h0, level_maps[lv])
        g_star = max(totals.keys(), key=lambda g: (totals[g], -g))
        if totals[g_star] > u_caps[lv]:
            members = tuple(p for p in range(len(h0)) if level_maps[lv][p] == g_star)
            chain.append((lv, g_star, members, u_caps[lv]))

    # Top-down effective caps W_r
    tight_chain = []
    cur_min = None
    for lv, g_star, members, u_lv in chain:
        if cur_min is None or u_lv < cur_min:
            cur_min = u_lv
        tight_chain.append((lv, g_star, members, cur_min))

    # Disjoint rings D_0 = P \ S_1, D_r = S_r \ S_{r+1} (1..m-1), D_m = S_m
    rings = []
    if not tight_chain:
        rings.append(tuple(range(len(h0))))
        return tight_chain, rings

    s1 = set(tight_chain[0][2])
    rings.append(tuple(p for p in range(len(h0)) if p not in s1))
    for idx in range(len(tight_chain) - 1):
        outer = set(tight_chain[idx][2])
        inner = set(tight_chain[idx + 1][2])
        rings.append(tuple(p for p in range(len(h0)) if p in outer and p not in inner))
    rings.append(tight_chain[-1][2])
    return tight_chain, rings


def bottom_up_migrate(h0, alpha, beta, tight_chain, rings, tie_large_p=True):
    """Bottom-up dominant-chain migration with gross per-ring inflow/outflow tracking.

    When tie_large_p is True, donor removal breaks ties in favor of the largest index p,
    which is the exact reverse of placement tie-breaking min((delta_cost(h[p]), p)).
    """
    p_to_ring = {}
    for r_idx, ring in enumerate(rings):
        for p in ring:
            p_to_ring[p] = r_idx

    in_flow = [0] * len(rings)
    out_flow = [0] * len(rings)
    h = list(h0)
    moves = 0
    for lv, g_star, members, w_cap in reversed(tight_chain):
        in_set = set(members)
        out_list = [p for p in range(len(alpha)) if p not in in_set]
        while sum(h[p] for p in members) > w_cap:
            if tie_large_p:
                i_best = max(
                    [p for p in members if h[p] > 0],
                    key=lambda p: (delta_cost(alpha[p], beta[p], h[p] - 1), p),
                )
            else:
                # Old defective tie-breaking (smallest p first) for counterexample check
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
            out_flow[p_to_ring[i_best]] += 1
            in_flow[p_to_ring[j_best]] += 1
            moves += 1
    return h, moves, in_flow, out_flow


def direct_minimal_transfer(h0, h_target):
    """Exact direct donor-to-receiver pairing achieving the L1/2 lower bound."""
    donors = []
    receivers = []
    for p in range(len(h0)):
        if h0[p] > h_target[p]:
            donors.extend([p] * (h0[p] - h_target[p]))
        elif h_target[p] > h0[p]:
            receivers.extend([p] * (h_target[p] - h0[p]))
    h = list(h0)
    pairs = []
    for i, j in zip(donors, receivers):
        h[i] -= 1
        h[j] += 1
        pairs.append((i, j))
    return h, len(pairs), pairs


def block_sign_monotone(h0, h_star, rings):
    """Check Lemma 1: within every ring D_r, coordinates move in one direction only."""
    for ring in rings:
        has_inc = False
        has_dec = False
        for p in ring:
            if h_star[p] > h0[p]:
                has_inc = True
            elif h_star[p] < h0[p]:
                has_dec = True
        if has_inc and has_dec:
            return False
    return True


def exact_optimum_cost(mu, alpha, beta, level_maps, budgets):
    """Exhaustive composition search over all feasible h with sum(h) == mu."""
    n = len(alpha)
    best = [None]
    cur = [0] * n

    def is_feasible(h):
        for lv in range(len(level_maps)):
            if r_level_min(h, level_maps[lv]) > budgets[lv]:
                return False
        return True

    def rec(idx, rem, running_cost):
        if best[0] is not None and running_cost >= best[0]:
            return
        if idx == n - 1:
            cur[idx] = rem
            total_c = running_cost + alpha[idx] * rem + beta[idx] * rem * rem
            if best[0] is None or total_c < best[0]:
                if is_feasible(cur):
                    best[0] = total_c
            cur[idx] = 0
            return
        for x in range(rem + 1):
            cur[idx] = x
            c_add = alpha[idx] * x + beta[idx] * x * x
            rec(idx + 1, rem - x, running_cost + c_add)
        cur[idx] = 0

    rec(0, mu, 0)
    return best[0]


def main():
    args = sys.argv[1:]
    if len(args) == 0:
        neg_mode = False
    elif args == ["--negative"]:
        neg_mode = True
    else:
        sys.stderr.write("Usage: verify_self_w2_p01_oq16.py [--negative]\n")
        sys.exit(2)

    instances = [
        (
            "l2_skew_7_4_R00",
            7,
            (1, 10, 12, 15),
            (1, 1, 1, 1),
            ((0, 0, 1, 1), (0, 1, 2, 3)),
            (0, 0),
        ),
        (
            "l2_skew_7_4_R20",
            7,
            (1, 10, 12, 15),
            (1, 1, 1, 1),
            ((0, 0, 1, 1), (0, 1, 2, 3)),
            (2, 0),
        ),
        (
            "l3_chain_6_4_R000",
            6,
            (1, 2, 8, 12),
            (1, 2, 1, 2),
            ((0, 0, 1, 1), (0, 1, 2, 2), (0, 1, 2, 3)),
            (0, 0, 0),
        ),
        (
            "l3_tied_7_4_R000",
            7,
            (0, 1, 7, 9),
            (2, 1, 1, 2),
            ((0, 0, 0, 1), (0, 0, 1, 2), (0, 1, 2, 3)),
            (0, 0, 0),
        ),
        (
            "l3_five_plaq_5_5_R000",
            5,
            (1, 2, 3, 9, 11),
            (1, 2, 1, 1, 2),
            ((0, 0, 0, 1, 1), (0, 0, 1, 2, 2), (0, 1, 2, 3, 4)),
            (0, 0, 0),
        ),
        (
            "l3_bounce_8_5_R000",
            8,
            (0, 2, 9, 11, 14),
            (1, 1, 1, 1, 1),
            ((0, 0, 0, 1, 1), (0, 0, 1, 2, 2), (0, 1, 2, 3, 4)),
            (0, 0, 0),
        ),
        (
            "l3_tie_flip_10_8_R842",
            10,
            (1, 1, 5, 7, 4, 5, 9, 8),
            (1, 1, 3, 1, 2, 3, 2, 1),
            (
                (0, 0, 0, 0, 0, 0, 1, 1),
                (0, 0, 0, 0, 1, 1, 2, 2),
                (0, 0, 1, 1, 2, 2, 3, 3),
            ),
            (8, 4, 2),
        ),
    ]

    passed = 0
    failed = 0
    total_bounces = 0
    total_bu = 0
    total_direct = 0

    for name, mu, alpha, beta, level_maps, budgets in instances:
        ok = True
        for lv in range(len(level_maps) - 1):
            if not is_refinement(level_maps[lv + 1], level_maps[lv]):
                ok = False

        h0 = unconstrained_kkt(mu, alpha, beta)
        c0 = quad_cost(h0, alpha, beta)
        tight_chain, rings = build_chain_and_rings(h0, level_maps, budgets)
        h_bu, bu_moves, in_flow, out_flow = bottom_up_migrate(
            h0, alpha, beta, tight_chain, rings, tie_large_p=True
        )
        c_bu = quad_cost(h_bu, alpha, beta)
        c_exact = exact_optimum_cost(mu, alpha, beta, level_maps, budgets)

        h_dir, dir_moves, pairs = direct_minimal_transfer(h0, h_bu)
        c_dir = quad_cost(h_dir, alpha, beta)
        lb_moves = l1_half(h0, h_bu)
        ring_lb = 0
        for ring in rings:
            y0 = sum(h0[p] for p in ring)
            ys = sum(h_bu[p] for p in ring)
            ring_lb += y0 - ys if y0 >= ys else ys - y0
        ring_lb, _ = divmod(ring_lb, 2)

        monotone = block_sign_monotone(h0, h_bu, rings)
        bounce = bu_moves - dir_moves
        bounce_formula = sum(min(in_r, out_r) for in_r, out_r in zip(in_flow, out_flow))

        if neg_mode and name == "l2_skew_7_4_R00":
            # Intentional defect: claim zero bounce (bu_moves == dir_moves)
            if bounce != 0:
                ok = False
        if neg_mode and name == "l3_bounce_8_5_R000":
            # Intentional defect: wrong lower bound claim (dir_moves < lb_moves)
            lb_moves = dir_moves + 1
        if neg_mode and name == "l3_tie_flip_10_8_R842":
            # Intentional defect: use old smallest-p donor tie-breaking
            h_bad, _, _, _ = bottom_up_migrate(
                h0, alpha, beta, tight_chain, rings, tie_large_p=False
            )
            monotone = block_sign_monotone(h0, h_bad, rings)
            dir_bad = l1_half(h0, h_bad)
            if dir_bad != ring_lb:
                ok = False

        if h_dir != h_bu or c_dir != c_bu or c_bu != c_exact:
            ok = False
        if dir_moves != lb_moves or dir_moves != ring_lb:
            ok = False
        if not monotone or bounce < 0 or bounce != bounce_formula:
            ok = False
        # Feasibility at every level
        for lv in range(len(level_maps)):
            if r_level_min(h_dir, level_maps[lv]) > budgets[lv]:
                ok = False

        total_bu += bu_moves
        total_direct += dir_moves
        total_bounces += bounce

        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        else:
            failed += 1
        sys.stdout.write(
            f"{status} {name} mu={mu} h0={tuple(h0)} h_star={tuple(h_dir)} "
            f"C0={c0} C_star={c_dir} C_exact={c_exact} bu={bu_moves} dir={dir_moves} "
            f"bounce={bounce} b_form={bounce_formula} in={tuple(in_flow)} out={tuple(out_flow)} "
            f"lb_ring={ring_lb} mono={monotone} pairs={tuple(pairs)}\n"
        )

    sys.stdout.write(
        f"SUMMARY PASSED={passed} FAILED={failed} TOTAL_BU={total_bu} "
        f"TOTAL_DIRECT={total_direct} TOTAL_BOUNCE={total_bounces}\n"
    )
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
