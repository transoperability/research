"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ18 (1.0.1).

Tests:
1. Explicit counterexamples where immediate-child check H_{S_{r+1}}(h_tilde) <= W_{r+1}
   passes (including strictly slack H_{S_2} < W_2) while a deeper nested cap
   H_{S_k}(h_tilde) > W_k (k >= r+2) is violated when caps strictly decrease.
2. Active-cap failure counterexamples showing that fixed jump-peel (B_{k*} := W_{k*})
   is suboptimal without the per-jump active-cap hypothesis:
   - ce_inactive_inner_9_7_R731: outer cap active (H_{S_1} = 8 = W_1), inner jump
     target inactive (H_{S_2} = 5 < 6 = W_2); fixed jump-peel gives cost 51 vs opt 45.
   - ce_inactive_outer_4_6_R100: outer cap itself inactive (H_{S_1} = 2 < 3 = W_1);
     fixed jump-peel gives cost 28 vs opt 25.
3. Exact 1D discrete-convex s*-selection repair (choosing s* <= W_{k*} minimizing
   Phi_{S_{k*}}(s) + Psi_{annulus}(B_r - s)), which attains exact optimal cost C_exact
   on all 9/9 instances (including both active-cap failure counterexamples).
4. Exact laminar-tree integer DP optimal cost check on ALL 9/9 instances (plus
   exhaustive brute-force enumeration over all 495 compositions on the minimal witness).
5. Dual-mode reproducibility (-B vs -O), --negative control, and strict CLI parsing
   (undeclared flags exit with code 2).

Policy: stdlib sys only, zero floats, zero divisions, zero assert statements.
Annulus notation uses "S_r minus S_kstar" to avoid backslash escape warnings.
"""

import sys


def cost_site(x, w, q):
    """Separable integer-convex site cost: w * x + q * x * (x - 1) // 2 via shift."""
    return w * x + ((q * x * (x - 1)) >> 1)


def delta_site(x, w, q):
    """Forward marginal difference f(x+1) - f(x) = w + q * x."""
    return w + q * x


def total_cost(h, weights, quads):
    s = 0
    for i in range(len(h)):
        s += cost_site(h[i], weights[i], quads[i])
    return s


def block_sum(h, blk):
    s = 0
    for p in blk:
        s += h[p]
    return s


def greedy_alloc(subset, budget, weights, quads, n_sites):
    """Canonical greedy minimizer on subset with tie-breaker (delta, p)."""
    h = [0] * n_sites
    if not subset or budget == 0:
        return h
    for _ in range(budget):
        best_p = subset[0]
        best_d = delta_site(h[best_p], weights[best_p], quads[best_p])
        for p in subset[1:]:
            d = delta_site(h[p], weights[p], quads[p])
            if d < best_d or (d == best_d and p < best_p):
                best_d = d
                best_p = p
        h[best_p] += 1
    return h


def greedy_merge(base_h, subset, budget, weights, quads):
    """Place `budget` unit hits greedily on subset (starting from 0 on subset)."""
    res = list(base_h)
    sub_h = [0] * len(res)
    if not subset or budget == 0:
        for p in subset:
            res[p] = 0
        return res
    for _ in range(budget):
        best_p = subset[0]
        best_d = delta_site(sub_h[best_p], weights[best_p], quads[best_p])
        for p in subset[1:]:
            d = delta_site(sub_h[p], weights[p], quads[p])
            if d < best_d or (d == best_d and p < best_p):
                best_d = d
                best_p = p
        sub_h[best_p] += 1
    for p in subset:
        res[p] = sub_h[p]
    return res


def cap_from_budget(mu, r_ell):
    """Exact integer cap U_ell = floor((mu + r_ell + 1) / 2)."""
    return (mu + r_ell + 1) >> 1


def check_all_caps(h, levels, mu, budgets):
    """Return list of violated (ell_idx, blk, load, cap)."""
    viols = []
    for ell in range(len(levels)):
        cap = cap_from_budget(mu, budgets[ell])
        for blk in levels[ell]:
            load = block_sum(h, blk)
            if load > cap:
                viols.append((ell, blk, load, cap))
    return viols


