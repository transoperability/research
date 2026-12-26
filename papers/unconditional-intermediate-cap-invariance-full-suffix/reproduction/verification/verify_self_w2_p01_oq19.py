"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ19 (1.0.0).

Certifies Theorem 1 (Unconditional Intermediate-Cap Invariance) and the
Exact Freed-Load Partition Identity for Full-Suffix Jump-Peel Top-Down
Laminar Water-Filling:

For every jump r -> k* = min V_r with freed load delta = H_{S_{k*}}(h_tilde) - W_{k*} > 0
and every skipped intermediate level r < j < k*:
  1. Delta_in(j)  = H_{S_j minus S_{k*}}(h_jp) - H_{S_j minus S_{k*}}(h_tilde) >= 0
  2. Delta_out(j) = H_{S_r minus S_j}(h_jp)    - H_{S_r minus S_j}(h_tilde)    >= 0
  3. Delta_in(j) + Delta_out(j) == delta
  4. H_{S_j}(h_jp) == H_{S_j}(h_tilde) - Delta_out(j) <= H_{S_j}(h_tilde) <= W_j.

Also independently verifies the Corollary 1 counterexample (outermost cap
active with H_{S_1}(h*) = W_1, yet fixed jump-peel returns cost 51 versus
exhaustive global optimum cost 45).

Note: "identical output" across -B and -O refers to stdout.
Policy: stdlib sys only, zero floats, zero divisions, zero assert statements.
"""

import sys


def cost_site(x, w, q):
    """Separable integer-convex cost: w * x + q * x * (x - 1) // 2 via shift."""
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
    res = list(base_h)
    sub_h = [0] * len(res)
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
    return (mu + r_ell + 1) >> 1


def check_all_caps(h, levels, mu, budgets):
    viols = []
    for ell in range(len(levels)):
        cap = cap_from_budget(mu, budgets[ell])
        for blk in levels[ell]:
            load = block_sum(h, blk)
            if load > cap:
                viols.append((ell, blk, load, cap))
    return viols


def check_nested_chain(chain):
    """Verify strictly nested inclusion S_1 > S_2 > ... > S_m."""
    for i in range(len(chain) - 1):
        outer = set(chain[i][0])
        inner = set(chain[i + 1][0])
        if not inner.issubset(outer) or len(inner) >= len(outer):
            raise ValueError("Violating blocks do not form a strictly nested chain")


def extract_chain(h0, levels, mu, budgets):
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
    check_nested_chain(out)
    return out


def bottom_up_reference(mu, n_sites, weights, quads, levels, budgets):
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


def jump_peel_with_audit(mu, n_sites, weights, quads, levels, budgets,
                         corrupt_annulus=False):
    """Run Full-Suffix Jump-Peel and audit every skipped intermediate level j."""
    all_sites = list(range(n_sites))
    h0 = greedy_alloc(all_sites, mu, weights, quads, n_sites)
    chain = extract_chain(h0, levels, mu, budgets)
    if not chain:
        return h0, [], []
    m = len(chain)
    s1, w1 = chain[0]
    s1_set = set(s1)
    d0 = [p for p in all_sites if p not in s1_set]
    h = [0] * n_sites
    h = greedy_merge(h, d0, mu - w1, weights, quads)
    budget = w1
    r = 0
    audits = []
    while r < m:
        sr, _wr = chain[r]
        if r == m - 1:
            h = greedy_merge(h, sr, budget, weights, quads)
            break
        h_cand = greedy_alloc(sr, budget, weights, quads, n_sites)
        violated_k = None
        for k in range(r + 1, m):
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
        if corrupt_annulus:
            # Negative control: dump ALL peeled hits into the innermost ring of annulus
            h_ann = [0] * n_sites
            h_ann[annulus[0]] = peel_load
            for p in annulus:
                h[p] = h_ann[p]
        else:
            h = greedy_merge(h, annulus, peel_load, weights, quads)
        delta_freed = block_sum(h_cand, sk) - wk
        for j in range(r + 1, violated_k):
            sj, wj = chain[j]
            sj_set = set(sj)
            mid_in = [p for p in sj if p not in sk_set]
            mid_out = [p for p in sr if p not in sj_set]
            d_in = block_sum(h, mid_in) - block_sum(h_cand, mid_in)
            d_out = block_sum(h, mid_out) - block_sum(h_cand, mid_out)
            h_sj_cand = block_sum(h_cand, sj)
            h_sj_jp = wk + block_sum(h, mid_in)
            audits.append({
                "r": r + 1,
                "j": j + 1,
                "k": violated_k + 1,
                "delta": delta_freed,
                "d_in": d_in,
                "d_out": d_out,
                "h_cand": h_sj_cand,
                "h_jp": h_sj_jp,
                "wj": wj,
            })
        budget = wk
        r = violated_k
    return h, audits, chain