def extract_chain(h0, levels, mu, budgets):
    """Extract unique nested chain of violating blocks (coarsest to finest).

    Deduplicates identical blocks appearing across consecutive levels, keeping
    the tightest cap on each distinct block.
    """
    seen = {}
    for ell in range(len(levels)):
        cap = cap_from_budget(mu, budgets[ell])
        for blk in levels[ell]:
            if block_sum(h0, blk) > cap:
                key = tuple(blk)
                if key not in seen or cap < seen[key]:
                    seen[key] = cap
    chain = sorted(seen.items(), key=lambda item: -len(item[0]))
    out = []
    cur_min = mu
    for blk, raw_cap in chain:
        if raw_cap < cur_min:
            cur_min = raw_cap
        out.append((list(blk), cur_min))
    return out


def bottom_up_reference(mu, n_sites, weights, quads, levels, budgets):
    """Exact bottom-up dominant-chain migration solver (OQ15 reference)."""
    all_sites = list(range(n_sites))
    h = greedy_alloc(all_sites, mu, weights, quads, n_sites)
    chain = extract_chain(h, levels, mu, budgets)
    moves = 0
    if not chain:
        return h, moves, []
    for r in range(len(chain) - 1, -1, -1):
        blk, cap = chain[r]
        in_set = set(blk)
        outside = [p for p in all_sites if p not in in_set]
        while block_sum(h, blk) > cap:
            donor = None
            donor_d = None
            for p in blk:
                if h[p] > 0:
                    d = delta_site(h[p] - 1, weights[p], quads[p])
                    if donor is None or d > donor_d or (d == donor_d and p > donor):
                        donor = p
                        donor_d = d
            recv = None
            recv_d = None
            for p in outside:
                d = delta_site(h[p], weights[p], quads[p])
                if recv is None or d < recv_d or (d == recv_d and p < recv):
                    recv = p
                    recv_d = d
            h[donor] -= 1
            h[recv] += 1
            moves += 1
    return h, moves, chain


def exact_suffix_jump_top_down(mu, n_sites, weights, quads, levels, budgets,
                               stop_at_immediate_only=False):
    """Fixed Full-Suffix Jump-Peel Top-Down Water-Filling solver (Theorem 2).

    Exact whenever every jumped-to cap is active in its corresponding subproblem
    optimum. Without that condition, fixing B_{k*} := W_{k*} can be suboptimal.
    """
    all_sites = list(range(n_sites))
    h0 = greedy_alloc(all_sites, mu, weights, quads, n_sites)
    chain = extract_chain(h0, levels, mu, budgets)
    if not chain:
        return h0, 0, []
    m = len(chain)
    s1, w1 = chain[0]
    s1_set = set(s1)
    d0 = [p for p in all_sites if p not in s1_set]
    h = [0] * n_sites
    h = greedy_merge(h, d0, mu - w1, weights, quads)
    budget = w1
    depth = 0
    jumps = []
    r = 0
    while r < m:
        depth += 1
        sr, _wr = chain[r]
        if r == m - 1:
            h = greedy_merge(h, sr, budget, weights, quads)
            break
        h_cand = greedy_alloc(sr, budget, weights, quads, n_sites)
        check_range = [r + 1] if stop_at_immediate_only else list(range(r + 1, m))
        violated_k = None
        for k in check_range:
            sk, wk = chain[k]
            if block_sum(h_cand, sk) > wk:
                violated_k = k
                break
        if violated_k is None:
            for p in sr:
                h[p] = h_cand[p]
            break
        sk, wk = chain[violated_k]
        sk_set = set(sk)
        annulus = [p for p in sr if p not in sk_set]
        peel_load = budget - wk
        h = greedy_merge(h, annulus, peel_load, weights, quads)
        jumps.append((r + 1, violated_k + 1, peel_load))
        budget = wk
        r = violated_k
    return h, depth, jumps


def _solve_chain_s_star(sr, budget, start_idx, chain, weights, quads, n_sites):
    """Exact 1D discrete-convex s*-selection recursion inside subset sr."""
    h_cand = greedy_alloc(sr, budget, weights, quads, n_sites)
    violated_k = None
    for k in range(start_idx, len(chain)):
        sk, wk = chain[k]
        if block_sum(h_cand, sk) > wk:
            violated_k = k
            break
    if violated_k is None:
        return h_cand, total_cost(h_cand, weights, quads), []
    sk, wk = chain[violated_k]
    sk_set = set(sk)
    annulus = [p for p in sr if p not in sk_set]
    best_cost = None
    best_h = None
    best_trace = None
    s_max = wk if wk < budget else budget
    for s in range(0, s_max + 1):
        h_in, c_in, tr_in = _solve_chain_s_star(
            sk, s, violated_k + 1, chain, weights, quads, n_sites
        )
        h_ann = greedy_alloc(annulus, budget - s, weights, quads, n_sites)
        c_ann = total_cost(h_ann, weights, quads)
        c_tot = c_in + c_ann
        if best_cost is None or c_tot < best_cost:
            best_cost = c_tot
            merged = list(h_in)
            for p in annulus:
                merged[p] = h_ann[p]
            best_h = merged
            best_trace = [(violated_k + 1, s, wk)] + tr_in
    return best_h, best_cost, best_trace


def s_star_jump_peel(mu, n_sites, weights, quads, levels, budgets):
    """Exact 1D discrete-convex s*-selection repair (no active-cap assumption)."""
    all_sites = list(range(n_sites))
    h0 = greedy_alloc(all_sites, mu, weights, quads, n_sites)
    chain = extract_chain(h0, levels, mu, budgets)
    if not chain:
        return h0, total_cost(h0, weights, quads), []
    h_opt, c_opt, trace = _solve_chain_s_star(
        all_sites, mu, 0, chain, weights, quads, n_sites
    )
    return h_opt, c_opt, trace


def exact_laminar_dp_opt(mu, n_sites, weights, quads, levels, budgets):
    """Exact pure-integer DP over the full laminar partition tree."""
    block_caps = {}
    for ell in range(len(levels)):
        cap = cap_from_budget(mu, budgets[ell])
        for blk in levels[ell]:
            fs = frozenset(blk)
            if fs not in block_caps or cap < block_caps[fs]:
                block_caps[fs] = cap
    all_fs = frozenset(range(n_sites))
    if all_fs not in block_caps:
        block_caps[all_fs] = mu
    nodes = sorted(block_caps.keys(), key=lambda s: (-len(s), sorted(s)))

    def solve_node(node):
        sub = [s for s in nodes if s < node]
        children = []
        for s in sorted(sub, key=lambda x: (-len(x), sorted(x))):
            if not any(s <= c for c in children):
                children.append(s)
        cap = block_caps[node]
        if mu < cap:
            cap = mu
        if not children:
            pts = sorted(node)
            dp = {0: (0, ())}
            for i in pts:
                ndp = {}
                for used, (cval, vec) in dp.items():
                    for x in range(cap - used + 1):
                        nu = used + x
                        nc = cval + cost_site(x, weights[i], quads[i])
                        if nu not in ndp or nc < ndp[nu][0]:
                            ndp[nu] = (nc, vec + ((i, x),))
                dp = ndp
            return dp
        dp = {0: (0, ())}
        for ch in children:
            cdp = solve_node(ch)
            ndp = {}
            for used, (cval, vec) in dp.items():
                for cu, (cc, cv) in cdp.items():
                    nu = used + cu
                    if nu <= cap:
                        nc = cval + cc
                        if nu not in ndp or nc < ndp[nu][0]:
                            ndp[nu] = (nc, vec + cv)
            dp = ndp
        return dp

    root_dp = solve_node(all_fs)
    best_c, pairs = root_dp[mu]
    h = [0] * n_sites
    for i, x in pairs:
        h[i] = x
    return tuple(h), best_c


def exact_bruteforce_opt(mu, n_sites, weights, quads, levels, budgets):
    """Exhaustive enumeration over all compositions of mu into n_sites parts."""
    best_cost = None
    best_h = None
    count = 0

    def rec(idx, rem, cur):
        nonlocal best_cost, best_h, count
        if idx == n_sites - 1:
            cur[idx] = rem
            count += 1
            if not check_all_caps(cur, levels, mu, budgets):
                c = total_cost(cur, weights, quads)
                if best_cost is None or c < best_cost:
                    best_cost = c
                    best_h = tuple(cur)
            return
        for v in range(rem + 1):
            cur[idx] = v
            rec(idx + 1, rem - v, cur)

    rec(0, mu, [0] * n_sites)
    return best_h, best_cost, count