def check_corollary_counterexample():
    """Verify the Corollary 1 counterexample with f_p(x) = alpha_p*x + beta_p*x^2.

    mu = 9, chain S_1 = {0,1,2,3,4} > S_2 = {0,1,2,3} > S_3 = {0,1},
    caps (W_1, W_2, W_3) = (8, 6, 5),
    alpha = (2, 0, 15, 13, 4, 5, 7), beta = (1, 1, 1, 2, 1, 2, 3).
    Note: alpha_p*x + beta_p*x^2 == (alpha_p + beta_p)*x + (2*beta_p)*x*(x-1)/2.
    """
    mu = 9
    n_sites = 7
    alpha = [2, 0, 15, 13, 4, 5, 7]
    beta = [1, 1, 1, 2, 1, 2, 3]
    weights = [alpha[i] + beta[i] for i in range(n_sites)]
    quads = [2 * beta[i] for i in range(n_sites)]
    s1 = [0, 1, 2, 3, 4]
    s2 = [0, 1, 2, 3]
    s3 = [0, 1]
    caps = (8, 6, 5)
    chain = [(s1, caps[0]), (s2, caps[1]), (s3, caps[2])]

    # Exhaustive search over all feasible compositions (mu=9, n=7 -> 5005 tuples)
    best_cost = None
    best_h = None
    cur = [0] * n_sites

    def dfs(idx, rem):
        nonlocal best_cost, best_h
        if idx == n_sites - 1:
            cur[idx] = rem
            if (
                block_sum(cur, s1) <= caps[0]
                and block_sum(cur, s2) <= caps[1]
                and block_sum(cur, s3) <= caps[2]
            ):
                c = total_cost(cur, weights, quads)
                if best_cost is None or c < best_cost:
                    best_cost = c
                    best_h = list(cur)
            return
        for v in range(rem + 1):
            cur[idx] = v
            dfs(idx + 1, rem - v)

    dfs(0, mu)

    # Fixed recursive jump-peel directly on this chain
    d0 = [5, 6]
    h_jp = [0] * n_sites
    h_jp = greedy_merge(h_jp, d0, mu - caps[0], weights, quads)
    budget = caps[0]
    r = 0
    while r < len(chain):
        sr, _wr = chain[r]
        if r == len(chain) - 1:
            h_jp = greedy_merge(h_jp, sr, budget, weights, quads)
            break
        h_cand = greedy_alloc(sr, budget, weights, quads, n_sites)
        violated_k = None
        for k in range(r + 1, len(chain)):
            sk, wk = chain[k]
            if block_sum(h_cand, sk) > wk:
                violated_k = k
                break
        if violated_k is None:
            for p in sr:
                h_jp[p] = h_cand[p]
            break
        sk, wk = chain[violated_k]
        sk_set = set(sk)
        annulus = [p for p in sr if p not in sk_set]
        h_jp = greedy_merge(h_jp, annulus, budget - wk, weights, quads)
        budget = wk
        r = violated_k

    c_jp = total_cost(h_jp, weights, quads)
    ok = (
        best_cost == 45
        and best_h == [2, 3, 0, 0, 3, 1, 0]
        and block_sum(best_h, s1) == caps[0]
        and h_jp == [2, 3, 0, 1, 2, 1, 0]
        and c_jp == 51
        and block_sum(h_jp, s1) <= caps[0]
        and block_sum(h_jp, s2) <= caps[1]
        and block_sum(h_jp, s3) <= caps[2]
    )
    return ok, best_cost, best_h, c_jp, h_jp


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
    levels6 = [
        [[0, 1, 2, 3, 4, 5, 6], [7]],
        [[0, 1, 2, 3, 4, 5], [6], [7]],
        [[0, 1, 2, 3, 4], [5], [6], [7]],
        [[0, 1, 2, 3], [4], [5], [6], [7]],
        [[0, 1, 2], [3], [4], [5], [6], [7]],
        [[0, 1], [2], [3], [4], [5], [6], [7]],
    ]
    return [
        # 1. Minimal L=3 (from OQ18)
        {
            "name": "inv_l3_min_8_5_R420",
            "mu": 8, "n_sites": 5,
            "weights": [0, 0, 8, 2, 2], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [4, 2, 0],
        },
        # 2. Strictly slack L=3 (from OQ18)
        {
            "name": "inv_l3_slack_10_5_R640",
            "mu": 10, "n_sites": 5,
            "weights": [0, 0, 16, 2, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        # 3. Asymmetric trap L=3: D_2 slightly cheaper than D_1 to maximize d_in
        {
            "name": "inv_l3_asym_trap_10_5",
            "mu": 10, "n_sites": 5,
            "weights": [0, 0, 5, 6, 8], "quads": [2, 2, 1, 4, 4],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        # 4. Extreme flat D_2 L=3: quad=0 on site 2 tries to absorb ALL freed hits
        {
            "name": "inv_l3_flat_mid_12_5",
            "mu": 12, "n_sites": 5,
            "weights": [0, 0, 9, 4, 6], "quads": [2, 2, 0, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        # 5. L=4 skip-level with high-pressure intermediate ring
        {
            "name": "inv_l4_skip_12_6_R8420",
            "mu": 12, "n_sites": 6,
            "weights": [0, 0, 16, 16, 0, 8], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [8, 4, 2, 0],
        },
        # 6. L=4 multi-skip gap
        {
            "name": "inv_l4_gap_14_6_R8640",
            "mu": 14, "n_sites": 6,
            "weights": [0, 0, 16, 16, 0, 10], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [8, 6, 4, 0],
        },
        # 7. L=5 deep skip
        {
            "name": "inv_l5_deep_16_7_R108620",
            "mu": 16, "n_sites": 7,
            "weights": [0, 0, 20, 20, 20, 0, 12], "quads": [2, 2, 2, 2, 2, 2, 2],
            "levels": levels5, "budgets": [10, 8, 6, 2, 0],
        },
        # 8. L=6 asymmetric multi-level stress test
        {
            "name": "inv_l6_stress_18_8",
            "mu": 18, "n_sites": 8,
            "weights": [0, 0, 12, 10, 18, 2, 0, 14], "quads": [2, 2, 1, 1, 2, 2, 2, 2],
            "levels": levels6, "budgets": [12, 10, 8, 4, 2, 0],
        },
    ]


def main():
    args = sys.argv[1:]
    for arg in args:
        if arg != "--negative":
            sys.stderr.write("Error: unrecognized argument: " + arg + "\n")
            sys.stderr.write("Usage: verify_self_w2_p01_oq19.py [--negative]\n")
            sys.exit(2)
    negative = "--negative" in args

    instances = build_instances()
    passed = 0
    failed = 0
    total_audits = 0

    for inst in instances:
        name = inst["name"]
        mu = inst["mu"]
        n_sites = inst["n_sites"]
        w = inst["weights"]
        q = inst["quads"]
        levels = inst["levels"]
        budgets = inst["budgets"]

        corrupt = negative and (name in ("inv_l3_min_8_5_R420", "inv_l3_slack_10_5_R640"))
        h_bu, _bm, _ch = bottom_up_reference(mu, n_sites, w, q, levels, budgets)
        c_bu = total_cost(h_bu, w, q)

        h_jp, audits, chain = jump_peel_with_audit(
            mu, n_sites, w, q, levels, budgets, corrupt_annulus=corrupt
        )
        c_jp = total_cost(h_jp, w, q)
        viols = check_all_caps(h_jp, levels, mu, budgets)

        audit_ok = True
        for a in audits:
            if not (
                a["d_in"] >= 0
                and a["d_out"] >= 0
                and (a["d_in"] + a["d_out"] == a["delta"])
                and (a["h_jp"] == a["h_cand"] - a["d_out"])
                and (a["h_jp"] <= a["h_cand"])
                and (a["h_jp"] <= a["wj"])
            ):
                audit_ok = False

        ok = (
            sum(h_jp) == mu
            and len(viols) == 0
            and c_jp == c_bu
            and audit_ok
        )
        if ok:
            passed += 1
            tag = "PASS"
        else:
            failed += 1
            tag = "FAIL"

        total_audits += len(audits)
        a_str = ",".join(
            "j" + str(a["j"]) + ":d=" + str(a["delta"]) +
            "(" + str(a["d_in"]) + "+" + str(a["d_out"]) + ")" +
            "[" + str(a["h_cand"]) + "->" + str(a["h_jp"]) + "<=" + str(a["wj"]) + "]"
            for a in audits
        ) if audits else "none"
        print(
            tag, name,
            "L=" + str(len(levels)),
            "m=" + str(len(chain)),
            "C_jp=" + str(c_jp),
            "C_bu=" + str(c_bu),
            "viols=" + str(len(viols)),
            "audits=" + a_str,
        )

    ce_ok, ce_opt, ce_h, ce_jp, ce_h_jp = check_corollary_counterexample()
    ce_tag = "PASS" if ce_ok else "FAIL"
    print(
        ce_tag, "cor1_counterexample",
        "opt_cost=" + str(ce_opt),
        "jp_cost=" + str(ce_jp),
        "h_opt=" + str(ce_h).replace(" ", ""),
        "h_jp=" + str(ce_h_jp).replace(" ", ""),
    )
    if not ce_ok:
        failed += 1

    print(
        "SUMMARY PASSED=" + str(passed),
        "FAILED=" + str(failed),
        "INSTANCES=" + str(len(instances)),
        "SKIPPED_LEVEL_AUDITS=" + str(total_audits),
        "COUNTEREXAMPLE_VERIFIED=" + ("1" if ce_ok else "0"),
    )
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