def build_instances():
    levels3 = [
        [[0, 1, 2, 3], [4]],
        [[0, 1, 2], [3], [4]],
        [[0, 1], [2], [3], [4]],
    ]
    levels4 = [
        [[0, 1, 2, 3, 4], [5]],
        [[0, 1, 2, 3], [4], [5]],
        [[0, 1, 2], [3], [4], [5]],
        [[0, 1], [2], [3], [4], [5]],
    ]
    levels5 = [
        [[0, 1, 2, 3, 4, 5], [6]],
        [[0, 1, 2, 3, 4], [5], [6]],
        [[0, 1, 2, 3], [4], [5], [6]],
        [[0, 1, 2], [3], [4], [5], [6]],
        [[0, 1], [2], [3], [4], [5], [6]],
    ]
    return [
        {
            "name": "ce_l3_minimal_8_5_R420",
            "mu": 8,
            "n_sites": 5,
            "weights": [0, 0, 8, 2, 2],
            "quads":   [2, 2, 2, 2, 2],
            "levels": levels3,
            "budgets": [4, 2, 0],
            "expect_naive_fail": True,
            "expect_active_jump": True,
            "check_bf": True,
        },
        {
            "name": "ce_l3_slack_10_5_R640",
            "mu": 10,
            "n_sites": 5,
            "weights": [0, 0, 16, 2, 6],
            "quads":   [2, 2, 2,  2, 2],
            "levels": levels3,
            "budgets": [6, 4, 0],
            "expect_naive_fail": True,
            "expect_active_jump": True,
        },
        {
            "name": "ce_l4_skip_12_6_R8420",
            "mu": 12,
            "n_sites": 6,
            "weights": [0, 0, 16, 16, 0, 8],
            "quads":   [2, 2, 2,  2,  2, 2],
            "levels": levels4,
            "budgets": [8, 4, 2, 0],
            "expect_naive_fail": True,
            "expect_active_jump": True,
        },
        {
            "name": "ce_l4_gap_14_6_R8640",
            "mu": 14,
            "n_sites": 6,
            "weights": [0, 0, 16, 16, 0, 10],
            "quads":   [2, 2, 2,  2,  2, 2],
            "levels": levels4,
            "budgets": [8, 6, 4, 0],
            "expect_naive_fail": True,
            "expect_active_jump": True,
        },
        {
            "name": "ce_l5_deep_16_7_R108620",
            "mu": 16,
            "n_sites": 7,
            "weights": [0, 0, 20, 20, 20, 0, 12],
            "quads":   [2, 2, 2,  2,  2,  2, 2],
            "levels": levels5,
            "budgets": [10, 8, 6, 2, 0],
            "expect_naive_fail": True,
            "expect_active_jump": True,
        },
        {
            "name": "reg_l3_bounce_8_5_R000",
            "mu": 8,
            "n_sites": 5,
            "weights": [0, 1, 4, 0, 2],
            "quads":   [2, 4, 4, 4, 6],
            "levels": [
                [[0, 1, 2], [3, 4]],
                [[0, 1], [2], [3, 4]],
                [[0], [1], [2], [3], [4]],
            ],
            "budgets": [0, 0, 0],
            "expect_naive_fail": False,
            "expect_active_jump": True,
        },
        {
            "name": "reg_l4_deep_9_5_R0000",
            "mu": 9,
            "n_sites": 5,
            "weights": [0, 1, 3, 6, 0],
            "quads":   [2, 2, 4, 6, 4],
            "levels": [
                [[0, 1, 2, 3], [4]],
                [[0, 1, 2], [3], [4]],
                [[0, 1], [2], [3], [4]],
                [[0], [1], [2], [3], [4]],
            ],
            "budgets": [0, 0, 0, 0],
            "expect_naive_fail": False,
            "expect_active_jump": True,
        },
        {
            "name": "ce_inactive_inner_9_7_R731",
            "mu": 9,
            "n_sites": 7,
            "weights": [3, 1, 16, 15, 5, 7, 10],
            "quads":   [2, 2, 2,  4,  2, 4, 6],
            "levels": [
                [[0, 1, 2, 3, 4], [5, 6]],
                [[0, 1, 2, 3], [4], [5, 6]],
                [[0, 1], [2, 3], [4], [5, 6]],
            ],
            "budgets": [7, 3, 1],
            "expect_naive_fail": False,
            "expect_active_jump": False,
            "expected_fixed_cost": 51,
            "expected_opt_cost": 45,
        },
        {
            "name": "ce_inactive_outer_4_6_R100",
            "mu": 4,
            "n_sites": 6,
            "weights": [13, 10, 2, 9, 15, 11],
            "quads":   [6,  4,  2, 2, 4,  6],
            "levels": [
                [[1, 3, 4, 5], [0, 2]],
                [[1, 3, 4, 5], [0], [2]],
                [[0], [2], [4, 5], [1, 3]],
            ],
            "budgets": [1, 0, 0],
            "expect_naive_fail": False,
            "expect_active_jump": False,
            "expected_fixed_cost": 28,
            "expected_opt_cost": 25,
        },
    ]


def main():
    args = sys.argv[1:]
    for a in args:
        if a != "--negative":
            sys.stderr.write("ERROR: unrecognized argument: " + a + "\n")
            sys.exit(2)
    negative = "--negative" in args

    instances = build_instances()
    passed = 0
    failed = 0
    naive_caught = 0
    inactive_caught = 0
    total_bu = 0
    total_td = 0

    for inst in instances:
        name = inst["name"]
        mu = inst["mu"]
        n_sites = inst["n_sites"]
        w = inst["weights"]
        q = inst["quads"]
        levels = inst["levels"]
        budgets = inst["budgets"]

        h_exact, c_exact = exact_laminar_dp_opt(mu, n_sites, w, q, levels, budgets)
        h_bu, bu_moves, chain = bottom_up_reference(mu, n_sites, w, q, levels, budgets)
        c_bu = total_cost(h_bu, w, q)

        h_naive, _nd, _nj = exact_suffix_jump_top_down(
            mu, n_sites, w, q, levels, budgets, stop_at_immediate_only=True
        )
        naive_viols = check_all_caps(h_naive, levels, mu, budgets)
        naive_failed = len(naive_viols) > 0
        if naive_failed:
            naive_caught += 1

        use_bug = negative and (name in ("ce_l3_minimal_8_5_R420", "ce_l3_slack_10_5_R640"))
        h_td, td_depth, jumps = exact_suffix_jump_top_down(
            mu, n_sites, w, q, levels, budgets, stop_at_immediate_only=use_bug
        )
        c_td = total_cost(h_td, w, q)
        td_viols = check_all_caps(h_td, levels, mu, budgets)

        h_sstar, c_sstar, sstar_trace = s_star_jump_peel(mu, n_sites, w, q, levels, budgets)
        sstar_viols = check_all_caps(h_sstar, levels, mu, budgets)

        bf_ok = True
        bf_str = ""
        if inst.get("check_bf"):
            _hbf, c_bf, bf_cnt = exact_bruteforce_opt(mu, n_sites, w, q, levels, budgets)
            bf_ok = (c_bf == c_exact and c_td == c_bf)
            bf_str = " C_bf=" + str(c_bf) + " bf_comps=" + str(bf_cnt)

        sstar_ok = (
            sum(h_sstar) == mu
            and len(sstar_viols) == 0
            and c_sstar == c_exact
        )

        if inst["expect_active_jump"]:
            ok = (
                sum(h_td) == mu
                and len(td_viols) == 0
                and c_td == c_bu
                and c_bu == c_exact
                and sstar_ok
                and bf_ok
            )
            if not negative and inst.get("expect_naive_fail") and not naive_failed:
                ok = False
        else:
            # Fixed jump-peel is expected to be suboptimal here; s* repair is exact.
            subopt_confirmed = (
                sum(h_td) == mu
                and len(td_viols) == 0
                and c_td > c_exact
                and c_td == inst["expected_fixed_cost"]
                and c_exact == inst["expected_opt_cost"]
            )
            if subopt_confirmed:
                inactive_caught += 1
            if negative and name == "ce_inactive_inner_9_7_R731":
                # Under --negative, falsely assert fixed jump-peel equals exact opt
                ok = (c_td == c_exact)
            else:
                ok = subopt_confirmed and sstar_ok and (c_bu == c_exact)

        if ok:
            passed += 1
            tag = "PASS"
        else:
            failed += 1
            tag = "FAIL"

        total_bu += bu_moves
        total_td += td_depth
        caps = [cap for _b, cap in chain]
        print(
            tag, name,
            "L=" + str(len(levels)),
            "m=" + str(len(chain)),
            "caps=" + str(caps),
            "h_td=" + str(tuple(h_td)),
            "naive_viols=" + str(len(naive_viols)),
            "td_viols=" + str(len(td_viols)),
            "C_td=" + str(c_td),
            "C_sstar=" + str(c_sstar),
            "C_bu=" + str(c_bu),
            "C_exact=" + str(c_exact) + bf_str,
            "bu_moves=" + str(bu_moves),
            "td_depth=" + str(td_depth),
            "jumps=" + str(jumps),
            "sstar=" + str(sstar_trace),
        )

    print(
        "SUMMARY PASSED=" + str(passed),
        "FAILED=" + str(failed),
        "INSTANCES=" + str(len(instances)),
        "NAIVE_CAUGHT=" + str(naive_caught),
        "INACTIVE_CAUGHT=" + str(inactive_caught),
        "TOTAL_BU=" + str(total_bu),
        "TOTAL_TD=" + str(total_td),
    )
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
